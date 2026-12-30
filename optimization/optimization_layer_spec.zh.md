# 优化层规范（最小集）

2026-10-31（第一版，未实现；取代已撤销的策略层）。优化层在 `optimization/`。它读规则层（`rule/`，见 `rule/rule_layer_spec.zh.md`）的函数和事实输入，产出一组落盘的中间产物：图、标签前沿、路径、分支、税额表、排序、差额、未决项。规则层不依赖优化层；优化层不依赖任何调用者。

**语言**：本文是英文版 `optimization/optimization_layer_spec.md` 的中文译本；自 2026-11-25 起以英文版为准，改英文版时同步更新本译本。AI 写进文件的一切自写文字用英文——代码、注释、工具说明、prompt（系统实际递交的是英文副本里的那段）、底稿、核对单、handoff、bug 反馈、日志、产物字段；原件、条文、引文、客户原话保持原文，不翻译。唯一例外是给客户看的文字（对客户的回话、briefing）跟客户的语言。核对单的总判断用英文记号：交接包 `RUNNABLE` / `REVISE`，报告 `DELIVERABLE` / `REVISE`（服务也接受原来的中文记号）。

## 0. 功能定位与范围

优化层和规则层一样，为 AI agent 提供逻辑、计算上的程序化辅助，帮忙缓解幻觉和上下文限制：它把"这笔股息在库里的法律下有哪些走法、各自税负区间多少、差在哪、还差什么才能确定"算出来并摆在桌上，agent 读产物，不自己搜路径、不自己算税。它只提供铲子，不做判断，不规定怎么用。它保证的只有一件事：**同样的输入永远得到同样的产物，产物里的每个数都能回到规则层的输出项，再回到条文**。

| # | 功能 | 用处 | 落实 |
|---|---|---|---|
| 1 | 建图：法域 × 主体为节点，一跳股息流为边，边权由规则层现算，终点集合由背景给出 | 把"走法"变成图上的路径 | §4.1、§4.4 |
| 2 | 最短路：带资源约束的多标签 label-setting，返回到终点集合的非支配前沿 | 不漏、精确、随规模长大 | §4.2–4.3 |
| 3 | 分支：前沿路径上未答的判断点按 yes / no 展开，答案以假设标注 | 假设可见 | §4.6 |
| 4 | 目标、排序、差额与未决项：每次付款的税，按有利侧排序（等于相对基准每次省多少）；重组的一次性成本（转让所得税 + 印花税，个人迁居另加离境税）单算，回本次数 = 一次性成本 ÷ 每次省的税，只在税相同时排先后；同一组判断答案下比较全部结构（情景表），哪些未决项会换掉第一名 | 可比，知道该问什么、每次省多少、几次回本 | §4.5、§4.7 |
| 5 | 产物：全部中间结果落盘，带版本和出处；按需评价任一指定路径、每条路径的执行要件、两轮产物的差异 | agent 和报告只读，问"经日本走呢"也有同格式的答案 | §4.10、§5 |
| 6 | 校验：不变量、穷举基线、金标、回溯 | 铲子本身不坏 | §7 |

去掉的、不必要的：元启发式搜索（问题是精确可解的）；问题的代价模型；谓词答案的概率；多目标（目标只有税，区间的两侧不是两个目标；一次性成本不是第二个目标：它只通过回本次数给税相同的结构排先后，2026-11-04 用户定）；持有年限与 N 年总税（不问客户持有多久，回本按次数给出，2026-11-04 用户定）；折现（回本次数不折现，2026-11-04 用户定）；估值（对价取输入的净资产或评估值，本层不估）；契税和股权转让以外的印花税（契税只涉及不动产）。不属于优化层的：判断点的回答、事实的来源核实、可读文字与报告、动作词表之外的新结构的发明（词表是数据，谁都可以提行，进表要过校验）、界面。

**用语**（各层规范、产物和报告共用）。`brief.json` 的 `terms`（`optimization/tools/optimize.py` 里的 `TERMS`）用产物自己的写法收了前六个词：判断点的键是 `point`，最坏情况写作 "the all_unfavourable scenario"。`plan` 不在其中，因为它是报告层的词：

| 词 | 含义 |
|---|---|
| 结构 | 一个候选：从付款公司到终点的一条持股路径，加上走到这条路径要做的股权转让或迁居；c0 是现状结构 |
| 情景 | 一组判断点答案，对所有结构相同：全有利、只有一个点对客户不利、全不利 |
| 分支 | 一个结构在一个情景下的税 |
| 区间 | 一个分支的 floor 和 ceiling，来自未知事实和累进表；不是不同情景之间的差 |
| 最坏情况 | 全不利情景 |
| 判断点 | `键@地区`：谓词加认定它的地区；about 是问的是谁 |
| 方案 | 报告层的词：选定的结构，加上要做的事、条件、时点和退路；优化层只给结构 |

## 1. 流程图

```text
输入
  事实（款项、payer.*、payee.*，含谓词答案与依据）   终点集合 T   求值日   模式   假设清单
  动作词表 optimization/move.csv   库里六个股息槽位齐全的地区（规则层 coverage；penalty、restructure 槽位不是建边条件）
      │
      ▼
[1] 建图 ────── 节点 (法域, 主体, 资源状态)；边 = 一跳；边权 w = −ln(1 − t)，t 由 rule.eval_flow 现算，是区间 ── graph.json
      │
      ▼
[2] 标签算法 ── 从源节点出发，每个节点保留非支配标签集 (w_floor, w_ceiling, needs, 资源)；到 T 的前沿 ─── labels.json
      │
      ▼
[3] 路径 ────── 前沿上每个标签回溯成一条路径 = 一个候选；现状路径为候选 0，总在产物里 ──────────── paths.json
      │
      ▼
[4] 分支 ────── 每条前沿路径的 DISCRETION 待定项 → yes/no 赋值 → 逐跳重算（答案作为假设传入）──── branches.json
      │
      ▼
[5] 税额表 ──── 每分支每跳 wht / incl / rate / credit / tax，floor 与 ceiling 两侧，总税 per 100 与金额 ── tax.json
      │
      ▼
[6] 排序、差额、未决项 ── floor ↑, ceiling ↑, 不推迟付款 ↑, 不重组 ↑, 跳数 ↑；支配；delta；翻每个未决项看排序变不变 ── ranking.json, deltas.json, open_items.json
      │
      ▼
产物目录 products/<case>/ + version.json（输入哈希、规则层与数据库版本、生成时间）
      │
      ▼
只读消费者：agent、报告、核对（optimization/tools/check.py 用穷举复核前沿；逐项回溯用 rule/tools/trace.py）
```

## 2. 结构图

```text
optimization/
├── optimization_layer_spec.zh.md
├── move.csv                     动作词表（数据）
├── optimization_test.csv        金标
├── counterfactual_test.csv      反事实测试（§7 第 11 项）
└── tools/
    ├── optimize.py              run | graph | labels | paths | evaluate | fork | transfers | requirements | rank | delta | exposure | one_off | open_items | diff | version   （只读函数 + CLI）
    ├── fx.py                    汇率获取：公开 API → fx.json（每个数带来源、日期）；已实现
    └── check.py                 §7 的校验（含穷举基线）

数据依赖
  database/ ──→ rule/（eval_flow, query.gap, coverage, treaty）──→ optimization/tools/optimize.py
  事实 + 终点集合 + move.csv ────────────────────────────────────┘
                                                                  │
                                                                  ▼
  products/<case>/
    graph.json        {nodes:[{node_id, jur, subject, resources}], edges:[{edge_id, tail, head, hop_facts, w:{floor, ceiling}, t:{floor, ceiling}, needs, items_ref}]}
    labels.json       {node_id: [{label_id, w:{floor, ceiling}, needs, resources, pred_label, edge}]}   非支配集
    search.json       标签算法的过程，按发生顺序：pop（展开）、label（保留）、dominated（被已有标签占优，不保留）、replaced（被新标签取代）、cut（超出标签上限）；供界面回放，不参与计算
    paths.json        [{cand_id, path:[node_id], edges:[edge_id], moves, restructure, path_complete}]   候选 0 = 现状
    edges/<edge_id>.json  每条边的 eval_flow 输出项（原样；amount_dependent 的边另按标签和侧存 edges/<edge_id>.<label_id>.<side>.json）
    hops/<cand_id>.json   每跳 eval_flow 的输出项（原样，含 assumptions、value_kind、pending、cite_ids）
    transfers/<cand_id>.json   该候选每次持股变化的 eval_transfer 输出项（转让方两地居民格、来源格、居住格，原样）；penalty 格的输出项放 penalty/<jur>.json
    requirements/<cand_id>.json   该候选每跳每个有利效果的条件树（规则层 requirements）、procedure 原句、参考参数（期限、证明年度），原样
    diff.json         与另一轮产物目录的差异（§4.10）：候选换位、区间变化、新增 / 消失的未决项、输入哈希哪些项变了
    branches.json     [{branch_id, cand_id, answers_assumed:{谓词: yes/no}, hops: 重算的输出项引用}]
    tax.json          [{branch_id, per_100:{floor, ceiling}, amount:{floor, ceiling}, hops:[{wht, incl, rate, credit, tax}×2 侧], path_complete, cfc_flag}]
    ranking.json      [{branch_id, rank, dominated_by, keys}]
    deltas.json       [{branch_id, vs_as_is, vs_fallback, vs_best, baseline_branch, saving_per_payment:{floor, ceiling}, payback_payments, vs_best_no_restructure:{branch_id, saving_per_payment, payback_payments}, exposure_if_denied:{tax, interest, fine:{floor, ceiling}, total:{floor, ceiling}, cells}, one_off_cost:{transfers:[{target, home, consideration, gain, income_tax, stamp, items_ref}], total:{floor, ceiling}}, if_move_not_kept:[{move, instead, hop, cand_id, branch_id, amount, delta}]}]
    variants.json     {variants:[cand_id <候选>.v<n>, variant_of, move, instead, hop, path, edges, moves, restructure], taxes:[行同 tax.json]}   少守一个动作的变体，只评估不排名（§4.7）
    open_items.json   [{kind: tax | derived | exposure | one_off, need, key, about（判断点问的是哪个收款人节点）, question, blocks:[branch_id], changes_rank:bool, narrows_best:bool, factor_vars, if_yes / if_no 或 if_favourable / if_unfavourable 或 if_as_derived / if_opposite, tried_values, hidden_by_assumption, value / from / confirm（derived）}]
    gap.json          规则层 gap 对每条边的结果；因库不全被排除的地区
    fx.json           {base, date, jur, role, rule:[fx_rate_* 参数], rule_day, rates:{币种:{rate, source, url, date, note, rule_cites}}, missing}   本轮用的汇率，原样保存
    version.json      {inputs_sha256, rule_version, database_version, engine_sha256, generated_at, limits, inputs:[事实, 终点集合, move.csv, 限制, 硬约束, 汇率表, 核算日, 作价输入, 回本上限 各自的哈希]}
```

