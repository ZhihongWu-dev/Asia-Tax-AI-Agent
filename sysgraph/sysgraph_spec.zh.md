# 系统图：规范

本文件是英文主文本 `sysgraph_spec.md` 的中文译本；两者不一致时以英文本为准。它描述本仓库软件系统的图、构建和查询这张图的
工具，以及如何让图保持真实。图的构建规则见 `sysgraph/process/CHARTER.md`，裁定见 `sysgraph/process/LEDGER.md`（二者是图之外
的工作文件）；本文按编号引用裁定（S1、S2……）。本规范不陈述图的任何计数：所有计数由构建打印在 `STATUS.md` 和 `MAP.md` 中；
下文写出的数字都是定义（工具中的常量，并注明所在文件）。

## 1. 图是什么

### 1.1 节点、边、维度

一张有类型的多重图。节点有 id（`<kind>:<rest>`）、种类、所属块和属性；边有源、类型、目标和属性，读作一句话（`src TYPE dst`），
由这三者唯一确定。每种类型属于八个维度之一（`sysgraph/schema/dims.csv`）：D1 结构、D2 代码、D3 数据、D4 治理、D5 验证、
D6 运行时、D7 法律内容、D8 历史。机械节点和边由程序在每次构建时从工作树和 `git log` 抽取；人工整理（curated）的节点和边由各块
编写，每条都带证据（§2.3）。两方都写出的边记为 `mech+curated`。

模式（schema）是 `sysgraph/schema/` 中的数据，归监督者所有：`node_kinds.csv`（种类、id 形式、来源）、`edge_types.csv`
（类型、维度、`impact`、`notify`、`flow`、来源、两端允许的种类）、`roles.csv`（文件角色）、`blocks.csv`（划分）、
`scope.csv`（所有者不再维护的部分）、`waivers.csv`（监督者接受的未核实项）。缺少的种类或类型写进提议者的 `NOTES.md` 提出，
绝不临时自造。

一条边对一次改动起什么作用，由其类型在 `edge_types.csv` 中规定：它**传递**改动（`impact` 为 `src>dst` 或 `dst>src`：D2、
D3、D6、D7；远端也随之改变，改动从那里继续传下去），它**通知**（`notify`：D4、D5；远端需要运行或重读，改动在那里停止），或两者
都不（D1、D8）。`flow` 列说明系统运行时控制传递或数据移动的方向。

### 1.2 节点种类

| 种类 | id | 由谁写 |
|---|---|---|
| `repo`、`block`、`dir`、`sym`、`sec`、`table` | `repo:.`、`block:<B>`、`dir:<path>/`、`sym:<path>::<qualname>`、`sec:<path>#<anchor>`、`table:<path>[::<name>]` | 程序 |
| `file` | `file:<path>` | 程序；其所属块给出角色（`file_attrs.jsonl`） |
| `set` | `set:<glob>` | 某块（`sets.jsonl`）：宇宙中一组同质的文件 |
| `pat` | `pat:<带占位符的路径>` | 其代码产生该运行时制品的块 |
| `cmd`、`mcp`、`mcptool`、`agent`、`flow`、`api`、`env`、`ext`、`req`、`dec` | 见 `node_kinds.csv` | 某块（`nodes.jsonl`） |
| `conv` | `conv:<slug>` | 某块；`conv:scope.<name>` 由程序根据 `scope.csv` 写出 |
| `jur`、`slot`、`lawdoc`、`param`、`rule`、`lawdec`、`var`、`pred` | 见 `node_kinds.csv` | 程序，从法律表和规则表抽取 |

路径为 POSIX 形式，相对于仓库根目录，与磁盘上一致，UTF-8。模式（pattern）的占位符是固定的：`<case>`、`<run>`、`<round>`、
`<agent>`、`<node>`、`<id>`、`<name>`、`<ext>`；文件夹模式以 `/` 结尾。id 依据原件形成，绝不臆造：`sym:` id 是程序找到的定义，
`sec:` id 是程序找到的标题（标题以编号开头时取编号，否则取其 slug），`api:` id 是代码声明的方法和路由。

### 1.3 边的类型

| 维度 | 类型 |
|---|---|
| D1 结构 | `contains`（树：目录、文件、集合、符号、章节、表、模式；类包含其方法，章节包含其子章节，文件或章节包含其需求） |
| D2 代码 | `imports`、`calls`、`invokes`（启动进程）、`exposes`（入口点背后的代码：命令、工具、流程节点） |
| D3 数据 | `reads`、`writes`、`generates`、`configures`、`serves` |
| D4 治理 | `specifies`、`implements`（代码中引用的章节）、`translates`、`governs`（内部规则）、`realised_by`（需求）、`decides`、`documents`、`refers_to`（文本中写出的路径）、`supersedes`、`mirrors`（人工保持一致） |
| D5 验证 | `tests`、`checks`、`expects` |
| D6 运行时 | `runs`、`flows_to`、`prompted_by`、`uses`、`served_by`、`offers`、`calls_api`、`handled_by`、`depends_on` |
| D7 法律内容 | `in_jur`、`in_slot`、`cites`、`uses_param`、`uses_var`、`uses_pred`、`interpreted_by`、`overrides`、`stored_as` |
| D8 历史 | `cochanges` |

