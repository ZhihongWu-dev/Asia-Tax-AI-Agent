> **Historical record.** A working paper of the system graph's construction, the fixes after the audit of round 3:
> "Round 3, after the audit: block W". It records the state of the graph and the repository on 2026-12-25, the day it
> was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 |
> MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current
> instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Round 3, after the audit: block W

Brief: `round-3/fix/BRIEF-AUDIT-FIX-3.md` (common part, S133–S136, part W). Findings: `round-3/audit/AS.jsonl`
AS-R3-01, `AC.jsonl` AC-R3-01 and AC-R3-02. Log: `round-3/fix/W.jsonl` (3 lines).

## AS-R3-01: TypeScript `nocaller` (S134)

`build.py --check --block W --candidates` listed 41 candidates on W's symbols. The build shows each candidate's first
use only, so I listed every use of the 41 names in `apps/web/src` with a scratch scan: the own file, and the files that
import the name, under the name the import gives. Then I read each line.

- 113 curated `calls`, one for each pair of calling symbol and callee. Every edge has `dynamic=yes`: the validator
  requires it on every curated `calls` (`sg_curated.py:296`). `how` says what the call is: direct call 73, JSX
  render 37, constructor call (`new ApiError`) 3.
- Source: 93 edges start at the exported symbol that holds the calling line. 20 start at the file node: the line lies
  in a non-exported function, which has no node (CountryPage.tsx `Stat`, `Dividend`, `RateCell`, `TreatyChart`,
  `Provisions`; TaxAtlas.tsx `MapHome`, `WorldMap`; ReportPanel.tsx `Figures`, `Source`, `Steps`, `Card`,
  `BlockBody`), or outside any function (`main.tsx:13` `<LocaleProvider>`).
- Not edges: `instanceof ApiError` (type tests in 8 symbols), closing tags, and the names inside strings (`request`
  in AuthPage.tsx texts, `rate` in labels).
- Quotes. Four first picks stood on more than 3 lines (`evidence.vague`):
  - `api.ts` now quotes the argument on line 31;
  - CountryPage and ReportPanel (two edges) quote the import of `useLocale`, since their call line stands on 4 and 6
    lines;
  - `Sidebar.tsx:66` `<Brand />` has 9 characters, so its import (line 14) is the quote.
  The notes say so.
- No dismissal. Open candidates on W: 0.

## AC-R3-01 and AC-R3-02: two `mirrors`

- `sec:README.md#how-a-case-runs --mirrors--> sec:agent/orchestration_cli_spec.md#8`. The README's lines 32 and 36
  restate the spec's lines 185 and 187:
  - one client message is one front-agent turn;
  - a run is its own process, which a reload or a restart does not stop.
  This is a cut edge into A (sig `c198e371ea7b`), and A must countersign it.
- `file:apps/web/public/THIRD_PARTY_NOTICES.txt --mirrors--> file:apps/web/package.json`. The notices' lines 3, 49
  and 73 copy the versions pinned at package.json:16-18. The note also records the following; this is not a graph
  matter:
  - the notices name `scheduler`, which is not in package.json;
  - five dependencies have no notice.

## End state

`build.py --check --block W`: W 0 in every column. The one open item is A's `to_sign` for the README mirrors edge.
NOTES.md, lines 20-21, now describe the TypeScript `calls` (60 lines).

## Correction after A's signature

The README quote on runs as separate processes stands on line 37, not 36. Corrected in the edge's note; the
section above should read "lines 32 and 37". A check of the line numbers in all 115 new notes found one more stale
sentence (ReportPanel → `useLocale`, from before its quote became the import), now removed. Evidence and sigs unchanged.