产物之间只用 id 引用，不复制数值；税额只出现一次（税额表），其余都指向规则层的输出项。

## 3. 输入

| 输入 | 内容 |
|---|---|
| 事实 | 与规则层同：款项事实（holding_pct、holding_months、amount、date…）、`payer.*`、`payee.*`，谓词答案（yes / no / unknown + 依据），structure 变量 |
| 终点集合 T | 钱最终可以到谁手里：一个或多个 (法域, 主体)，如"新加坡公司"和"新加坡个人"；缺则 T = {当前收款方}，只做单跳 |
| 求值日、模式 | 支付日；`plan`（新插入的实体的 structure 变量为 PLAN）或 `record` |
| 假设清单 | 调用者声明为假设的事实 / 答案键，原样传给规则层的 `assume` |
| move.csv | 动作词表，见 §4.4 |
| 限制 | 跳数上限（默认 3，即中间地区 ≤ 2）、动作叠加上限（默认 3）、每节点标签数上限 |
| 硬约束 | 可选：客户自己的行为条件（`receive_at_destination`、`this_payment_can_wait`、`declared_to_payee` 及其日期 `declared_on`、`this_payment_to_payee`，各取 true / false / 不写，§4.7a）；排除的法域集合（不建这些节点），或要考虑的法域集合 `consider`（只建这些和现状、终点、已知实体所在的法域）、是否允许重组动作、允许停在终点集合之外的主体类型 `allowed_subjects`（其他主体类型的节点只作终点或现状收款方才建）。只有过滤，没有偏好权重——目标仍是单一的总税 |
| 核算日 | 算暴露额用的日期（§4.7）：从各跳的申报期限（规则层 `reference_params` 里的期限参数）到核算日计利息；缺则 = 求值日，利息为 0 |
| 汇率 | 可选：款项币种对各法域币种的汇率表（`tools/fx.py` 的 fx.json，或调用者手填，每个数带来源和日期）。用于两处：把到达个人终点的金额换成收款方币种（`amount_payee_ccy`），供累进税率表；把一次性成本的输入（净资产、成本、评估值，被转让公司币种）和各地转让税换成款项币种，才能和年股息税相除、相加（§4.7）。缺某币种则前者不传该变量（规则层给档位区间并记 MISSING），后者的一次性成本整项 MISSING 并标 `fx_missing`。税法规定了汇率的地区按规定取：数据库 `<jur>.<slot>.fx_rate_*` 参数记录用哪种价、哪一天、谁的价（内地：扣缴义务发生之日的人民币汇率中间价，收款方按月末 / 上月末；日本：取引日的主要往来银行 TTM；泰国：支付日商业银行卖出价或泰国央行参考平均卖出价，择一后不得变更；新加坡、香港无规定），`fx.py --jur` 读这些参数选日期和源：内地取外汇交易中心中间价（官方数），泰国取央行 API（需 key，否则用市场价并标注），日本没有官方 TTM、以三菱UFJ银行的 TTS / TTB 中值作代表并标注；fx.json 的每个数带 rule_cites。币种按 ISO 4217 代码比对和查表，客户写的 `RMB` 读作 `CNY`（fx.py 与优化器同一张别名表，2026-11-11）。案卷流程里由编排在 run 前取表内嵌（`agent/orchestration_cli_spec.zh.md` 的 run 步骤） |
| 终点个人的事实 | 终点集合里的个人节点要有 `other_taxable_income`（该年其他应税净所得，收款方币种）；缺则同上进未决项 |
| 重组的作价 | 可选：被转让公司最近审计报表的所有者权益（`net_assets`，客户事实，带出处）、持股成本（`cost_base`）和币种（`currency`，缺则按该公司所在地币种）；成本另用一种币种时写 `cost_currency`，按 fx.json 换算并标 `cost_converted`（法定的折算日期另由规则决定）；有评估报告时 `appraised_value` 替代净资产作对价。缺净资产则该候选的一次性成本整项 MISSING，候选仍在，只是一次性成本未知。成本缺失只在某一侧真对转让所得征税时才列为未决项 |
| 过往股息 | `past_payments`：此前每笔股息一行（date、gross、payee_share、withheld、net_received、treaty_claimed、tax_settled、accounting_period_end、source；payee_share 是这笔股息分给收款人的金额，不是持股比例，比例式的值报错；tax_settled 是税款结算日，有它时退税期限从它起算；单据和客户说法不一致时，`readings` 列出各方的口径 {payee_share, withheld, net_received, gross, source}，各算一遍；其他键名报错，此前拼错的键会被悄悄忽略），见产物 `past_payments.json` |
| 已知实体 | `entities`：payee 事实里的 parent_jur、parent_holding_pct 自动算一个已知实体，向它分红不算重组；集团里已存在的公司和个人（如母公司、最终股东），各带事实、持有谁、持股比例和期限。它们决定哪些持股变化是转让、间接转让的集团关系比例，以及个人终点的居民事实 |
| CFC 与迁居的事实 | 中间公司或留存公司作为付款方的 `payer_etr`（实际税负）、`specified_cfc`，写在该实体的 facts 里；迁居个人 facts 里的 `exit_assets_value`、`exit_assets_cost`（迁出地币种）、`years_resident_last_10`，以及 facts 旁的 `residence_after_move`（迁居后的居民身份变量，由迁出地的 residence 格读，days_present 为此后仍在迁出地停留的天数）。终点集合里的个人节点不在已知实体中、而已知个人住在别处时，按"此人迁居"处理（§4.7） |
| 回本上限 | 可选硬约束：回本次数 > X 次的重组候选过滤掉；客户没给就不设 |

新插入的中间实体没有事实：它的 client_fact 变量只有动作设过的才有值，其余 MISSING；structure 变量为 PLAN。优化层不替它编事实，缺的进 needs。新公司有它的设立本身决定的事实：它是集团自己的私人持股公司，所以 `payee_is_government`、`payee_listed_in_partner`、`payee_listed`、`payer_listed` 为 false（2026-11-12：此前留作 MISSING，有利侧把每家新公司都当成政府，省税地图因此把印尼 → 阿联酋排成政府才享有的 0%）。

## 4. 算法

**名称**：带资源约束的多标签最短路（resource-constrained shortest path, label-setting），即多准则 Dijkstra（Martins 1984；Desrochers–Soumis 1988 的标签算法）。**原理**：按"中间实体把税后净额全部再分配"的约定，留存比例是各跳 (1 − t_k) 的连乘，总税最小等价于 Σ −ln(1 − t_k) 最小，于是边权可加，最短路成立；边权是区间、还带着未决项，所以每个节点不保留一个最优值而保留一个非支配标签集，算法返回的是到终点的帕累托前沿，而不是单条路。

### 4.1 建图