`edge_types.csv` 给出每种类型的含义、两端允许的种类，以及由程序、由块还是两者都写。构建拒绝两端种类不被允许的边，也拒绝从
节点指向自身的边（人工整理的 `flows_to` 除外）：函数调用自身不成边（无自环，§6）。

### 1.4 宇宙、集合、模式、仅本地文件、范围

- **宇宙**：`git ls-files -co --exclude-standard`（已跟踪文件和 git 不忽略的新文件），去掉 `sysgraph/process/` 下的工作文件，
  再加上构建的输出（`sysgraph/out/*.csv`、`STATUS.md`、`MAP.md`），无论是否已写出都计入。宇宙中每个文件恰好被覆盖一次：
  由它自己的 `file` 节点，或作为某一个 `set` 的成员。代码、规范、提示词、配置和表格从不放进集合。
- **仅本地文件**：git 忽略、但本机上的系统由其构成的文件，在 `local_files.jsonl` 中声明（`tracked=no`）。凭据文件以角色
  `secret` 声明，从不打开；`.codex/runtime/` 和 `.codex/claude-runtime/` 下的任何文件也从不打开（S72）。
- **模式**：不在 git 中的运行时制品，每类制品一个模式。程序把模式挂在路径前缀与之相符的最近文件夹模式之下，否则挂在其上方
  最近的目录节点之下（S47）。
- **需求**：程序把每个 `req` 挂在其文件中、行范围包含该需求在此文件中第一条证据所在行的最内层章节之下，否则挂在文件之下（S123）。
- **范围**：`schema/scope.csv` 陈述规则（`state`、`since`、所有者的原话）并把节点绑定到规则。程序为每条规则写出
  `conv:scope.<name>`，并向每个目标写一条 `governs` 边。被绑定到状态为 `not_maintained` 的规则的部分留在图中并被标记：
  `brief` 首先说明这一点，如此被绑定的内部规则显示为不再有效，`STATUS.md` 把这些部分的缺陷单独列出。只有监督者修改该表。

## 2. 谁写什么

### 2.1 各块及其来源文件

| 块 | 拥有（`schema/blocks.csv`） |
|---|---|
| T | `sysgraph/`：工具、作为文件的模式表、作为文件的各块来源文件、构建的输出 |
| L | `database/`、`export/`、`.cache/` |
| R | `rule/`、`optimization/`、`validation/` |
| A | `agent/`、`.claude/`、`.codex/`、`.mcp.json`、`cases/` |
| W | `apps/`、`case_end2end/`、`case_end2end_jp/`、`ui/` 以及其他块都不认领的一切路径 |

每个块只在 `sysgraph/blocks/<B>/` 下写入（每行一个 JSON 对象，用 JSON 库写出）：

| 文件 | 一行 |
|---|---|
| `sets.jsonl` | `{"id": "set:<glob>", "glob": ..., "label": ..., "reason": ..., "role": <可选>, "generated": <可选>}` |
| `local_files.jsonl` | `{"path": ..., "reason": ...}` |
| `file_attrs.jsonl` | `{"path": ..., "role": <roles.csv>, "generated": true 或 false, "note": ...}`，块中每个文件节点一行 |
| `nodes.jsonl` | `{"id": ..., "kind": ..., "label": ..., "attrs": {...}, "ev": [...], "status": ..., "note": ...}` |
| `edges.jsonl` | `{"src": ..., "type": ..., "dst": ..., "attrs": {...}, "ev": [...], "status": ..., "note": ...}` |
| `dismissed.jsonl` | `{"candidate": <键>, "reason": ...}`（§5.5） |
| `countersign.jsonl` | `{"edge": "<src> --<type>--> <dst>", "sig": ..., "verdict": "confirm" 或 "dispute", "reason": ..., "ev": [...]}` |
| `NOTES.md` | 60 行内的块说明：它是什么、入口点、存储、未建模的部分、未核实的部分、模式提议 |

带路径的节点（`cmd`、`mcptool`、`req`）由该路径所在的块声明，其他节点由其第一条证据文件所在的块声明；`env` 和 `ext` 可以由
多个块声明（同一个节点）。一条边由其第一条证据文件所在的块编写（`edge.writer`）。**跨块边**（cut edge）是两端不共享任何块的
人工整理边；未编写它的每个端点块都要会签（§5.5）。各块来源文件的角色写在 T 的 `file_attrs.jsonl` 中。模式归监督者所有；
`sysgraph/out/`、`STATUS.md` 和 `MAP.md` 只由监督者的完整构建写出（S12）。

### 2.2 程序抽取什么

- **D1**：目录和文件的树、集合、Python 符号（顶层函数和类，方法挂在其类之下）、TypeScript 导出（用正则表达式识别，只有首行）、
  Markdown 章节（子章节挂在上一级章节之下）、作为 `table` 节点的 CSV 表头和 sqlite 模式（从不打开数据行；从不打开
  `database/clause.csv`），以及树中的模式和需求（§1.4）。
- **imports**（Python）：程序按文件重放 `sys.path`（`resolution` 为 `sibling`、`syspath`、`inherited`；在函数内为
  `lazy=yes`）；TypeScript：只有相对说明符。
