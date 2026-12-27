> **Historical record.** A working paper of the system graph's construction, the fixes after the audit of round 3:
> "Round 3, after the audit: block T (first)". It records the state of the graph and the repository on 2026-12-25, the
> day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4
> | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current
> instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Round 3, after the audit: block T (first)

Brief: `round-3/fix/BRIEF-AUDIT-FIX-3.md` (the common part, S133–S136, and part T). Findings: `round-3/audit/AS.jsonl`
AS-R3-01 and `AF.jsonl` AF-R3-01. Log: `round-3/fix/T.jsonl` (2 lines).

## What changes for the others

The candidate list `nocaller` now covers TypeScript as well (S134). It lists an exported TypeScript function or class
when all of these hold:
- it is used by name: a call `name(`, a JSX element `<Name`, or the name handed over as a value;
- the use is in its own file, or in a file that imports it, under the name the import gives it;
- no `calls` edge enters it.

The candidate's hint begins `used at <file>:<line>`. W closes these candidates; T tells nobody to start.

## TypeScript `nocaller` candidates per block

Counted on this tree with `build.py --check`. Source: `g.candidates`, list `nocaller`, paths `*.ts` and `*.tsx`.

| block | open | accounted (by W's curated `calls`) | total |
|---|---|---|---|
| W | 41 | 16 | 57 |
| T, L, R, A | 0 | 0 | 0 |

The 41 open candidates are the 41 that AS counted with its own scan. Among them is
`apps/web/src/components/RunPanel.tsx::whoRuns`, first used at `RunPanel.tsx:148`.

Of the 58 exported functions and classes, only `attachments.ts::attachmentText` is not listed. `git grep` finds
nothing but its definition (`attachments.ts:44`), so it is used nowhere (see Seen in the system). The 23 exported
constants are data and are not listed.

## Each item

**AS-R3-01, T's part (S134).** The finding holds: `sg_cand.nocallers` tested for Python only.
- What I added in `sg_cand.py`:
  - `ts_nocallers` (line 634) finds the candidates;
  - `ts_local` (line 656) resolves renamed and default imports;
  - `ts_used` (line 673) finds the first use, after blanking comments, strings, import statements, export lists and
    the symbol's own declaration;
  - the patterns `TS_IMPORTED` and `TS_NOISE` (lines 48–49).
- Self-test, 7 new cases:
  - an open candidate for each of: a use in the symbol's own file; a renamed default export used as JSX; a renamed
    import handed over as a value;
  - a curated `calls` edge closes a candidate;
  - no candidate for each of: a name that appears only in a comment and a string; an unused function; a constant.
- Spec §5.5 (a paragraph under the table) and §6 item 1, in both languages.
- The description of the dead-code list in `sg_out.py` and the `nocallers` docstring now mention TypeScript.

**AF-R3-01 (S136).** The finding holds. The §5.4 messages are raised at these places:
- `sg_curated.py`: line 104 (`evidence.bad`), line 290 (`edge.dangling`), line 419 (`sign.stale`);
- `sg_universe.py`: line 166 (`attrs.missing`), line 184 (`attrs.nofile`);
- `sg_cand.py`: the candidates.

Three `specifies` edges now run from §5.4 onto those three modules, with the table rows as evidence. The NOTES line
now dismisses only §5.1–5.3. §6 and §7 stay dismissed: they cover limits and constants spread over many files.

## Checks

- `build.py --check --block T`: 0 in all six columns.
- Full check: `nodes=5529 edges=25336 errors=0 warnings=0 open_candidates=41 uncountersigned=0 unverified=0`. The 41
  open candidates are W's.
- `selftest.py`: 533 cases, 0 failed.

## Read

- In full: the brief, and the findings of AS and AF.
- In part:
  - `sg_cand.py` lines 25–50, 405–470 and 585–660;
  - `sg_text.py` lines 16–95;
  - `selftest.py` lines 460–466, 585–620, 722–745 and 900–925;
  - spec §5.4, §5.5 and §6;
  - the use sites `api.ts:30`, `RunPanel.tsx:121`, `atlasFormat.ts:11`, `atlasMap.ts:44` and `locale.tsx:68`;
  - `git grep attachmentText`.

## Seen in the system

`apps/web/src/attachments.ts::attachmentText` (line 44) is exported and used nowhere in the repository. That is dead
code, or something to be wired in later. It is for W's owner to decide; the graph changes nothing.

## Unverified

The candidates were checked one by one only at the five use sites listed under Read. For the rest, the regex
heuristic has not been checked line by line.

## After W's fix: spec §6 item 9

W says 20 of its new TypeScript calls start at a file node (`round-3/fix/W.md:15-18`). I checked that against W's rows
before changing the spec.

**W's rows.** `blocks/W/edges.jsonl` has 22 `calls` edges that start at a TypeScript file node: the 20 new ones and 2
older ones from `main.tsx` (rows 344–345). I checked these calling lines in the code:

| calling line | where it lies |
|---|---|
| `CountryPage.tsx:92` `<CiteChip>` | inside the non-exported `Stat` (line 84) |
| `TaxAtlas.tsx:135` and `:200` | inside the non-exported `WorldMap` (line 124) |
| `ReportPanel.tsx` 38, 91, 107, 143, 169 | inside the non-exported `Figures`, `Source`, `Steps`, `Card`, `BlockBody` |
| `main.tsx:13` `<LocaleProvider>` | outside any function |

The schema allows a `calls` edge from a file (`schema/edge_types.csv:4`, source kinds `sym file`).

**The spec.** §6 item 9 now says this in both languages:
- only exported TypeScript declarations have a symbol node;
- a call whose line lies in a non-exported function, or outside any function, starts at the file node;
- such an edge says which file calls, not which function.

**For W.** The `ReportPanel.tsx → useLocale` row quotes the import line as its evidence, so the edge is shown at that
line.

**Checks.**
- `build.py --check --block T`: 0 in all six columns.
- Full check: `nodes=5529 edges=25454 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0`.
- `selftest.py`: 533 cases, 0 failed.