- **节点** = (法域, 主体, 资源状态)。主体 ∈ {company, individual}；资源状态 = 已用跳数、已做的动作（见 §4.4）。个人是节点："个人在新加坡"是一个终点节点。
- **源** = 付款方 (S, company)。**终点集合 T** 来自输入。
- **边** = 一跳股息流 (tail → head)，只在库里六个股息槽位（outbound_wht、inbound、final、residence、cfc、anti_abuse）齐全的法域之间生成（规则层 `coverage`）；penalty、restructure 格缺时边仍建，只是暴露额、一次性成本标 missing；同一对法域、不同动作组合是不同的边。
- **边的事实** hop_facts：tail 作为付款方的事实（它若是上一跳的收款方，取上一跳的 `payee.*`）、head 作为收款方的事实（现状实体取事实；新实体只有动作设的）、款项事实。
- **会计期间结束日的持股月数**：该跳的来源地规则读 holding_months_at_period_end 时，现在才取得股份的持有人为 0；已有持有人的 holding_months 不少于 24、而月数和 accounting_period_end（付款方事实或款项事实）都没给时，取其减 12，因为会计期间最长一年，这笔股息属于最近结束的期间或更晚的期间；其余情况由规则层按 accounting_period_end 计算，或要求补这个日期。wait_months 动作把它和 holding_months 一起设定。规则不读它的跳不带这个变量。
- **边权**：规则层 `eval_flow(tail.jur, head.jur, head.subject, date, hop_facts, answers, mode, assume)` 给出该跳的八个输出项，按 §4.5 合成综合税率 t = [t_floor, t_ceiling]，w = −ln(1 − t)，两侧各算。要求 t < 1（库里没有 100% 的税；若出现则该边不可行）。边同时带上 needs（该跳输出项的 needs 之并）和 items_ref。
- **边局部性**：t 只依赖 tail 的事实、head 的事实和款项事实，不依赖更早的跳，这是最短路成立的前提。跨跳的依赖有四种，前两种在候选级重算（候选的 hops/ 用重算后的事实，标签权重可能偏乐观，产物 note 写明）：一是付款方的“所得已纳税 / 税率”可以从上一跳的 inbound、final 输出项推出（`payer_income_taxed`、`payer_tax_rate`，调用者没给时由本层推入）；二是现状收款方在路径上换了持有人（下游节点不是它已知的母公司）时，它上游那跳里关于母公司的安全港事实（parent_*）不再成立，按新持有人替换、待遇是否不劣记 MISSING。后两种：一是内地的多层间接抵免，作为资源维度处理（§4.2），本版不启用。二是进入个人节点的边：个人的 final 格可能是累进税率表（规则层 `schedule`），有效税率取决于到手金额，而到手金额 = 源头金额 × 前面各跳的留存比例。个人是终点、不再往下分，所以这类边不预先定权：graph.json 里标 `amount_dependent`，权重在标签松弛时按该标签现算（§4.3）——`amount_payee_ccy = amount × exp(−w_label) × 汇率`，floor 侧用 w_floor、ceiling 侧用 w_ceiling，连同 `other_taxable_income` 作为 head 的事实传给 `eval_flow`。没有汇率或其他所得时不传，规则层给档位区间并记 MISSING。

### 4.2 标签与支配

一个标签 L = (node, w_floor, w_ceiling, needs, resources, pred_label, edge)。

- `w_floor`、`w_ceiling`：从源到 node 的累计权重，两侧分别累加（§4.5 的单调性保证两侧各算一次即得端点）。
- `needs`：沿途各边 needs 之并（变量名、谓词键）。
- `resources`：已用跳数；已做的 restructure 动作；路径蕴含的转让集合（卖哪家公司的股权：源公司换持有人 = `sell:源`，现状收款方换持有人 = `sell:收款方`，增持 = `acquire:<动作>`）；（可选维）可抵免税额。转让集合进支配条件（⊆），因为卖不同公司的一次性成本不可比，标签阶段还不知道成本。
- **支配**：L1 ≽ L2 当且仅当 w_floor₁ ≤ w_floor₂ 且 w_ceiling₁ ≤ w_ceiling₂ 且 needs₁ ⊆ needs₂ 且 resources₁ 不劣于 resources₂（跳数不多、重组不多）。needs 不同且互不包含的标签不可比，两个都留。例外：L2 剩余的跳数内还能经过 `prior_dependent` 边时，只有与它相等的标签（两侧权重相等、上一跳权重相等）才算支配它。这类边按此前已缴的税给间接抵免，股息不还原时一跳后的总税负是 max(s, 税率 × (1 − s))，此前缴得多的标签反而可能更低，按权重剪枝会漏掉非支配路径。终点也可能继续往下付，所以终点的标签集照此保留；输出的前沿仍按普通支配取非支配者。**相等的标签**（互相支配）：搜索在每个节点和前沿都保留路径排在前面的那个：先比整条路径的动作总数，少的在前（建议不让客户多守不必要的条件，2026-11-12 的教训），再比节点路径（`signature()` 的顺序），再逐跳比动作（少的在前，再按 move.csv 的顺序：动作所在行，再看参数在 `arg_domain` 里的位置，所以 `wait_months(6)` 排在 `wait_months(12)` 之前），再逐跳比重组；标签截断同分时也这样排。选择与边的编号无关，后面的跳也改不了它，因为同一节点上两个相等的标签共享所有后续，公共后续给两者加上的动作数也相同（2026-12-27）。动作不按 `signature()` 那样合成的一个排序文本比较：公共后续加进动作后，那个列表的先后可能变，所以不能用在中间节点；而且按文本 `wait_months(12)` 排在 `wait_months(6)` 之前，会让客户等更久。check.py 第 4 项从穷举结果重算这个选择（§4.8）。
- **资源约束**：跳数 > 上限、动作叠加 > 上限的标签丢弃。

### 4.3 标签算法

```text
labels(graph, source, T, limits):
  init: L0 = (source, 0, 0, ∅, 跳数 0, None, None); open = {L0}; labels[source] = {L0}
  while open ≠ ∅:
    L = open 中 (w_floor, w_ceiling) 字典序最小的标签           # label-setting：按有利侧弹出（§4.5 排序用的一侧），弹出的标签不再改变
    for edge in out_edges(L.node):
      if edge 违反资源约束 given L.resources: continue
      if edge.amount_dependent: edge = eval_edge(edge, amount × exp(−L.w_floor) × fx, amount × exp(−L.w_ceiling) × fx)   # §4.1，进入个人终点的边按标签现算，结果记进 hops/
      L' = (edge.head, L.w_floor + edge.w_floor, L.w_ceiling + edge.w_ceiling, L.needs ∪ edge.needs, L.resources + edge, L, edge)
      if 存在 M ∈ labels[edge.head] 且 M ≽ L'（相等的 M 只在它的路径排在前面时，§4.2）: continue           # 被支配，丢弃
      删除 labels[edge.head] 中被 L' 支配的标签；labels[edge.head] += L'；open += L'
  frontier = { M ∈ ∪_{n ∈ T} labels[n] : 不被同集合里的标签按普通支配 }   # 相等的留路径排在前面的那个（§4.2）
  return labels, frontier
```

边权非负（t ≥ 0 ⇒ w ≥ 0），label-setting 的"弹出即定"性质成立：按 w_floor 弹出的标签不会再被更小的 w_floor 改进；两侧和 needs 的非支配集保证前沿完整。每节点标签数有上限时按 (w_floor, w_ceiling) 截断，砍掉有利侧累计税负最高的（与 §4.5 排序同侧），并在产物里标 `truncated`。

### 4.4 动作与终点

`move.csv` 列：move_id、kind（path / fact / entity）、sets（`名=值` 或 `名=<arg>`，分号分隔）、arg_domain（`jur` / `pct:25;50;100` / `months:6;12` / `bool` / `company;individual`）、precondition（中缀条件，语法同规则层 §3，对该跳加动作之前的事实求值（§4.1），`<arg>` 换成动作的参数；为假时不建这条边）、restructure（`transfer` / `acquire` / `no`，见 §4.7）、note、conduct（这个动作依赖的客户行为条件的键，§4.7a）、ask（问客户的话）。最小词表：`via(jur)`（经过新法域 = 插入持股公司，restructure=transfer）、`direct`（去掉中间公司，restructure=transfer）、`holding_pct(pct)`（增持，restructure=acquire）、`wait_months(months)`、`remit(bool)`、`payee_type`。

动作进图的方式：
- `via` / `direct` 不是动作而是路径本身：经过某法域就是走了那条边；现状路径是候选 0，无论是否在前沿都写进产物。
- `fact` 类动作（提持股、推迟支付、不汇入）改一跳的 hop_facts，生成同一对法域上的并行边；每条边记它用了哪些动作；叠加上限是资源约束。
- `entity` 类动作（改收款主体）改 head 节点的主体，即选另一条边。
- 现状路径之外的持股改变都算重组：一条候选路径上每一处与现状不同的持股关系，对应一次股权转让——转让方是现状持有人，被转让公司是它持有的那家。每次转让调规则层 `eval_transfer(被转让公司法域, 转让方法域, 转让方主体)`，得到来源格、居住格的两个输出项，合成一次性成本（§4.7）。迁居（个人改居住地）的成本只记名字。
- `restructure` 作资源维度：已做的转让和增持记在标签里，排序时同总税下"不重组"优先；两类的成本算法不同（§4.7）。

### 4.5 边的综合税率与目标

第 k 跳（边）由规则层的输出项合成：