- **calls**（Python），依据代码所陈述的内容，从不猜测：`exact` 指同一文件中的定义、from-import、`module.name`、
  `module.module.name`、被再导出的名字、`self.m`、`super().m`、类和基类的方法、`Class(...).m()`，也包括
  `module.Class(...)` 和 `module.module.Class(...)` 形式；`name` 指接收者的类在几行之外被陈述：`v = Class(...)`、注解
  （`def f(g: Graph)`，也包括字符串形式、`Optional[Class]`、`Class | None`）、返回注解指明该类或每个 return 都给出同一个类的
  函数、已知类的实例所持有的属性（也可经过多步，以及由各分支给出同一个类或 `None` 的条件表达式赋值，S124）、每个 return 都给出
  仓库中同一个模块的函数（`imp().impact(...)`、`pm = self.panel_mod(); pm.build(...)`，S124），以及逐项进行的元组赋值。
  作为参数默认值的 lambda 中的调用归属于该函数（S124），除非该 lambda 使用了一个同时也是该函数参数的名字。实例化给出一条到类的
  边和一条到其 `__init__` 的边（`via=instantiation`）。未解析的情形列在 §6。
- **implements**：代码的注释或文档字符串中的 `§n`，解析到其前面所写文档的章节、用文字指明的规范的章节、列表中下一项的章节；
  对于裸的 `§n`，依次解析到同一注释中最后提到的文档、文件开头所写的规范、或文件提到的另外唯一一个具有该章节的文档。
  引用 `sysgraph/process/` 下工作文件的不成边。无法解析的列在 `STATUS.md` 中（§5.5）。
- **refers_to**：文本文件中写出的字面路径，从其所在章节出发；任何地方都不存在的路径是陈旧提及（§5.5）。
- **translates**：`agent/`、`rule/`、`optimization/` 下 `<name>_spec.md` 到 `<name>_spec.zh.md`（AGENTS.md 的 Conventions）；
  其他每一对都由人工整理。
- **governs**：来自范围规则（§1.4）。
- **D7**：来自法律库表和规则表：`cites`、`uses_param`（也包括条件 `listed(<prefix>, <var>)` 可能指向的每个参数
  `<prefix>_<x>`，标记为 `via=listed`，S124）、`uses_var`（也从派生变量到它的输入变量，标记为 `via=inputs`）、`uses_pred`、`interpreted_by`、`overrides`、`in_jur`、`in_slot`、
  `stored_as`，以及从 `table:rule/rule_test.csv` 到每条有黄金测试的规则的 `tests`。效果为 `schedule:<base>_bracket_1_rate` 的规则会读该税率表的每一档，
  以及求值程序代入的两个金额（`other_taxable_income`、`amount_payee_ccy`），标记为 `via=schedule`。
- **D8** `cochanges`：至少 `MIN_COMMITS` 个、每个最多涉及 `MAX_FILES` 个文件节点的提交共同修改过的两个文件节点
  （`sysgraph/tools/sg_history.py`：2 和 25）。
- **候选项**：十个清单，列出程序在代码中看到、应由某个人工整理节点或边说明的内容（§5.5）。

### 2.3 块写什么

每个人工整理的节点和边都有 `ev`：一个或多个 `{"path": ..., "quote": ...}`；引文是该文件某一行中逐字的一段，长度为
`QUOTE_MIN` 到 `QUOTE_MAX` 个字符，出现在多于 `VAGUE` 行时警告为含糊（`sysgraph/tools/sg_curated.py`：10、240、3）。
路径是宇宙中的文件或已声明的仅本地文件，绝不是凭据、封闭文件夹或构建的输出。`status` 为 `verified`，或为带说明的
`unverified`；一条边显示的位置是其第一条引文的第一处命中，若引文位于源符号自身的行内，则取那里的命中（S97）。各项义务见章程
§7（O1 至 O14）。块最常用的规则：

- `generates` 从写出生成制品的文件或命令出发，每个标记为 `generated` 的制品恰好一条；`reads` 和 `writes` 位于其自身函数体
  执行访问、构造被调用方所访问的路径、或（对 `writes`）构造被调用方所写内容的那个符号上；或位于其构造函数加载该制品的类上
  （章程 §7 第 1 至 4 款）。代码把文件夹作为整体操作，或在其中写入没有自己节点的文件时，才在文件夹上写生产边（S84）；模式指明的
  是一个位置，而不是落在任何地方的某类文件（S120）。
- 打开按名称交给它的任意表的辅助函数不持有 `reads`；这条边位于在其自身行内写出该名称的调用方（S118）。函数接收一个对象并调用
  它的某个固定方法时，若对象的类对每个调用方都相同，接收函数上的边成立；若类随调用方而变，则在每个交出该对象的调用方上写边
  （S122）。
- `exposes` 从在其自身行内以接口声明该入口的函数出发（嵌套的包装函数，或 `main` 的参数解析器），以及从这段声明代码自己调用的
  每个函数出发；仅按名称注册不声明接口（S115）。
- 程序看不到的调用或导入以 `"attrs": {"dynamic": "yes"}` 人工整理；经由交给辅助函数的函数进行的调用，从交出该函数的函数写起
  （S93）。
