# Round 4: block W

## After the AGENTS.md change

The owner approved the change on 2026-12-26 (S137). I read it from the files: `git diff HEAD` and the new
`AGENTS.md`. Log: `round-4/fix/W.jsonl` (3 lines).

- **Deleted.**
  - 20 edges: the two `governs` of `conv:deploy-guide-first`; the "Read this first" section's `documents` onto the
    guide; the 17 edges from the guide's own sections.
  - The node `conv:deploy-guide-first`, and the guide's `file_attrs` row.
- **Evidence dropped.**
  - The guide's quote is gone from six `governs` of `conv:python-311-conda-env-tax`. These edges still stand on the
    AGENTS.md rule and on the configs, which name the interpreter of `tax`. Their sigs changed: A must countersign
    `A/countersign.jsonl:194-198` again (`sign.stale`).
  - The guide's quote is gone from five `conv` nodes.
- **Line citations.** Quotes carry no line, so no evidence broke. I moved 33 citations of root `AGENTS.md` lines in
  notes, reasons and dismissals. Each old line was matched by its text to the line that now holds it. I fixed two
  more by hand:
  - the layout mirrors: the README also lacks `sysgraph/`;
  - Conventions 47-54.
- **New lines** (in the style of the other layout and check rows):
  - `documents` from `#layout` onto `dir:sysgraph/` and onto `query.py brief`, `impact` and `path`;
  - `documents` from `#checks` onto `build.py` and `selftest.py`.
  All six are cut edges into T, which must countersign them. Line 42 also states a house rule (O11): "after a change,
  fix what it reports". It is now `conv:graph-checked-after-change`, with `governs repo:.`. T should add `mirrors`
  from its `conv:graph-rebuilt-after-change` (spec §5, line 329) to it (charter line 218).
- **Open, not W's:** `schema/scope.csv:3` still binds the deleted section.

`build.py --check --block W`: 0 in every column.