```text
wht_k     = outbound_wht 项的值（%）；absent 或 None → 0 并标 note
incl_k    = inbound 项的值（计入比例 %）；absent → 0
rate_k    = final 项的值（税率 × 本格计入比例，%）；absent 或 None → 0 并标 note
s_k       = 本跳之前这笔所得已负担的税占其税前额的比例：源头公司自己的所得税（payer_etr，否则 payer_tax_rate）和之前各跳的税，收款地自己征的不算
u_k       = s_k / (1 − s_k)                                               # 每单位股息背后的基础税
base_k    = 100 × (1 + u_k)  若 inbound 带 credit_underlying 且库里 <jur>.inbound.underlying_gross_up 为 yes，否则 100
res_k     = incl_k / 100 × rate_k × base_k / 100
credit_k  = min(res_k, wht_k·[credit] + 100·u_k·[credit_underlying])     # 普通抵免以居民地税为限；credit_underlying 还抵基础税（内地第 24 条、香港 s50AAAB）
t_k       = (wht_k + res_k − credit_k) / 100                              # 本跳综合税率
w_k       = −ln(1 − t_k)
总税 per 100 = 100 × (1 − Π_k (1 − t_k)) = 100 × (1 − exp(−Σ_k w_k))
```

两侧各算一遍：floor 用每格 floor，ceiling 用每格 ceiling。成立的前提是 t_k 对每个分量单调不减（wht、incl、rate 增则 t 增，credit 增则 t 减，而 credit 本身随 wht、res 单调），所以每侧取极值即得区间端点，不必枚举组合。cfc 项为 yes 的跳标 `cfc_flag`（归入税额不在公式里，库里没有归入比例参数）。出现 None 的跳在税额表里标 `value_missing`，该分支标为不完整，排序时排在所有完整的之后。预提、计入两格中，若该地本国法在案件日期没有一条规则生效（规则自身的生效期与所用参数的生效期），库里也没有不征税记录，这一格同样算作 None，不当 0：库没有覆盖那个日期，0 只是猜测；协定规则不算，它们只限制本国法已征的税。"全额再分配"是候选的定义；客户要留存的，用 `remit(no)` 或把留存地加入终点集合另作候选。

**境内一跳**（付款方与收款方同一地区）：不计预提，计入比例取 100，由 final 格定税。

**CFC 归入**：本跳收款地的 cfc 格归入付款方的利润时，本跳改按归入计税（同期全额分配，之后的股息排除，不重复计）。有抵免时 t_k = max(wht_k, (r − s)/(1 − s))，r 为 cfc 格的归入税率；s 在 `credit_underlying` 时取 s_k，在 `credit` 时只取付款方自己负担的税（上一跳的税，源头公司则是它的所得税）。没有抵免时 t_k = wht_k + r。归入待定时 floor 取不归入、ceiling 取归入。付款方与收款地同属一地时不适用。钱停在终点公司、而它的已知股东所在地的 cfc 格归入时，路径末尾加一个留存伪跳（终点 → 股东，只有 cfc 格，不付款），同样计税。多层受控公司向同一股东逐层归入时可能重复计算，产物如实列出。

**依赖路径的边权**：s_k 取决于路径。建图时只有源头公司那一跳知道 s，其余边按 s = 0 算（上界）并标 `prior_dependent`；标签算法对这类边按标签的累计权重重算（不分谁征的），候选路径逐跳重算时按地区精确扣除收款地自己征的税。

### 4.6 分支（情景枚举）

```text
fork(path, items):
  D = {key : 某跳某项的 pending 里有 ("DISCRETION", key)}     # 已过规则层的反事实筛选；只取股息跳（hops/）的项，restructure、penalty 格的谓词不分支
  取 D 全有利重算，新出现的判断点并入 D，至多三轮             # 一条存疑的否决会盖住它所否决的规则，那条规则的判断点要等否决定了才打开
  if D = ∅: return [branch(path, {})]
  branches = []
  for assignment in {yes, no}^D:                               # |D| 通常 ≤ 3；超出上限取全有利、全不利和每次只有一个不利，并标记；有利方向来自 predicate 的 favourable
    items' = 逐跳 eval_flow(…, answers ∪ assignment, mode, assume ∪ keys(D))
    branches.append(branch(path, assignment, items'))
  return branches
```

判断点按 `谓词键@认定地区` 展开：问这个点的格属于哪个地区，就由哪个地区认定（内地和香港的反避税是 gaar@cn、gaar@hk 两个点）。客户不带地区的答案对所有地区都成立。

分支只对前沿路径和候选 0 做，不进标签状态（否则标签数指数增长）。分支里取定的答案以 `assume` 传入，规则层的输出项会把它们列在 assumptions 里并附去假设后的区间——分支不是把谓词当事实，是把它当标注过的假设。MISSING 和 PLAN 不分支：它们是要问或要定的事实，留在未决项里。

### 4.7 排序、差额、未决项

```text
rank(branches):
  完整的分支按 (floor ↑, 回本次数 ↑（不重组 = 0，未知排后）, ceiling ↑, 该候选判断点全部不利时的税 ↑（§4.7a）, 路径上的新实体数 ↑, 推迟付款(no 先，wait_months 动作), 跳数 ↑, branch_id) 排序，确定性     # 字典序；推迟付款的时间成本不在税额里
  支配: A.ceiling ≤ B.floor 且 A.path_complete = B.path_complete → B.dominated_by += A        # 区间支配
  不完整（value_missing 或 path 未到终点）的分支另列，不参与支配

delta(a, b) = {floor: a.floor − b.floor, ceiling: a.ceiling − b.ceiling, amount 同}           # 逐侧减法
deltas: 每个分支相对 候选0 的对应分支、相对本候选的全不利分支（后备）、相对第一名
if_move_not_kept: 候选的每个 fact 动作是客户要照做的指示（remit(false) = 股息不汇入收款地）；变体 = 同一结构少守这一个动作（remit 取反，其他动作去掉），
  只评估不排名，存 variants.json；每个分支按同样的答案取变体的分支，记 delta(变体, 本分支) = 不照做时多交的税   # 标签按税支配会剪掉照做与否中较贵的一边，这里把它找回

open_items(ranking):                                                                            # 一次一因子敏感性
  for need in ∪ 每个候选的最优分支的 needs ∪ 被假设遮住的 needs（输出项 without_assumptions.needs，标 hidden_by_assumption）:
    A = 把该项取有利重算排序；B = 取不利重算排序      # 变量的取值：bool 取 true / false；数值取规则里与它比较的每个门槛及其两侧；enum 取允许值；受影响的分支逐跳重跑，取 ceiling 最低 / 最高的结果
    changes_rank = A 与 B 的第一名不同
    narrows_best = 第一名的区间在 A 或 B 下变窄
  按 (changes_rank, narrows_best, 出现次数) 降序；附变量的 question / 谓词的 question 与 factor_vars 当前值（来自规则层 judgment_points）
  判断点按 (谓词键, 问的是哪个收款人) 分开列（同一个 bo 在港公司和新加坡公司是两个问题），if_yes / if_no 在该收款人的全部完整分支里取各自最好的
  本层推出的事实（§4.1 的 payer_income_taxed、payer_tax_rate；持股链推出的 owner_safe_harbour（9 号公告第四条第（四）项）和 passes_on_within_12m（结构本身把股息付到第三地）；转让里的 future_cn_tax_not_reduced）另列 kind = derived：值、推导依据、读它的规则、要向谁确认；bool 的取反面重算一次，看第一名变不变
  转让格的未决项（PLAN 的 consideration_in_shares、DISCRETION 的合理商业目的、MISSING 的集团关系比例等）列 kind = one_off，各取值重算一次性成本；它们只通过回本次数给税相同的结构排先后，changes_rank 为否
```

不把区间压成期望值。排序用有利侧：判断点取有利答案、待定事实取有利一侧，这是客户条件带来的筹划空间；有利侧依赖的事实和判断点列为该结构的前提（brief 的 relies_on 与 judgment_points），不利侧并列展示，只作风险提示，不参加比较。代价不算，顺序只表达分辨力。2026-11-02 用户定。

**情景**（`scenarios.json`）：所有结构在同一组答案下比较：全有利、每次只有一个点对客户不利（点取全部结构的并集）、全不利；不带某个点的结构在该情景下沿用全有利的值。每个情景按上面的排序键给出第一名和第二名。结构名次（`structure_rank`）= 全有利情景下的顺序；分支名次只是 ranking.json 的行号。ranking.json 先按分支里对客户不利的答案个数（`answers_against`）排，再按排序键，所以第 1 名就是全有利情景的第一名；某个不利答案碰巧更便宜的分支不会排到前面，它只在对应的情景行里出现。判断点的 `changes_rank` 改为：该点不利的情景和全有利情景的第一名是否不同；附两种情况下的第一名（金额、是否重组、一次性成本、回本次数）和 `value_at_stake`（全有利第一名在该点不利时多交的税）。一次性成本类未决项（净资产、成本、离境税的输入）只要它的结构在某个情景下排第一，就算会改变结论。这仍是单一目标：情景表只说"这组答案成立时谁最便宜"，不估概率。

**一次性成本**（one_off_cost）：按候选算一次，候选的每个分支共用（分支只改股息跳的假设）。候选上每处持股变化 k 分两类——`transfer`：集团内转让（插入或去掉中间持股公司，转让方是现状持有人）；`acquire`：从第三方增持（`holding_pct(pct)` 一类动作），卖方的税不是客户的成本，只有买方一侧的印花税。所有金额按 fx.json 换成款项币种：