- 只有用户指定位置、或位于检出目录之外的输出不是图中的制品：所属块在其 `NOTES.md` 的“Not modelled”下写明符号及其行号（S119）。

## 3. 工具

Python 3.11，只用标准库，位于 `sysgraph/tools/`；从仓库根目录用 `C:/Coding/Anaconda/envs/tax/python.exe -X utf8` 并设置
`PYTHONDONTWRITEBYTECODE=1` 运行。工具读取工作树，只写出自己的输出。

### 3.1 build.py

```
python sysgraph/tools/build.py                       full build: writes sysgraph/out/, STATUS.md, MAP.md (the supervisor only)
python sysgraph/tools/build.py --check [--block B]   the same, writing nothing; --block shows the violations of one block
       [--candidates] [--cut] [--stale] [--max N]    also B's open candidates / the cut edges B has to sign / the stale
                                                     mentions with their keys; N violations printed (default 40)
python sysgraph/tools/build.py --out DIR             a full build that writes every output into DIR, a folder outside
                                                     the repository (for tests); not together with --check
python sysgraph/tools/build.py --check|--out DIR --try TRY
                                                     read the files under TRY in place of the originals: a change is
                                                     tried without touching the working tree (§5.6)
```

（完整构建写出 `sysgraph/out/`、`STATUS.md`、`MAP.md`，只由监督者运行；`--check` 同样构建但不写任何东西，`--block` 显示一个块
的违规；另可列出该块的未结候选项、该块要会签的跨块边、带键的陈旧提及；打印 N 条违规，默认 40；`--out DIR` 把每个输出写进仓库
之外的文件夹 DIR，用于测试，不能与 `--check` 同用；`--try TRY` 用 TRY 下的文件代替原件来读，不动工作树就能试一处改动（§5.6）。）

它打印违规、每块一行和汇总行；只有当错误、未结候选项、未确认的跨块边以及 `waivers.csv` 未列出的未核实项全为零时才以 0 退出。
每块的各列：

| 列 | 计什么 |
|---|---|
| `errors`、`warnings` | `out/violations.csv` 中该块按严重程度的行数 |
| `open_candidates` | 该块状态为 `open` 的候选项 |
| `to_sign` | 由其他块编写、本块尚未确认的跨块边 |
| `own_disputed` | 本块编写、被其他块提出异议的跨块边：由编写者解决（S125） |
| `unverified` | 该块状态为 `unverified`、且 `waivers.csv` 未列出的节点和边（多个块声明的节点计入每个块） |

所有块的 `to_sign` 与 `own_disputed` 之和等于 `uncountersigned`。汇总行
`nodes= edges= errors= warnings= open_candidates= uncountersigned= unverified= hash=`：`out/nodes.csv` 和 `out/edges.csv`
的行数、`out/violations.csv` 按严重程度的行数、未结候选项、`out/cut.csv` 中状态不是 `confirmed` 的行数、未结的未核实项，以及
`out/nodes.csv` 接 `out/edges.csv` 的 SHA-256 的前 16 个十六进制位。输出经过排序且不含时钟时间：相同的来源给出相同的哈希。

### 3.2 selftest.py

```
python sysgraph/tools/selftest.py [--quiet] [--scratch DIR]
```

把 `blocks/` 和 `schema/` 复制到仓库之外的临时文件夹（系统临时文件夹或 DIR），加入合成的文件和行，在内存中构建，并让构建的
每项检查各失败一次；每个用例一行（`--quiet`：只打印失败项和最后一行）。它不向仓库写入任何东西。每次修改工具后都运行它。

### 3.3 query.py

```
python sysgraph/tools/query.py brief <path|id> [--all]
python sysgraph/tools/query.py impact <path|id> [--up] [--depth N] [--dims D2,D3] [--kinds env,ext] [--all]
python sysgraph/tools/query.py path <path|id> <path|id> [<path|id> ...] [--flow | --carry] [--dims D2,D6]
python sysgraph/tools/query.py neighbors <path|id> [--type T] [--in | --out]
python sysgraph/tools/query.py sample --n N --seed S [--block B] [--source curated|mech] [--type T]
                                      [--what edges|roles|dismissals] [--spread]
python sysgraph/tools/query.py candidates [--block B] [--open] [--list L]
python sysgraph/tools/query.py cut --block B [--jsonl]
python sysgraph/tools/query.py stats
```

每个查询读取 `sysgraph/out/`，或用 `--snapshot DIR` 读取一次测试构建。仓库路径被当作其节点；含空格或 `<>` 的 id 要加引号。

- `brief`：一个节点：角色和标志、范围标记、生成者及其代码和命令、规范、译本、内部规则、需求、文档、读者和写者（也包括经由文件夹
  或类的）、周围文件夹的生产者、测试和检查、运行时连线，以及影响前两层的大小。
- `impact`：按距离列出一次改动传递到的节点，并在起点和每一层旁列出要运行或重读的内容（先是测试和检查，然后是译本、规范、
  内部规则、文档；只提到路径的文本只计数）。列出两层，更深的层只计数（`--depth N`；`--all` 列出每一层并取消每个列表 `CAP` 行
  的上限，`sysgraph/tools/query.py`：40）。`--up`：该节点依赖什么。`--kinds`：只列这些种类的节点。`--dims`：只走这些维度的边。
