> **Historical record.** Part of the verification of the defects seen while building the graph (2026-12-26, commit
> `84a726f`, "System graph: verification record of the 66 defects seen in the system"): "V1-items.md". It describes
> HEAD `6231c76` and the working tree of that day. The verdicts were carried into
> `sysgraph/process/defects/DEFECTS.md`, where every row has since been closed (Fixed, By design, Out of scope or
> Owner decision; `sysgraph/process/LEDGER.md`, row "CAMPAIGN phase 1, round 4": "Every DEFECTS row carries its
> closing", commit `fe4ac12`, 2026-12-27). Current instead: `sysgraph/process/defects/DEFECTS.md` and the code.
> Historical record: do not cite as the current design.

## Item 5 (reported by L, round 1 phase 1)

`database/database_mcp_spec.en.md` contradicts itself on logging (line 19 against line 40); `database/tools/mcp_server.py:8` says "Nothing is written." while `Library.log_find` appends to the find log

State in the ledger: not yet

## Item 6 (reported by L, round 1 phase 1)

`database/database_mcp_spec.en.md:36` names FastMCP, the code imports `MCPServer` (`mcp_server.py:234`)

State in the ledger: not yet

## Item 7 (reported by L, round 1 phase 1)

The English-master switch is not carried through in `database/`: the spec's lines 480, 607, 608 and the docstrings of nine tools still name the Chinese files

State in the ledger: not yet

## Item 8 (reported by L, round 1 phase 1)

`database/tools/pull.py` `load_owner` executes code fetched from the bucket; `pull.py --update` can rewrite 23 tracked files without a commit (by design, spec section 4.5)

State in the ledger: not yet

## Item 9 (reported by L, round 1 phase 1)

Constants kept equal by hand across `dbsource.py`, `upload.py`, `fetch.py`, `build.py`, `pull.py`; `test_mcp_server.py:16` imports `read_csv` unused; `tools/xfa_text.py`, `export/` and the viewer have no spec and no test

State in the ledger: not yet

## Item 10 (reported by L, round 1 phase 1)

Stale bytecode folders under `database/tools/` (git-ignored, newest file 2026-11-26): for the cleaning at the boundary

State in the ledger: not yet

## Item 17 (reported by R, round 1 phase 1)

`optimization/tools/check.py:110-116`: the comparison of the penalty files with a fresh evaluation ends in `pass`; line 257 holds a placeholder (`and False`); the spec's §7 items 1, 8, 9 name things the file never mentions

State in the ledger: the two code places yes, 2026-12-25 (lines read, no `def exposure` in the file); the spec items not yet

## Item 19 (reported by R, round 1 phase 1)

`optimization/tools/test_mcp_server.py:24`: the default work folder is an absolute path in the temporary folder of one past session

State in the ledger: not yet

## Item 20 (reported by R, round 1 phase 1)

The optimizer spec and the code disagree: §8 line 404 against `optimize.py:2796-2797` (switches of `run`), §6 line 373 (`version` writes nothing), §7 item 10 (columns of the test table), the MCP spec lines 19 and 80 (run id, "only adds"); both MCP specs name FastMCP while the code imports `MCPServer`; `.mcp.json:151` configures a third process `tax-opt-calc` that no optimization spec mentions

State in the ledger: not yet

## Item 21 (reported by R, round 1 phase 1)

`requirements/<cand_id>.json` has two writers with two shapes (`optimize.py:2485` and `:2821`); `input.json` is written into every products directory and named by no spec; `agent/orchestration_cli_spec.md:234` names an optimizer subcommand `card` that does not exist

State in the ledger: not yet

## Item 22 (reported by R, round 1 phase 1)

`validation/program_results.json` has no generator in the repository (the supervisor's own earlier work: the assembling script lies in the session scratch); `optimization/examples/fx_case001.json` has no record of its run

State in the ledger: the first yes: the supervisor knows its own scripts are outside the repository

## Item 35 (reported by R, round 1 phase 2)

Two specs say the case service's `intake_check` calls the tool `validate_input` of `tax-opt` (`optimization/optimization_mcp_spec.md:35`, `agent/case_mcp_spec.md:122`); the code constructs the optimizer itself (`agent/tools/case_server.py:1364-1367`). The MCP spec gives the input of `run` as `facts.json` (line 19); the orchestrated run hands over `intake/run_input.json` (`agent/tools/orchestrate.py:573-577`). `optimization/optimization_layer_spec.md:411` lists three constraint keys, the constructor accepts ten (`optimization/tools/optimize.py:257-259`)

State in the ledger: not yet

## Item 36 (reported by R, round 1 phase 2)

`optimization/tools/optimize.py:1086` falls back to the number 12 without a message when a parameter is missing; a fact whose name is no variable is accepted without a message on a command-line run (`rule/tools/eval.py:101-102`); `rule/tools/common.py:33` `NUMBER_UNITS` is used nowhere; four code files of the block are reached by no test or check; `validation/build_hand_calculation.py:297` calls D-cn-11 "the library's decision" though it is a row of `rule/decision.csv` (the supervisor's own earlier work)

State in the ledger: not yet

## Item 37 (reported by L, round 1 phase 2)

An interrupted first pull cannot be resumed once `database/doc.csv` is written (`database/tools/pull.py:16, 187, 211-214, 328, 334-337`); the two copies of `parse_csv` differ (`pull.py:110-114`, `upload.py:98-103`); `coverage.py:111` writes 18 as a number; `owner.py::Owners.groups` has no caller

State in the ledger: not yet

## Item 38 (reported by L, round 1 phase 2)

Documents out of step: the task sheet's example rows have 12 fields under a 14-column header (`database/collection_task_sheet.en.md:93-99`) and line 121 says `treaty_list.csv` has no real row (731 rows); the viewer labels nine categories, the spec has eleven (`database/viewer/index.html:75-77, 85-86, 177`); the MCP spec names three specs by their old names (lines 5, 40)

State in the ledger: not yet

## Item 39 (reported by L, round 1 phase 2)

Opposite upload instructions for two audiences: the collectors' `database/kit_root/AGENTS.md:33-35` and the task sheet (line 39) say upload after `PASSED` "without asking anyone"; the repository's `AGENTS.md:63` says never to run `upload.py` unless asked

State in the ledger: not yet. The owner's standing rule for this session: upload only on explicit approval

## Item 46 (reported by L, round 1 step 2b)

`database/tools/owner.py:62-63`: `Owners.groups` is dead code, nothing in the repository calls it. `database/tools/upload.py` repeats the line that reads `database_url` in three functions (429, 552, 718) and opens the connection three times: not wrong, three places to change

State in the ledger: not yet

## Item 48 (reported by R, round 1 step 2b)

`Checker.baseline` (`optimization/tools/check.py:139`) and `savings_map.py::one` (lines 54, 55) fill entries of `Optimizer.hops_store` that nothing writes: memory only

State in the ledger: not yet

## Item 53 (reported by L, round 1 step 2b)

`database/tools/pull.py:255`: a kit file under `database/coverage/` takes the remote's copy without the three-way comparison (by design, comment at line 244): after `coverage.py` or `watch.py` ran locally, the next `pull.py --update` puts the remote's copies back

State in the ledger: lines 204-205, 255, 280 read by the supervisor for S78; whether the owner wants it so: not asked