```text
consideration_k = appraised_value（有评估）否则 net_assets × 变动的持股比例 / 100（输入；缺则整项 MISSING，标 valuation_missing；open_items 里每个缺数的被转让公司一条，about 写该公司）
gain_k          = consideration_k − cost_base（cost_base 缺则 = consideration，即税基上限，并标 cost_missing）；acquire 类 gain_k = 0
income_tax_k    = gain_k × (source.rate + home.rate − credit_k) / 100   # transfer 类：eval_transfer 的两个 restructure 格，两侧各算；居住格有 credit 效果（内地第 23 条、日本第 69 条）时 credit_k = min(source.rate, home.rate)，否则 0 并标 no_credit
stamp_k         = consideration_k × stamp / 100                    # transfer 类：来源格的 stamp（双方合计）；acquire 类：只取买方一侧的 stamp 规则（规则 id 以 transferee / bought_note 结尾；卖方 transferor / sold_note；分不出则全额并标 stamp_side_unknown）
one_off_cost    = Σ_k (income_tax_k + stamp_k)，floor / ceiling 各算；restructure 格的 DISCRETION（如合理商业目的）不展开分支，以区间带出并进 open_items（kind = one_off）
补全            = 只因 MISSING 事实而未定的 restructure 格（至多两个事实、至多 36 种组合），按这些事实可取的值（规则比较用到的阈值，同开放项）逐一求值：floor 取最低、ceiling 取最高的补全结果，放在原始输出项旁边（transfers 的 `completed`），one_off 读这组界。此前 floor 把“没有可证成立的规则”读成不收税，而每种补全其实都要收税（2026-11-12，日本案缺陷 B-2：无论是否居民都是 15%）
间接转让：被转让公司持有另一地公司时，再对底层公司算一笔 `indirect`（目标 = 底层公司，`indirect_transfer = true`，集团关系比例从已知实体的持股链算，算不出记 MISSING）；只有所得税、没有印花税（底层没有书据）；并在 `costs_unquantified` 列"间接转让申报"
7 号公告第六条第（二）项（再次间接转让时中国税负不减少）由本层推出：分别按新持有人和旧持有人直接转让该中国公司求 cn 的 restructure 格 ceiling，新 ≥ 旧 则 `future_cn_tax_not_reduced = true`；推导记进 transfers 的 derived 并列 open_items（kind = derived，about = 被转让的中国公司）；任一侧求不出则该变量留空进 PLAN
转让方是个人时，其居住地 restructure 格可能是累进表（泰国居民）：本层把转让所得按汇率换成居住地币种填 `amount_payee_ccy`，`other_taxable_income` 取该实体的事实；缺汇率则表的两端作区间
baseline        = 同一组答案下（该分支没有的判断点取有利答案）：现状到达终点时取现状，否则取到达终点、不重组的最便宜结构
saving          = tax(baseline) − tax(候选的分支)，两侧各算     # 每次付款省的税，按 amount 算，假设每次金额相同（写进产物 note）
payback_payments = one_off.floor / saving.floor（有利侧：一次性成本取 floor，即自由裁量取有利答案；税取 floor）；一次性成本为 0 → 0；saving.floor ≤ 0 → 无（不回本）。不折现
```

排序：主键是每次付款的税（floor），税相同时按回本次数（短的先，不重组为 0，一次性成本未知的排后），回本上限 X 作过滤。回本另算一份相对“最好的不重组完整分支”（同样假设下）的 `vs_best_no_restructure`。候选的 restructure 标记由它蕴含的转让决定（transfer / acquire / holder_unknown），不由动作表决定。一次性成本的输入（净资产、成本、评估值、汇率）都带来源或假设标记，进产物；net_assets、cost_base 缺失作为 open_items（kind = one_off）列出。一次性成本只算直接触发、当时就要缴的税；restructure 格的 DISCRETION（如合理商业目的被否后的间接转让税）在 floor 取有利答案，ceiling 带出被否时的数，进 open_items（kind = one_off），报告把它写成假设，不写成成本区间。

**离境税**：终点集合里的个人节点不在已知个人的居住地时，视为此人迁居：restructure 记 `relocate`，此人持有的股权不算转让；一次性成本加迁出地 exit 格（`<jur>|individual|exit|*`）的税：应税所得（exit_assets_value − exit_assets_cost，库里有 `<jur>.exit.basic_deduction` 时再减去）× 税率，按迁出地币种换算成款项币种。该格读此人对付款公司的持股（`holding_pct`、`payer_listed`）；累进税率表时把应税所得单独计算（`amount_payee_ccy` = 应税所得，`other_taxable_income` = 0）。输入缺失标 `exit_inputs_missing`；迁出地没有 exit 规则时按缺项记录取 0；已知个人不止一个时标 `exit_person_unknown`。

**迁居后的居民身份**（2026-12-19）：只有此人不再是迁出地居民，迁居才省税。用 `residence_after_move` 评迁出地的 residence 格（`<jur>|individual|residence|*`）：两侧都为真 = `kept`（该候选不排名：迁居省不了税，标 `residence_kept`）；两侧都为假 = `left`；否则 `unknown`（标 `residence_unconfirmed`；open_items 对每个缺的变量出一问，键为 `residence_after_move.<变量>`，client_supplies 为 true）。状态记在一次性成本的 exit 行上。

**暴露额**（exposure_if_denied）：一条分支里以 yes 假设取得的待遇（协定上限、免税、抵免）若事后被否，要补多少。对每个这样的分支 b 和它的全不利分支 b⁻：

```text
tax      = tax(b⁻) − tax(b)                                   # 补税差额，两侧各算
按格拆分：每跳里带假设的格——来源地（outbound_wht、anti_abuse）分到 到达该跳的金额 × Δwht，居民地（inbound、final、anti_abuse）分到 到达该跳的金额 × Δ(res − credit)；到达金额按 b⁻ 的留存比例算
每个格：penalty 格 = 该格法域的 <jur>|all|penalty|*（规则层 eval_cell）；来源地格从申报期限计利息，居民地格没有期限参数时标 deadline_missing
interest = tax_cell × Σ_i pct_i × periods_i(期限 → 核算日) / 100，再按 interest_cap 封顶；period = once 的只加一次
fine     = tax_cell × [fine_min, fine_max] / 100
offset   = tax − Σ_格 tax_cell                              # b⁻ 里不带假设的格反向变动（如下游外国税抵免变大），不计利息罚款，非零时标 offset_elsewhere
total    = tax + Σ_格 (interest + fine) = Σ_格 (tax_cell + interest + fine) + offset，floor / ceiling 各算；产物里逐格列出
```

期限来自该跳 `reference_params` 里的 `withholding_deadline_*` 参数（缺则利息项标 `deadline_missing`，只给罚款）；penalty 格的事实是 `overdue_months`（= 期限到核算日的月数，由本层算好传入）和方案自己的行为（`PLAN_CONDUCT`）：按规定申报了待遇（claim_reported = true）、没有隐匿（concealment = false）、没有过失（negligence = false）、提交了申报（return_filed = true）——方案的执行步骤本来就要求如实申报（内地按 35 号公告第十六条只追税款和滞纳金，D-cn-9）。剩下的情形变量（voluntary_payment）不传，让规则层以区间回答：exposure 的 floor 用格的 floor，ceiling 用格的 ceiling。penalty 格缺（absent）则整项标 `penalty_missing`；格在但没有 interest 项（如日本尚未登记下一年的特例税率）则利息项标 `interest_missing`，罚款照算。剩下的情形变量进 open_items，kind 为 `exposure`：它们不改变排名（changes_rank 恒为 false），只收窄暴露额，排在税额类未决项之后。偷税、隐匿等更重的情形需要方案不会制造的事实，产物只列名字。这是区间，不是概率：它回答“错了要补多少”，不回答“会不会错”。

### 4.7a 客户自己的行为条件、这一笔与以后各笔、前提（2026-11-12）

四件事由客户决定，不是税局回答的判断点：钱是否必须汇入终点所在法域（`receive_at_destination`）、这一笔能否等持有期满（`this_payment_can_wait`）、这一笔是否已经决议付给现在的收款人（`declared_to_payee`，指已经作出的宣派，日期写在 `declared_on`），以及还没宣派时客户是否决定照样付给现在的收款人（`this_payment_to_payee`，2026-12-18：将来才宣派的是客户的选择，不是宣派）。它们是 `constraints` 下的输入，各取 true、false 或不写（没说）；依赖它们的动作在 move.csv 的 `conduct` 列写这个键，`ask` 列写问题。