- `path`：节点之间如何相关（§4.2）。
- `neighbors`：一个节点上的边，按类型和方向。
- `sample`：带种子、可复现的边、文件角色或驳回项的抽样；`--spread` 轮流取每个在用的块和类型。
- `candidates`：候选项清单及其状态。`cut`：块 B 仍需会签的跨块边，每条带其 `sig`，其中包括陈旧的会签（`--jsonl`：
  `countersign.jsonl` 的行，verdict 和 reason 留空）。快照写出之后若有块的源文件或 schema 表改过，`cut` 和 `candidates`
  在 stderr 上说明，并给出能得到当前清单的 `build.py --check`（§5.5）；对 `candidates` 而言，宇宙中的其他文件也算在内，
  因为代码的改动会打开或了结候选项。`stats`：快照的计数、汇总行和哈希、范围规则。

### 3.4 输出

完整构建写出 `sysgraph/out/nodes.csv`、`edges.csv`、`candidates.csv`、`cut.csv`、`violations.csv`、`sysgraph/STATUS.md` 和
`sysgraph/MAP.md`，并删除 `sysgraph/out/` 中的其他所有文件。`STATUS.md`：各道关卡、覆盖、计数、候选项、跨块边、违规、机械层、
范围规则、图所显示的缺陷（每个清单说明它计什么）、传递关系的核心以及图的度量；每个数字都由该次构建计数。`MAP.md`：各块及其
来源、在用的种类和类型、入口点，以及 §4.1 的问题表；最多 `LIMIT` 行（`sysgraph/tools/sg_map.py`：200；先缩短最长的列表）。
两者都由 `cmd:sysgraph/tools/build.py` 生成，从不手工编辑。

## 4. 查询图

### 4.1 问题类型及其调用

每个调用前加 `python sysgraph/tools/query.py`。关于受影响什么或需要什么的回答，是 `impact` 的分层列表：第 1 层是单条边到达的
节点；每个节点旁的那一行就是那条边。

| 问题（章程 §9.2） | 调用 | 读什么 |
|---|---|---|
| 谁生成这个文件，能否手工编辑 | `brief <path>` | 第一行（角色、`generated`）和 “generated by”：生成的文件通过其生成者修改 |
| 修改这个符号后要运行哪些测试和检查 | `impact <sym id>` | 起点旁和每一层旁的 “to run or re-read” |
| 哪些代码实现这个规范章节，哪个译本必须跟进 | `brief sec:<path>#<anchor>` | “specifies”、“implemented by”、“translations” |
| 一份法律库文档被重新切分：哪些参数、规则、决定和测试受影响 | `impact lawdoc:<id> --depth 4` | 各层（引用它的参数和规则、读取这些参数的规则）和 “to run or re-read”（测试） |
| 谁读、谁写这个案卷文件 | `brief pat:cases/<case>/<...>` | “read by”、“written by”、“generated by” 以及周围文件夹的生产者 |
| 哪些内部规则约束这条路径 | `brief <path\|id>` | “house rules that govern it”（文件夹上的规则作用于其内部；不再维护的会被标记） |
| 报告 PDF 向上游依赖什么 | `impact pat:cases/<case>/report/<run>/briefing.pdf --up` | 上游各层，最近的在前（--depth N，--all 列出每一层） |
| 这个组件需要哪些环境变量和外部依赖 | `impact <path\|id> --up --kinds env,ext --all` | 按距离列出的 env 和 ext 节点 |
| 什么实现了这项需求 | `brief req:<path>#<item>` | “realised by”，每行带该部分的状态和需求本身的状态 |
| 这个智能体能调用哪些 MCP 工具，由哪些代码提供 | `brief agent:<name>`，然后 `brief mcp:<server> --all` | “uses”（它的服务器）；然后 “runtime wiring (out)”：提供的工具和服务该服务器的文件 |

`brief mcptool:<path>::<tool>` 指出暴露某个工具的函数。所有者是否仍维护某部分，写在 `brief` 的前几行。否定的回答是图的回答，
不是系统的回答：“the graph has no carry walk from A to B” 对系统本身什么也没说（S60）。

### 4.2 如何询问一条路径

- `path A B --flow`：按 `flow` 列所述的流向行走：调用方到被调用方，入口点到暴露它的代码，流程节点到下一个节点和它运行的智能体，
  写者到制品再到读者，提示词进入其智能体，法律文档到规则。用于经过调用、流程、工具以及 写者 -> 制品 -> 读者 的链条。
- `path A B --carry`：A 的改动传递到 B 的链条，与 `impact A` 到达 B 的方式相同。用于内容经由返回值回来的地方（读取并返回的被
  调用方、求值器到优化器、服务器到智能体）：那里有传递行走，没有流向行走。
- `path A B C ...`：行走依次经过各站点，逐段进行。长链要给出站点，站点是符号和制品（函数、被写和被读的文件或模式），不是 `cmd`
  节点：两个远端之间的最短行走未必就是那个机制，而且在传递关系的核心内部总存在一条。
- 不带两者的 `path A B`：沿任一方向的边；它只说明两个节点如何相关。

