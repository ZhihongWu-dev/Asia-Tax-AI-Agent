# Block A after the pass: the minor AC-R4-01 (builder A)

Brief: `process/round-4/fix/BRIEF-MINORS.md`, section A. Log: `round-4/fix/A.jsonl`.
Edges: rows 1964 to 1969 of `blocks/A/edges.jsonl`.

## AC-R4-01 (fixed, 6 `mirrors`)

I re-read the copies and the spec lines they copy. Each `mirrors` is written from the copy:

| Copy | Onto | What |
|---|---|---|
| `report_words.json:8-16` | analysis §3 (parts table, lines 53-59) | the seven part names; `words.py:25` PARTS, used at `case_server.py:336, 1533` |
| `report_words.json:17-18` | review §3 (line 29) | the five checklist fields; `words.py:20-21`, used at `case_server.py:43`, `orchestrate.py:80` |
| `sections.py:18-20` (TITLES) | analysis §3 | the part headings; checked at `case_server.py:884-886`, taken over by `panel.py:31-32` |
| `panel.py:31` | analysis §3 (lines 51-52) | "Summary", "Basis of this opinion" |
| review §3, line 49 | analysis §3 | the seven names in the readability check |
| review §7, line 165 (the prompt) | analysis §3 | the same, in the prompt handed over |

A grep of `agent/` for the names found no other copy. The test inputs (`test_case_server.py:306-307`) are not hand-kept
copies.

Seen in the system: `sections.py:18` names Part 4 "4. Optimal Plan". The spec (line 56) and `review_agent_spec.md:49`
name it "4. Optimal". The panel shows the program's title.

NOTES: the edge count is now 1,969, and `mirrors` now numbers 116.