- **说了的**：`receive_at_destination = true` 时，进入终点、或进入终点所在法域任何实体的边，不能把钱留在外面或不定：这类边必须带 remit(true)。该法域的公司把钱留在境外、再在当地付出去，等于把钱汇了进来（2026-11-12，日本案）。另外两项只作用于这一笔（见下）。
- **没说、而第一名依赖它的**：全有利答案下的第一名把钱留在某个终点之外（进入终点那一跳 remit(false)），而 `receive_at_destination` 没写时，按客户说了 true 再跑一遍，写到 `conduct/receive_at_destination/`（格式相同的完整产物，边文件除外）；`brief.conduct` 记下问题、汇入时第一名结构的税（`same_structure_if_not_kept`）、那次运行的第一名（`first_if_not_kept`）、改走它每次省多少（`saving_of_switching`）、第一名是否改变（`changes_rank`）和那次运行的先后安排。仍是单一目标：产物只说每种答案下谁第一，不替客户选。
- **这一笔与以后各笔**（`sequence.json`、`brief.sequence`）：以后各笔取全有利答案下的第一名（它需要的持有期在那之前跑完，`later_from`）；这一笔取它还能用的第一名：`this_payment_to_payee` 或 `declared_to_payee` 为 true 时，第一跳付给现在的收款人、不卖付款公司股份的结构；`this_payment_can_wait` 为 false 时，不用等待的结构。两者不同、以后的要重组而这一笔不重组时，`other_order` 写先重组是否可行、让这一笔多交多少（以后那个结构去掉等待，取自变体）；只有已经作出的宣派才让它关闭，客户自己选择付给现收款人时，它写出这个选择多交或少交多少。不产生新的税额。
- **前提**（`premises.json`、`brief.premises`）：对 brief 里每个结构和现状结构，列出全有利分支依赖的判断点，每个判断点的因素事实以及它们站在哪一边，依据规则层的 `factor_favourable`（rule/predicate.csv）：有利、不利、未知。
- **同分排序**：税和回本次数都相同时，判断点全部不利时税更低的排前（排序键里放在 ceiling 之后），再看要新设的公司或个人更少的。路径上的新实体数也是标签的资源（§4.2）：经过更多新公司的路径，不会让经过集团已有公司、税额相同的路径消失（2026-11-12，日本案：一家新设香港公司在同样 5% 下把客户已有的新加坡公司挤掉了）。
- **持有期从哪天起满足**（`waits`，写在 paths.json 的每个候选、brief 的各结构和 `sequence.json` 的两侧）：每个 wait_months 动作一行：月数、`held_from`（求值日减去已持有的月数；新持有人按求值日取得股份）、`complete_on`，以及 `counted_to`：`payment`；来源地规则读 holding_months_at_period_end（D-jp-8）时为 `accounting_period_end`。后一种情况下，第一笔合格的股息是为 `first_period_end` 分配的股息，即 complete_on 当天或之后付款方会计期间的第一个结束日，会计期间按 `accounting_period_end` 的月日逐年重复；没有这个日期时为 null，`needs` 写明缺它。这些日期不改变税额，也不改变排名。
- **这一笔不等持有期**：某结构需要的持有期这一笔等不了时，这一笔也可以走同一结构去掉等待（它的变体），按变体的税；搜索只保留等待的那个。
- **诊断**（`brief.diagnosis`）：现状哪里有问题，每条带数字：钱到不了终点、压在未确认判断点上的税、第一名依赖的行为条件、会改变方案而客户没说的选择、历史股息的可退税额和对不上的地方。只取自其他产物。
- **必须写出的数字**（`brief.must_state`）：第一名的税；没说而会改变方案的选择，写汇入且结构不变时的税、那时排第一的结构的税和改走它省下的钱；这一笔和以后各笔税额不同时各自的税，以及顺序反过来的代价。取整到货币单位；案卷服务的 report_check 会报出报告里缺的那个。

### 4.8 穷举基线

`check.py` 对同一张图做深度优先的完全枚举（跳数 ≤ 上限），对每条路径按 §4.5 算总税区间，取非支配集，与 labels.json 的前沿比对：前沿必须等于枚举的非支配集（标签截断时允许前沿 ⊆ 枚举集并标记）；没有截断时，前沿的每个标签必须是与它相等的枚举路径里路径排在最前的那条（§4.2）。当前规模（法域 11、跳数 ≤ 3、动作叠加 ≤ 3）下枚举是 10³–10⁴ 条路径、秒级，所以基线永远可跑；标签算法的价值在规模长大时仍然精确，而不是在今天更快。

### 4.9 规模

节点 ≤ 11 × 2 × 资源状态数；边 = 法域对 × 动作组合；每边一次 `eval_flow`（毫秒级）；标签数受非支配集和上限约束；分支 ≤ 2³ × 前沿路径数。整轮秒级到分钟级，可全量重跑。

### 4.10 指定路径、执行要件、两轮差异

三个按需的只读功能，都不改搜索，只是对已有函数的调用加落盘：

- **指定路径**（`evaluate --path <node;node;…> [--moves …]`）：调用者给一条路径（可以不在前沿，可以是客户自己的想法），本层按 §4.1 的方式建它的边、按 §4.5 算税、按 §4.6 分支、按 §4.7 算差额、暴露额、一次性成本，产物格式与前沿候选完全相同，cand_id 以 `x-` 开头并写进 paths.json（标 `requested`）；每跳取图里带所请求动作的边（按 move.csv 的顺序匹配，与给出的顺序无关），没有就取不带动作的边：候选的 `moves` 是实际所评价边上的动作，`moves_requested` 是所请求的，`moves_not_applied` 按跳列出未用上的动作及原因（不是 move.csv 的动作、是路径动作、是主体动作（节点属性）、同一动作请求了两次、参数不在该动作的取值范围内、不允许重组、超过 max_moves、客户的行为条件、precondition 为假、precondition 无法求值、或图里没有这条边），税额不会挂上它没有包含的动作（2026-12-27，缺陷 70）；参与 deltas 但不改变 ranking 的名次（排名只对前沿和候选 0）；路径用到的法域没有六格齐全则报错不猜。
- **执行要件**（`requirements`）：对每条候选（含 `x-` 路径）每跳，取该跳输出项里取用的有利效果（cap、exempt、share、credit、协定口径），调规则层 `requirements(slot_key, effect)` 得条件树（变量、参数、谓词、procedure 原句）和 `reference_params`（期限、证明年度、门槛），原样落 `requirements/<cand_id>.json`，每项带 cite_ids。不排步骤、不算日期；报告的行动清单从这里取，和税额同版本。
- **两轮差异**（`diff --against <另一产物目录>`）：对两轮产物按 cand_id / branch_id 对齐，列出：排名变化（谁上谁下、新出现、消失）、每个分支两侧区间的变化、未决项的新增 / 消失 / 分辨力变化、一次性成本与暴露额的变化、version.json 里哪些输入项的哈希变了，以及 `engine_changed`（optimize.py、rule.csv、param.csv、doc.csv 各自是否变了；version.json 记 `engine_sha256`），使输入不变时的换位有来由。只列差异，不解释原因。两轮 move.csv 或规则层版本不同时标 `incomparable` 并仍输出。

### 4.11 迁移付款公司（2026-12-19）

只在输入带 `relocation` 时运行，即付款公司迁往境外的数字，全部用同一币种：`assets_value`（全部资产可变现价值）、`assets_tax_basis`（资产计税基础）、`liabilities`（负债）、`liquidation_costs`（清算费用，含职工工资、社会保险费和法定补偿金）、`retained_earnings`（累计未分配利润和累计盈余公积）、`currency`，可选 `to`（客户愿意考虑的地区）、`company_facts` 和 `payer_facts`（决定公司税率的规则变量，如 paid_in_capital、营业额，分别是迁移后和迁移前的公司）。股东投资成本取 `valuation.<付款公司>.cost_base`。代码：`optimization/tools/relocate.py`。

- **迁出。** 付款方所在地公司的 exit 格（`<jur>|company|exit|*`）给出清算所得的税率。内地（D-cn-11）：清算所得 = assets_value − assets_tax_basis − liquidation_costs；剩余资产 = assets_value − liquidation_costs − 清算所得税 − liabilities；股东分得的剩余资产中，不超过其按比例享有的 retained_earnings 加税后清算所得的部分为股息，按现状一跳（c0）的下限和上限计税；其余超过投资成本的部分为投资转让所得，按股东转让付款公司股权走 restructure 格计税。迁出的一次性成本 = 股东按比例承担的公司清算所得税 + 股息部分的税 + 转让所得部分的税，折成款项币种（缺数字标 `relocation_inputs_missing`）。付款方所在地没有公司 exit 规则时，标 `company_exit_not_covered` 并停止。
- **公司税。** 任何地区公司的公司税都从规则层读，不读单个参数：取 `<jur>|company|final|*` 格里的征税规则（rate、schedule、surtax），不含该格的股息减免，按该地区币种的利润计算（分档税率得出实际税率）。条件未定的减低税率是一个判断点：下限取对集团有利的税率，上限取另一个（`points` 键 `corporate_tax`，附所需事实）。往这个格里加的制度（中小企业税率、部分免税、带条件的优惠）不改代码就进入比较。本次付款背后的税前利润按付款方的下限税率从金额倒推（客户给了 payment.payer_tax_rate 时用它）。
- **当地的公司。** 对图里付款方以外的每个公司所在地 X（给了 `to` 时只看其中的）：集团在 X 没有公司时，设一家新公司（kind `relocate`），在 X 注册并管理、非上市，股东和持股比例不变而 holding_months 为 0；集团在 X 已有公司（收款方或某个实体）时，业务并入该公司（kind `merge`）：由它付款，写明持有它的一方收款，持股比例和持有期照原样，集团其余部分不变；如果该公司本身就是目的地，利润就留在那里（`kept`，没有股息）。两种情况下，优化器都以该公司为付款方、plan 模式再跑一次，payer_tax_rate = 它的标准税率，去掉客户关于本次付款的行为条件，金额 = 交完公司税后剩下的利润。`relocation/<X>/` 只写汇总产物（brief、tax、ranking、deltas、scenarios、open_items、sequence、premises）；图、搜索记录、paths、branches、variants、gap 以及逐候选、逐分支的文件都不写，因为比较只读 brief。以下情况跳过 X 并写明原因：该格没有征税规则；X 的公司税本身已不低于不迁出的最优结构；集团在当地的公司没有写明由谁持有。
- **在原地管理。** 读迁出地的居民判定格：公司在 X 注册、在迁出地管理时是否为迁出地居民。是的话，该行带判断点 `managed_in` 及其规则，全不利时的数字至少等于不迁出的数字。
- **比较口径。** 研究里所有行都按每 100 税前利润的税比较：付款公司的实际公司税率 + (100 − 该税率) × 其第一名结构的 per_100；全有利用下限税率，全不利用上限税率。"不迁出"那一行用付款方的税率和主运行的第一名结构。每次节省 = 本次股息背后的税前利润× 每 100 的差额 / 100，分别对比不迁出和现状；回本次数 = 一次性成本（上限：迁出加新结构所需的重组）/ 对比不迁出的节省（下限）。每行写明条件：当地的公司在 X 有管理和人员。
- **产物。** `relocation.json`（各行按全有利下限排序，迁出成本及其组成，跳过的地区）；`brief.json` 增加 `relocation`（from、basis、best、notes、flags）。主排名不变：没有公司迁移时仍按每笔股息口径。