长度相同的行走中，终止于所问节点的排在终止于其内部节点的之前（S92）。

### 4.3 行走如何读边

- 起点代表它自身及其内部的一切（文件代表其符号、章节和表，类代表其方法，章节代表其子章节）；行走到达的节点只代表它自身。
- 终止于 `repo:.`、目录、集合或文件夹模式的边作用于其内部。对于 `generates` 和 `writes`，由最近的生产者决定：只有当内部节点
  没有自己的生产边、且两者之间没有文件夹有生产边时，文件夹的边才代表该节点（S78）；`brief` 把其他文件夹的生产者单独列出，
  `impact` 写出这样的文件夹及其内部它不代表的节点数。
- 类上的 `reads` 或 `writes` 边作用于其方法（S55）。
- 一次改动作为代码到达的代码文件，不把改动传给读取其字节的读者：对于不是起点、也不是经由 `writes` 或 `generates` 到达的文件，
  不沿终止于它或其周围文件夹的 `reads` 和 `serves` 边前进（S59、S91）。流向行走没有这条规则。
- 绑定在节点容器（其文件、其类）上的通知边会为该节点列出；不会从那里继续传递。

## 5. 维护

仓库每次改动后都重建图：对工作树运行 `build.py --check`，由监督者运行完整构建来发布快照。程序能看到的东西都不手工存储，因此机械
层自动跟随每次改动；人工整理层由其所属块维护。

### 5.1 代码改动之后

运行 `build.py --check --block <B>`。不再出现在其文件中的证据引文会失败（§5.4）：打开代码，然后把引文移到新的行，或修改、删除
这条边。新的脚本、路由、MCP 工具、环境变量读取、数据文件名、进程启动或函数会打开一个候选项：写出节点或边，或附理由驳回。程序
现在自己能找到的人工整理 `calls` 会被警告为 `edge.redundant`：删除该行。然后在测试构建上询问 `query.py impact <改动的节点>`，
得到要运行或重读的内容。改动可以先在不动工作树的情况下试一试（§5.6）。

### 5.2 规范改动之后

章节会重新抽取：代码中不再能解析的 `§n` 引用出现在 `STATUS.md` 中（§5.5）；引文已改变的 `specifies`、`governs`、
`realised_by` 或 `documents` 边作为陈旧证据失败。重读 `brief <规范章节>` 在 “specifies” 和 “implemented by” 下列出的内容，
并修改 “translations” 指出的译本（以主文本为准）。

### 5.3 表格改动之后

法律表或规则表：D7 边自动跟随；`impact table:<path>` 或 `impact lawdoc:<id>` 列出受影响的内容。`sysgraph/schema/` 中的模式表：
归监督者所有；工具按名称读取其列，缺列的表会以该表的名称终止构建。工具中重述种类、类型或角色的列表带有 `mirrors` 边：该表的
`brief` 在 “kept consistent by hand with” 下列出它们。

### 5.4 陈旧证据、未覆盖文件、新入口点如何显示

| 事件 | 构建打印什么 |
|---|---|
| 证据引文所在的行改变了 | `error G3 evidence.bad`：“is not in the file”（或 “differs in blanks”、“is spread over several lines”），附该行的 `file:line`，前提是引文只出现在那一行；引文若还出现在文件的其他行，仍会在那里被找到：什么也不打印，边的位置移到下一处命中（§6 第 14 项） |
| 宇宙中出现新文件 | `error G2 attrs.missing`：“a file of the universe that no source covers”；其所属块在 `file_attrs.jsonl` 中加上角色或把它放进集合 |
| 已声明的文件被删除 | 其行上的 `error G2 attrs.nofile`，以及其节点上各边的 `edge.dangling` |
| 新的入口点 | 一个未结候选项：`cli:<script>[ <sub>]`（`__main__` 守卫、子命令、npm 脚本）、`route:<METHOD> <route>`、`mcptool:<module>::<tool>`、`mcpserver:<json>:<name>`；没有任何调用的新函数：`nocaller:<path>::<qualname>` |
| 已会签的边改变了 | `warning G7 sign.stale`：在用新的 `sig` 重新会签之前，该边算作未会签 |

### 5.5 候选项、驳回、会签

候选项清单以及说明每项的方式：

| 清单 | 键 | 由什么说明 |
|---|---|---|
| `cli` | `cli:<script>`、`cli:<script> <sub>`、`cli:npm:<script>@<dir>` | 该文本的 `cmd` 节点，带一条指向它的 `exposes` 边 |
| `env` | `env:<file>:<NAME>`（读取）、`env:<file>:<NAME>:set`（写入） | 从该文件的某个节点到 `env:<NAME>` 的 `reads`（写入：`writes`）边 |
| `data` | `data:<file>:<name>` | 该文件的某个节点与路径或模式以 `<name>` 结尾的节点之间的人工整理边（或机械导入） |
| `proc` | `proc:<file>::<symbol>:<callee>:<hash>` | 从启动处所在符号出发的 `invokes` 边 |
| `dynload` | 同样的形式，用于 `importlib`、`runpy`、`__import__` | 人工整理的 `imports`（`dynamic=yes`），引文位于该符号内 |
| `mcptool` | `mcptool:<module>::<tool>` | 该节点，带一条 `exposes` 边和一条 `offers` 边 |
| `mcpserver` | `mcpserver:<json file>:<name>` | 带 `served_by` 边的 `mcp:<name>` |
| `route` | `route:<METHOD> <route>` | 带 `handled_by` 的 `api:<METHOD> <route>` |
| `call` | `call:<file>:<METHOD> <route>` | 从该文件的某个节点到该端点的 `calls_api` 边 |
| `nocaller` | `nocaller:<path>::<qualname>` | 指向该函数的人工整理 `calls`（`dynamic=yes`）；否则驳回 |

