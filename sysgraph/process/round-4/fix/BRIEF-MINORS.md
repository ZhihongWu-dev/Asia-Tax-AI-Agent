# After the pass: the minors (the supervisor, 2026-12-25)

Round 4: AC PASS (1 minor), AF PASS (1 minor), AS PASS (0), all on `hash=aebb9beff7d34962`. The audit has passed
(charter §9: no blocker, no major). Charter §9: "Minor findings are fixed after the pass and verified by the build."

- **T, AF-R4-01**: the edge `sec:sysgraph/sysgraph_spec.md#5.4 --specifies--> file:sysgraph/tools/sg_universe.py`
  (`out/edges.csv:16200`) cites spec line 362 (`edge.dangling`), which only `sg_curated.py:290` raises: move that
  quote to the `sg_curated` edge and reword the `sg_universe` note to what it raises.
- **A, AC-R4-01**: `agent/tools/report_words.json` copies the report part names (`analysis_agent_spec.md:52-60`) and
  the checklist fields (`review_agent_spec.md:29`): `mirrors` edges. Check the sibling AC names, `sections.py` TITLES,
  and any other copy of those names in block A.

Re-verify from the originals first; log in `process/round-4/fix/<you>.jsonl` and `<you>.md`; `build.py --check --block
<you>` at 0 except `to_sign`; supreme rules and the usual limits; scratch empty; final message at most 80 words.