## 5. 产物

全部 JSON，UTF-8，键名英文。每个文件头部带 `version`（与 version.json 相同的哈希），不同轮的产物不混用。

- `graph.json`、`labels.json`、`paths.json`：§2 结构；hop_facts 原样保存（含调用者给的出处字段，优化层不改）。
- `hops/<cand_id>.json`：规则层输出项原样（每跳八项）；分支重算的项放 `hops/<branch_id>.json`。
- `transfers/<cand_id>.json`：每次持股变化的 `eval_transfer` 输出项原样；`penalty/<jur>.json`：用到的 penalty 格输出项原样。deltas 里的 `items_ref` 指向这两处。
- `tax.json`：§4.5 的每跳分量与总计，两侧；每跳另带 prior、prior_own（本跳之前已负担的税）、underlying、cfc_inclusion，留存伪跳标 retention；每个分量标它来自哪个输出项（`hop, slot_key`）。
- `brief.json`：读者先看的短版：用语（terms）、第一名、现状、在某个情景下排第一或第二的结构（全有利和全不利两种情况的税、一次性成本、每次省的税、回本次数、在哪些情景排第一）、情景表（只列会换掉第一名或改变金额的情景，其余计数）、推荐结构和现状自己的判断点（两种答案下的第一名和得失）、会改变结论的缺口、其余结构的数量。不含新数字，全部取自其他产物。
- `scenarios.json`：§4.7 的情景表全量。
- `sequence.json`、`premises.json`、`conduct/<键>/`（客户行为条件反过来的那次运行），以及 `brief.json` 里的 `conduct`、`sequence`、`premises`、`diagnosis`、`must_state`：§4.7a。
- `past_payments.json`：有 `past_payments` 输入时才有。每笔按当时日期重算现状这一跳：法定税额、协定税率、可退金额（前提是当年判断都有利）、退税期限（`<jur>.outbound_wht.refund_claim_years`，有 tax_settled 时从结算日起算，否则从付款日起算并在 limit_note 写明），以及税额、净额对不上的说明。
- `ranking.json`、`deltas.json`、`open_items.json`：§4.7；ranking 每行另带 `answers_assumed` 和 `range_all_branches`（该候选所有判断结果下的最宽区间）和 `structure_rank`；deltas 里的 `exposure_if_denied` 每个分量标它来自哪个 penalty 格和哪条规则。
- `gap.json`：规则层 `gap` 对每条边的结果，以及因库不全被排除的地区。
- `requirements/<cand_id>.json`、`diff.json`：§4.10（`diff.json` 写进两个产物目录中的第一个，另一个记为 `against`）。
- `input.json`：交给 `run` 的输入文件原样（§8）；`check.py` 据它重建这一轮。
- `version.json`：输入哈希——事实、终点集合、move.csv、限制、硬约束、汇率表（fx.json）、核算日、作价输入、回本上限，逐项哈希再合成总哈希，缺省的项哈希空串——`rule.version()`、生成时间、限制参数。任一项变了总哈希就变，"同输入同产物"按总哈希判。

产物不含任何文字性结论。一次性成本里能算的（转让所得税、印花税）有数、有出处；算不了的只有名字（`costs_unquantified: ["indirect transfer reporting"]`），没有数。

## 6. 函数集与接口

所有函数只读、确定性。CLI 在 `optimization/tools/optimize.py`：

| 函数 | 输入 → 输出 |
|---|---|
| `run` | 事实文件、终点集合、日期、模式、假设、限制 → 整个产物目录 |
| `graph` | 同上（不搜索）→ graph.json |
| `labels` | graph.json → labels.json |
| `paths` | labels.json + 现状 → paths.json、hops/ |
| `fork` | 一个候选 + 其 hops → branches |
| `evaluate` | 一条指定路径 + 同 run 的输入 → 该路径的 hops / transfers / branches / tax / deltas，cand_id `x-…`，写进同一产物目录 |
| `transfers` | 一个候选 + 现状 + 作价输入 + fx.json → transfers/<cand_id>.json（每次持股变化一组 `rule.eval_transfer` 输出项） |
| `requirements` | 一个候选 + 其 hops → requirements/<cand_id>.json（规则层 requirements 与 reference_params 原样） |
| `rank` | tax.json + 一次性成本与按次回本（§4.7）→ ranking.json |
| `delta` | 两个 branch_id → 差额 |
| `exposure` | 一个分支 + 其全不利分支 + penalty 格 + 核算日 → deltas 里的 exposure_if_denied |
| `one_off` | transfers/<cand_id>.json + 作价输入 + fx.json → deltas 里的 one_off_cost、saving_per_payment、payback_payments |
| `diff` | 本产物目录 + 另一产物目录 → diff.json |
| `version` | → 打印规则层与数据库的版本（`version.json` 本身由 `run` 随产物写出） |

汇率表由 `tools/fx.py` 另行生成（§3），`run` 只读入；它不是 optimize.py 的子命令。MCP 形式见 `optimization_mcp_spec.zh.md`。

事实怎么来、判断点怎么答、产物怎么写成报告，都不在本规范里；对输入的唯一要求是合法（变量名、地区代码、答案三值），不合法报错不猜。

## 6a. MCP 服务 `tax-opt`

见 `optimization/optimization_mcp_spec.zh.md`（2026-11-01，最小集：run / evaluate / diff / fx 与产物切片读取）。

## 7. 校验

`optimization/tools/check.py` 对一个产物目录报错的情形：

1. 候选 0 缺失；路径用到的动作不在 move.csv；precondition 不成立的边出现在图里；边重复；
2. 任一跳的输出项与现场重跑 `rule.eval_flow` 不一致（数值、rules_applied、pending、assumptions）；transfers/ 与现场重跑 `rule.eval_transfer`、penalty/ 与现场重跑 `rule.eval_cell` 不一致；
3. 边权不等于按 §4.5 从输出项重算的值（`amount_dependent`、`prior_dependent` 的边按所属标签重算，穷举基线也一样）；标签的累计权重不等于沿 pred_label 回溯的边权之和；floor > ceiling；hops 里的 `amount_payee_ccy` 不等于 amount × exp(−w) × fx.json 里的汇率；
4. 前沿与 §4.8 穷举基线的非支配集不一致（截断除外），或在相等的路径里留的不是排在最前的那条（§4.2）；标签集里存在被支配的标签；
5. tax.json 不等于按 §4.5 从输出项和每跳记录的 prior 重算的值；排序不符合 §4.7 的键；deltas 不等于按 tax.json 重算的差；variants.json 的税不等于从其 hops 重算的值，if_move_not_kept 不等于按 variants.json 重算的差；不完整的分支参与了支配；
6. 分支的答案没有作为 assumptions 出现在对应输出项里（把假设当事实）；
7. 产物里出现了不在输出项或 move.csv 里的数字；version 哈希与输入不符；
8. 暴露额不等于按 §4.7 从 tax.json 和 penalty 格重算的值；利息超过 interest_cap；罚款不在 [fine_min, fine_max]；一次性成本不等于按 §4.7 从 restructure 格和输入重算的值；

9. requirements/ 里任一条件树与现场重跑规则层 `requirements` 不一致；`x-` 路径参与了 ranking 的名次；diff.json 里的任一差异在两轮产物里对不上（diff.json 对它所指的目录重算；该目录已不在则不过）；
10. `optimization_test.csv` 任一条不过（`check.py --tests`）：`test_id, input, expect`，input 指一个示例输入文件（§8），expect 取 `check.py` 中 `run_tests` 文档串列出的形式之一：`best <路径> <floor> <ceiling>`、`open <键,键>`、`candidates <n>`、`not_kept <路径> <动作> <floor> <ceiling>`（该路径排名最前的分支不照做该动作时多交的税）、`conduct`、`sequence`、`wait`、`tax`、`exit`、`unranked`、`leaving`、`relocation`、`relocation_worst`、`relocation_best`。每条跑进 `optimization/products/test-<test_id>/`，该条查完即删（`--keep` 保留）。
11. `counterfactual_test.csv` 任一条不过（`check.py --counterfactual`）：`test_id, base, change, expect, basis`。每条在一个基准输入上只改一项事实（`change`：`a.b=<json>;...`，答案固定到只剩一个分支），期望某路径连同其动作的税 `tax <路径> <动作|-> <floor> <ceiling>`，或排第一的结构 `best <路径> <floor> <ceiling>`，按 `basis` 所列法条手算得出，不取自运行结果。不过的条目要么是程序的错，要么是对法条的误读，按原文判定，不为让它通过去改法律表。