`nocaller` 列出程序解析出的调用都没有进入的 Python 函数或方法，入口背后的代码、路由的处理函数和语言调用的方法（`__name__`）
除外。它也列出导出的 TypeScript 函数或类（S134）：在自己的文件或导入它的文件中（以导入时给它的名字）按名字被使用、且没有
`calls` 边进入。使用指调用 `name(`、JSX 元素 `<Name`，或把名字作为值交出；名字出现在注释、字符串、导入语句、导出列表或它自己的
声明中不算。候选项显示第一处使用（`used at <file>:<line>`）。导出的常量是数据，不列出；导出对象的方法（`apps/web/src/api.ts` 中的
`api`）没有符号。程序不解析任何 TypeScript 调用，因此每个这样的符号都保持未结，直到其所属块从含有调用行的导出符号写出一条
`calls`（调用经由一个值时 `dynamic=yes`），或驳回它。

驳回是候选项所属块的 `dismissed.jsonl` 中的一行：`{"candidate": <键>, "reason": <这一处实际是什么>}`，理由至少 `REASON_MIN` 个字符（`sysgraph/tools/sg_base.py`：10；会签的理由也是）。
以 `dead:` 开头的理由表示没有任何东西调用该函数；`STATUS.md` 把它列入缺陷。另有两种键说明缺陷但不关闭任何关卡：

- `stale:<提及所在文件>:<所写的路径>` 说明一个陈旧的路径提及（`build.py --check --block B --stale` 列出这些键）。
- `cite:<引用所在文件>:<行>:§<n>` 说明代码中一个不指向仓库内任何规范的章节引用（法规、切分器所切的法律；S117）。`STATUS.md`
  在这样的引用旁显示该键。一行说明该行上该编号的每一处引用。可能指向某个规范章节的引用（写在规范名称之后的，或裸的 `§n`）改用
  一条从所指章节到引用文件的人工整理 `specifies` 边说明，以引用所在行为证据；为它写 `cite:` 行是错误（`dismiss.cite`）。

`STATUS.md` 把每个已说明的项目与仍需处理的项目分开列出。

跨块边带有 `sig`：对其两端、类型和证据的（路径，引文）对计算 SHA-256，取前 12 个十六进制位，不含行号。未编写它的每个端点块在
打开证据之后用 `query.py cut --block B --jsonl` 会签：`confirm`，或附 `ev` 的 `dispute`。`sig` 不再与边相符的行是陈旧的
（§5.4），`cut` 会再次列出它；所指的边已不存在的行是 `sign.gone`。`cut` 读取快照：已发布的快照只与上一次完整构建一样新，
所以在两次完整构建之间，当前的清单是 `build.py --check --block B --cut`，或在测试构建上运行 `cut`（先 `build.py --out DIR`，
再加 `--snapshot DIR`）。

### 5.6 改动之前先试一试

`build.py --check --try TRY`（或 `--out DIR --try TRY`，得到一个由 `query.py --snapshot DIR` 读取的测试构建）把仓库之外的
文件夹 `TRY` 下的每个文件当作同一仓库路径上的文件来读，代替原件；`TRY` 下有而仓库中没有的文件算作宇宙中的新文件，除非 git 会
忽略它。其余一切都从工作树读取，工作树保持不动；普通构建拒绝 `--try`。步骤：

1. 在仓库之外建一个空文件夹，例如在自己的草稿文件夹中：`TRY`。
2. 把要改的每个文件复制到它下面的仓库路径上（`TRY/agent/tools/sections.py`）；块的源文件（`TRY/sysgraph/blocks/A/edges.jsonl`）
   或新文件也一样。
3. 修改这些副本。
4. 运行 `build.py --check --try TRY --block <B> --candidates`：得到改动后状态的违规和未结候选项。要看影响，运行
   `build.py --out DIR --try TRY`，再运行 `query.py impact <node> --snapshot DIR`。
5. 完成后删除 `TRY`（和 `DIR`）。

`--try` 显示不了的：删除一个文件（宇宙是 git 的清单，由 `TRY` 扩充）、git 历史的改动（D8 读自仓库的日志）、忽略规则（读自
工作树的 `.gitignore`）。

## 6. 局限

图没有记录、或只记录了一部分的内容：

