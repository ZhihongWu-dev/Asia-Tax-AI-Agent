> **Historical record.** The supervisor's brief to the auditors of phase 1 of the campaign of 2026-12-27, written
> against HEAD `5c94492`; phase 1 was audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix
> the open defects, enforce move preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1,
> round 1" to "round 4"). Current instead: the contract `sysgraph/process/campaign/CAMPAIGN.md` (§8, §9 for phase 2)
> and the closings in `sysgraph/process/defects/DEFECTS.md`. Historical record: do not cite as the current design.

# Audit brief, campaign phase 1 (auditors AU1, AU2, AU3)

Read `sysgraph/process/campaign/CAMPAIGN.md` to the end first: the supreme rules (§2) and hard limits (§3) bind you.
You are read-only: you write only your report `sysgraph/process/campaign/round-<n>/<your id>.md` and files in your
scratch folder (`.../scratchpad/campaign/<your id>/`, emptied at the end). You never edit the repository, never commit,
never open `.env`, `key.md`, `database/.env` or anything under `.codex/runtime/` or `.codex/claude-runtime/`.

## What you audit

| Auditor | Workers | Paths |
|---|---|---|
| AU1 | L, T | `database/` (tracked), `export/`, `sysgraph/process/campaign/kit-patches/`; `apps/web/` |
| AU2 | R, A | `rule/`, `optimization/`, `validation/`; `agent/`, `.claude/`, `.codex/README.md`, `.mcp.json` |
| AU3 | W, and the whole | `apps/api/`, `case_end2end*/`, `archive/`, root files; then cross-file consistency (spec vs code vs README vs AGENTS.md) across all changes, and the system graph |

The changes are uncommitted: `git diff` and `git status` against `HEAD` (`5c94492`). The defects are the rows of
`sysgraph/process/defects/DEFECTS.md` named in CAMPAIGN.md §5 for your workers (plus rows 68 and 69, found during the
round, for AU3), with their evidence in `sysgraph/process/defects/V*-result.md` and `sysgraph/process/LEDGER.md`.

## How

1. **First, on your own:** for each defect of your workers, open the row and its evidence, then the diff of the files
   involved, and decide from the code and text whether the defect is gone, whether the change is correct and complete,
   and whether it breaks anything else (callers, specs, the Chinese translation, tests). Look for regressions in the diff
   beyond the defects: a removed line something still uses, a changed behaviour without a test, a spec made to say what
   the code does when the spec was right.
2. **Then the workers' claims:** read `round-1/<worker>.md` and check every claim against the original (closing reasons
   "By design" or "Out of scope" included). A claim without evidence, or with evidence that does not hold, is a finding.
3. **Run checks** of your area (CAMPAIGN.md §6) to confirm them yourself; not `optimization/tools/check.py --tests` or
   `--counterfactual` (the supervisor runs those). Record each command and its last lines.
4. **Hard limits:** confirm no kit file under `database/tools/` that git ignores was edited (`git status --ignored` is
   not needed: compare with the kit-patch files instead), no law content (`rule/*.csv`, `database/*.csv`,
   `optimization/*.csv`, `export/mapping.csv`) was changed to fit a test, no secret was touched, the goals documents
   are unchanged.

## Report

Per defect: **PASS** or **FINDING** (what is wrong, file:line, the evidence, what would fix it). Then other findings
(regressions, hard-limit breaches). Then a verdict line: `VERDICT: PASS` only if there is no finding. Hand back a short
summary to the supervisor.