**不变量**：同输入同产物（哈希相等）；每个数可回到输出项，再由 `rule/tools/trace.py` 回到条文；候选 0 永远存在；边权非负。

## 8. 构建与交付

- `python optimization/tools/optimize.py run --input <input.json> --out products/<case>/`（§3 的每项输入都是输入文件的一个键，见下）；`… version` 打印版本。
- `python optimization/tools/optimize.py evaluate --products products/<case>/ --path 'cn:company;jp:company;sg:individual' [--moves …]`；`… requirements --products …`；`… diff --products products/<case>/ --against products/<case>-v1/`。
- `python optimization/tools/check.py --products products/<case>/`：§7 的检查，错误退出码 1；`python optimization/tools/test_check.py`：§7 第 1、8、9 项的检查各在一份被改动的副本上抓到错误。
- 表：`optimization/move.csv`、`optimization/optimization_test.csv`、`optimization/counterfactual_test.csv`。
- 环境：Python 3.11，只用标准库；只读调用 `rule/tools/eval.py`、`query.py`。
- 交付 = `optimization/` 整个文件夹。

**输入文件**（`run --input`，JSON）：`date`、`mode`、`amount`、`currency`；`payer {jur, facts}`、`payee {jur, subject, facts}`、`payment {…}`（款项事实，含 payer_* 事实）、`answers`、`assume`；`entities {"jur:subject": {facts, holds, holding_pct, holding_months}}`（已知的集团实体，如母公司）；`destinations [[jur, subject], …]`；`limits`、`constraints {exclude, consider, allow_restructure, payback_max, allowed_subjects, receive_at_destination, this_payment_can_wait, declared_to_payee, this_payment_to_payee, declared_on}`（§3、§4.7a）、`as_of`、`fx`（fx.json 路径或对象）、`valuation {"jur:subject": {net_assets, cost_base, appraised_value, property_rich_ratio}}`。示例：`optimization/examples/case001.json`（CASE-001 现状）和 `case001_valued.json`（加了示意性的作价，数字不是案例单据里的）。产物里 `payback_payments` 为 null 表示不回本（每次节省 ≤ 0）或一次性成本未知。

**实现状态（2026-10-31）**：已实现并通过 §7 校验与金标：`move.csv`（6 个动作）、`optimize.py`（run / evaluate / requirements / diff / version，内部 graph / labels / paths / fork / transfers / tax / rank / delta / exposure / one_off / open_items）、`check.py`（§7 第 1–9 项的主要检查、穷举基线、金标）、`optimization_test.csv`（3 条）、`fx.py`。CASE-001：10 个节点、1080 条边、9 条前沿候选、48 个分支、秒级到分钟级；`evaluate` 过的指定路径（经日本）进同一产物目录。边界（不是简化）：新实体的事实只有动作设的两项（注册地、管理地）加继承的集团事实，其余进未决项；增持动作只计买方一侧印花税，卖方的税不是客户的成本；居住国抵免按居住格的 credit 效果算，没有该效果的地区标 no_credit；现状不在终点集合时列为不完整（差额仍对它算）；除现状一跳外所有跳按 plan 模式求值，结构变量缺值进 PLAN 而不是默认为否。第六轮（2026-10-31 晚）：7 号公告第六条第（二）项的推导、个人转让方的累进表输入、转让格未决项的 open_items（kind = one_off）与 derived 的重算（`rerun_branch_with` 对转让读到的变量连一次性成本一起重算，分数读重算后的 one_off）；CASE-001-valued 9 个候选、40 个分支。 已实现：`tools/fx.py`（汇率获取，§3；来源 Frankfurter 的 ECB 参考汇率按日期，open.er-api 补 VND、AED 等并标注为最新价而非当日价）。

**2026-11-02**：判断点按认定地区展开；间接抵免（`credit_underlying`）与内地还原税前所得；CFC 归入（中间跳与留存伪跳，日本只抵受控公司自己的税、内地抵到下层）；个人迁居的离境税；境内一跳计入 100%；收款地币种与款项相同时累进表读金额本身；情景表、结构名次、按情景判定的未决项与缺口；brief 按情景重写并带用语表。示例 `examples/case_cfc_jp.json`、`examples/case_exit_jp.json`，金标见 optimization_test.csv。

**2026-11-08**：动作不照做的代价（§4.7 `if_move_not_kept`、`variants.json`）：标签按税支配时，同一结构"汇入"与"不汇入"只留下便宜的一边，客户若把钱汇入要多交多少不在产物里；现在每个 fact 动作都生成少守它的变体，只评估不排名，差额写进 deltas，brief 的结构行带上。持股链推出的 passes_on_within_12m 不再因候选带 remit 动作而跳过（不汇入时股息照样付往下一家）。金标 `remit_sg.not_kept`（`examples/case_remit_sg.json`，case_end2end 的事实）。

**2026-11-11**：§4.5 库没覆盖案件日期的格不再当 0：预提、计入两格若本国法在该日没有规则生效、也没有不征税记录，标 `value_missing`。起因：越南个人的规则从 2026-07-01 新个人所得税法起，之前日期的越南 5% 股息预提与居民个人的 5% 被静默按 0 计。

**2026-11-11**：§4.2 支配在 `prior_dependent` 边之前改为只剪相等的标签。起因：新加坡个人的累进税率加入后，检查第 4 项发现经越南公司（间接抵免、不还原）的路线被搜索剪掉，穷举基线里却是非支配的（11 条）。金标 `exit_jp.best` 的预期最优路线改为 jp:company→hk:company→sg:individual（5%，最后一跳不汇入）：新加坡个人的反避税分支有了累进税率后，经新加坡公司的路线下限同为 5%、上限更高。

**2026-11-12**：move.csv 的 `wait_months` 加上 6 个月（日新协定的 5% 只要六个月；只有 12 和 24 时，报告让客户等了十二个月）。金标测试 `exit_jp.best` 的期望改为 jp:company→sg:company→sg:individual：有了六个月的等待，这条路线上下限都是 5%，和经香港的路线每个排序键都相同，搜索在相同的标签里只保留一个。

**2026-11-12**：§4.7a，客户自己的行为条件、这一笔与以后各笔、前提、诊断、必须写出的数字；判断点全部不利时的税作同分排序；过往股息可带多种口径，未知键名报错。起因：2026-11-12 的案卷推荐把钱留在新加坡境外、不花成本，而只要钱必须汇入新加坡，直接持有每笔就省 226.1 万元；没有人问过客户。

**2026-11-11**：§4.3 的弹出与截断顺序改写为 (w_floor, w_ceiling)，与代码一致：代码在 2026-11-04 随排序改用有利侧（§4.5，2026-11-02 用户定）一起改了，本节当时漏改。伪代码的前沿一行补上终点按普通支配的筛选（§4.2）。

**2026-12-27**：§4.2/§4.3，相等的标签里搜索保留路径排在前面的那个：先比整条路径的动作总数，再比节点路径，再逐跳比动作（少的在前，再按 move.csv 的顺序），再逐跳比重组。动作少的在前，是因为建议不应让客户多守不必要的条件（2026-11-12 的教训：报告让客户等十二个月，其实六个月就够）。没有这一键的第一版选了经香港的路线，它要 `wait_months(6)` 和 `remit(false)` 两个动作，而经新加坡的路线只要等待一个（AU2 R-4）。截断和前沿用同一顺序，check.py 第 4 项从穷举结果重算（§4.8、§7）。起因：同日的 precondition 修正（§4.4）在持股已是 100% 时不再建 `holding_pct` 边，边因此重新编号，金标 `exit_jp.best` 就在两条每个排序键都相同的路线之间翻转（2026-11-12 的记录）：搜索留下的是按边的顺序先到的那个相等标签。它的预期最优仍是 jp:company→sg:company→sg:individual（一个动作 `wait_months(6)`），现在由规则决定，而不是由边的顺序。税额上下限仍是 5%。

**2026-12-30**：持股期间以付款方会计期间结束日为准的情形（§4.1、§4.7a `waits`）。日本与新加坡、马来西亚、泰国的协定把六个月算到这一天，而不是付款日（口径 D-jp-8）；原来只有 `wait_months`，报告因此告诉客户转让后六个月就够。日本案中，股份 2026-12-25 转入、会计年度 3 月 31 日结束，六个月在 2027-06-25 届满，但第一个合格的会计期间到 2028-03-31 才结束；香港路线的协定算到股息权利确定日，2027-06-25 起合格。该案的税额和排名不变。日本与韩国（六个月）、印度尼西亚（十二个月）的协定同日起在两个方向都按同样方式计算（D-kr-8、D-id-11）；优化层自己读出哪些规则用到 holding_months_at_period_end，这里无需改动。
