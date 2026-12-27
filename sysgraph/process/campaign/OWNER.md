# Questions for the owner (campaign 2026-12-27)

Each entry: the question, the options, the evidence (file and line), who raised it. The supervisor collects them here;
nothing in this list is changed until the owner decides.

| # | Question | Options | Evidence | Raised by |
|---|---|---|---|---|
| 1 | `goals.en.md` / `目标.md` are out of date in three places (5 vs 11 jurisdictions, the polish agent, relocation "in progress"). May they be updated? (defect 14) | (a) update both: 11 jurisdictions, no polish agent, relocation as built; (b) keep as history with a dated note at the top; (c) leave | `goals.en.md:37` vs `:83`; `:58`; `:84` vs `optimization/tools/relocate.py`; `目标.md:56, 81, 82` | W |
| 2 | Upload the kit patches (items 4, 7, 37, 38, 46 `Owners.groups`, 57) to the collectors? | (1) apply them to the kit files and upload the kit (by the owner); (2) apply some; (3) leave the kit as it is | `kit-patches/L-*.patch` (each applies to the current kit files, checked on a copy) | L |
| 3 | Should the kit files `tools/xfa_text.py` and `viewer/` get tests? (defect 9) | (1) yes, as new kit files written as patches; (2) no: the viewer is a read-only browser and `xfa_text` runs inside every build | `database/tools/build.py:36`; no test imports them | L |
| 4 | `pull.py --update` executes the `owner.py` fetched from the bucket (writable with the publishable key); run from this repository it would rewrite tracked files. Keep it so? (defect 8) | (1) keep; (2) use the local `owner.py` and warn when the remote's differs; (3) also refuse `--update` inside a git work tree unless `--to` is given | `pull.py:194-201, 322, 247-286`; `database/.pulled/` exists in this checkout | L |
| 5 | Collectors upload without asking (kit `AGENTS.md:33-34`, task sheet `:39`); this repository's `AGENTS.md` forbids `upload.py` unless asked. Is the split by audience intended? (defect 39) | (1) yes: say so in both texts; (2) collectors also ask first | `database/kit_root/AGENTS.md:33-34`; `collection_task_sheet.en.md:39`; `AGENTS.md` Conventions | L |
| 6 | The interpreter path `C:/Coding/Anaconda/envs/tax/python.exe` is written into `.mcp.json`, `.claude/settings.json`, `.claude/mcp/*.json` and `front_agent_spec.md`; it works only on this machine. Change it? (defect 28) | (1) keep; (2) `python` on PATH; (3) `${VAR:-default}` expansion in `.mcp.json` (not verified for the hooks in `settings.json`) | `.mcp.json`; `.claude/settings.json`; `agent/front_agent_spec.md` | A |
| 7 | The UI has no test runner; its check is the strict TypeScript build, and the host-side routes and error codes are tested in `apps/api/test_server.py`. Add a UI test runner? (defect 15) | (1) add one (a new dev dependency, e.g. Vitest, and a few component tests); (2) keep the build as the UI check | `apps/web/package.json` scripts; `apps/api/test_server.py`; `sysgraph/process/campaign/round-2/W.md` | W |
| 8 | When a revised edition falls back to `REWRITE: full`, the blocks copied from the previous edition stay, and only the blocks the analysis writes again replace their copies. Should the fallback clear the copies first? (AU2 finding A-55) | (1) keep: unchanged blocks carry over; (2) clear the copies on the fallback, so a full rewrite starts empty (changes the flow; needs an end-to-end run to confirm) | `agent/tools/pack.py` `carries_baseline`; `agent/tools/orchestrate.py:859-862`; `agent/tools/panel.py:1215`; `round-2/A.md` | A |
| 9 | The memos `agent/备忘.md` and `ui/备忘.md` are partly out of date (`agent/备忘.md:78` still describes the polish agent; `:17` points to `archive/old-model-2026-10-31`, which is not in this repository). `AGENTS.md` says the memos "stay as they are, by the owner's decision". May they get a dated "historical in part" header (text proposed in `campaign/HISTORY.md` §3)? | (1) add the header, body unchanged; (2) leave them untouched | `agent/备忘.md:17, 78`; `AGENTS.md` (commit `47b7d29`); `agent/README.md`, `ui/README.md` already say the memos are not specifications | N3 |
| 10 | `临时方向.md`: its status table "现状（2026-11-26…）" lists items as not done that its own list of 2026-12-18 records as done on 2026-12-19 to 12-21. Mark the table as superseded? | (1) add a line above the table: superseded by the 2026-12-18 list; (2) leave | `临时方向.md` (both sections) | N3 |
| 11 | `goals.en.md` writes "optimisation" (`:21, 45, 52`) where the system's fixed name is "optimization", and "the database" (`:58`) where the system says "the library". Align with row 1? | (1) align when row 1 is done; (2) keep the owner's wording | `goals.en.md:21, 45, 52, 58`; `campaign/GLOSSARY.md` | N1 |

## Decisions (2026-12-27)

The owner delegated these decisions to the supervisor ("不是你代我决定嘛？我倾向就是高效、干净": decide for me; I lean
towards efficient and clean). Rule applied: keep what works and costs nothing, remove or correct what misleads, add no
new tooling without a need.

| # | Decision | Done by |
|---|---|---|
| 1 | (a) update `goals.en.md` and `目标.md` to the system as built (11 jurisdictions, no polish agent, relocation built); the English text is the master since 2026-11-20 (its own line 3) and `目标.md` follows in the same change | W |
| 2 | (1) apply the kit patches to the local kit files; the upload to the bucket is outward-facing and waits for the owner's yes; applied locally 2026-12-27: `L-04`, `L-07`, `L-37`, `L-38`, `L-46`, `L-57`, and `L-08` (row 4), `L-39` (row 5) | L (apply); upload: owner |
| 3 | (2) no new tests: the viewer is read-only and `xfa_text` runs inside every build | - |
| 4 | (2)+(3) `pull.py --update` uses the local `owner.py` and warns when the remote's differs, and refuses `--update` inside a git work tree unless `--to` is given (kit change, applied locally with 2) | L |
| 5 | (1) the split by audience is intended: collectors upload their own work, agents in this repository do not; say so in both texts | L (kit texts), W (`AGENTS.md`) |
| 6 | (1) keep the interpreter path: the scope is this machine plus Supabase (2026-12-25); one line in `README.md` says where to change it | W |
| 7 | (2) the strict TypeScript build stays the UI check; host routes are tested in `apps/api/test_server.py` | - |
| 8 | (2) a full-rewrite fallback clears the copied blocks first, so a full rewrite never mixes editions; checked with the orchestrator's fakes, no end-to-end run | A |
| 9 | (1) the two memos get a dated "historical in part" header; body unchanged | A (`agent/备忘.md`), W (`ui/备忘.md`) |
| 10 | (1) a line above the 2026-11-26 status table in `临时方向.md`: superseded by the 2026-12-18 list | W |
| 11 | (1) align `goals.en.md` wording with the system's terms ("optimization", "the library") together with row 1 | W |

Upload (2026-12-27): the owner approved the upload after the audits ("传吧，审计通过后上传工具包"). No kit-only path exists (every jurisdiction had changed since the 2026-11-20 snapshot), so the owner chose the full upload: `upload.py --all --partial` at 19:53Z replaced the remote tables doc, clause, param, treaty_list, decision, files (47042 rows), wrote 70 originals and 47 of 83 kit files; a dry run afterwards plans nothing to write.