1. **未解析的调用**：在无注解的参数或其属性上调用的方法；由循环、`with`、海象运算符或单个值的解包绑定的名字；由这种解包设置、
   或被两处赋值赋予不同类的属性；交出去在别处调用的函数（`guard(g, b, where, one_node, ...)`）；从表中或按名称取得的函数；以
   另一个名字保存的函数或绑定方法；列表或字典中的值（`_cases.setdefault(key, Case(...))`）；返回的元组中的值；复制的对象；
   指明两个类的注解；装饰器；TypeScript 调用。候选清单 `nocaller` 只有在该函数没有其他调用方时才能发现这样的调用；对于不解析
   任何调用的 TypeScript，它列出每个按名字被使用的导出函数或类，直到有 `calls` 边进入（§5.5，S134）。块手工写出该调用（S124、
   S133：人工整理的边保留，直到机械边取代它）。
2. **无自环**：函数调用自身不成边，无论机械还是人工整理；只被自身调用的函数看起来像没有调用方（R-R1-04）。
3. **按名称解析的调用**：接收者的类在几行之外被陈述的地方（`resolution=name`），由读者核对那条陈述，例如
   `database/tools/mcp_server.py:50`（由条件表达式设置的属性）和 `agent/tools/orchestrate.py:968`
   （`module.module.Class(...).m()`）。
4. **指向远端的类边**（S86）陈述的是该类的实例持有从远端读取的法律库（`rule/tools/eval.py`，`RuleSet`：
   `self.lib = lib or Library(db)`）；哪个方法取远端的哪张表不记录，只被交给法律库的类没有这样的边（同一文件中的 `Context`）。
5. **作为入口注册的嵌套函数**没有符号节点：其 `exposes` 从声明它的函数出发（S89、S115；`agent/tools/case_server.py`，
   `build_server` 的包装函数）。
6. **保存在文件旁边的副本**（`<file>.prev`）：没有从文件到其副本的传递行走（S106）。
7. **共享的辅助函数**不知道调用点：每个调用方都使用的辅助函数上的边，从每个调用方经由 `calls` 到达，但不说明哪个调用方交出哪个
   制品（S107）。
8. **调用方传入的选项**不会传递到其被调用方所写的内容（S95）：`agent/tools/orchestrate.py:859` 处的 `review_says_full=True`
   改变了写出的内容，但没有从调用方出发的边。
9. **边的位置**（S97、S109）：装饰器行上的引文算作在符号之外；TypeScript 符号只有首行，因此其函数体中的引文显示在文件中的第一处
   命中。只有导出的 TypeScript 声明才有符号节点：调用行位于文件未导出的函数中、或不在任何函数中时，调用从文件节点出发（允许从
   文件出发的 `calls`），例如 `apps/web/src/main.tsx:13`（`<LocaleProvider>`）和 `apps/web/src/components/CountryPage.tsx` 的内部
   组件。这样的边说明哪个文件调用，而不说明哪个函数调用。
10. **用户指定位置的输出**或检出目录之外的输出不是制品（S119）；各块在其 `NOTES.md` 的 “Not modelled” 下列出它们。
11. **交出的对象**（S122）：对象的类随调用方而变时，边位于每个调用方，而不在接收该对象的函数上。
12. **候选清单是下界**：没有 `__main__` 守卫的脚本、手工解析 `sys.argv`、查询语句中的 SQL 表名、作为参数或在容器中交出的环境、
    `dict(os.environ, KEY=...)` 的键、测试修补的环境、`href` 和 `window.open` 地址都看不到。
13. **工具读取的内容**：抽取器读取宇宙中的每个文件；这不写成 `reads` 边（否则工具会进入每个文件的影响范围）。工具对其依赖其
    格式的文件持有 `reads` 边。
14. **出现在两三行上的引文**：构建按文本找引文，不按行号（行中不写行号）。引文出现在其文件的多行上时，改动所指的那一行后，
    引文仍会在另一行被找到：没有错误，边的位置移到那一行，可能落在源符号之外。出现在多于 `VAGUE` 行上的引文会被警告（§2.3）；
    两三行上的不会：请写只出现在一行上的引文。引文在源符号内没有命中时发出警告，也挑不出这种改动：许多从符号出发的边理应引用
    同一文件中符号之外的一行（在注册处引用的 `exposes`）。
15. **浏览器的存储**：仓库中的页面保存在浏览器 `localStorage` 中的内容与 S119 的输出一样位于检出目录之外，不建模（S129）。
    这样做的页面：`apps/web/src/locale.tsx`（键 `taxrora.language`）、`apps/web/src/components/RunPanel.tsx`（`run-view`）、
    `apps/web/src/auth.tsx`（`taxora.auth-change`），以及法律库浏览页 `database/viewer/index.html`，一个仅在本地的文件
    （`libmap-lang`）。每个键只在它自己的文件中读写。

## 7. 数字

图的每个计数都由构建打印：汇总行（§3.1）、`STATUS.md`（每张表说明它计什么、来自 `out/` 的哪张表）、`MAP.md` 和
`query.py stats`。本规范中的数字是工具的常量，各自注明所在文件：`MIN_COMMITS`、`MAX_FILES`（`sg_history.py`）、`QUOTE_MIN`、
`QUOTE_MAX`、`VAGUE`（`sg_curated.py`）、`REASON_MIN`（`sg_base.py`）、`CAP`（`query.py`）、`LIMIT`（`sg_map.py`）、`--max` 的默认值（`build.py`）、`sig` 和
哈希的长度（`sg_curated.py`、`sg_out.py`）、`impact` 的默认深度（`query.py`）。
