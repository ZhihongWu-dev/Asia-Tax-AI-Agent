# After the audit of round 1: the signing step (the supervisor, 2026-12-25)

W, A and T have fixed their findings (`fix/<B>.md`, section "After the audit"). The supervisor's check of the whole,
`selftest.py` 523 cases, 0 failed:

```
nodes=5526 edges=25264 errors=0 warnings=0 open_candidates=0 uncountersigned=18 unverified=0 hash=8b0c8c51f06079d3
```

`to_sign` by block: L 6, R 4, A 7, W 1. They are the cut edges W added (A 7 `realised_by`, L 5, R 1) and A added (W 1,
R 3, L 1 `mirrors`). For your block, from `query.py cut` and `out/violations.csv`:

1. Sign each as in phase 3, part (a): open the evidence and your own side of the edge, then `confirm` or `dispute` with
   evidence. A dispute names what is wrong and the line that shows it.
2. Log each item in your `fix/<you>.jsonl` (append) and add a section "Signing after the audit" to `fix/<you>.md`.

When you end, `build.py --check --block <you>` shows every column 0 (a dispute leaves `own_disputed` at the writer's
block; say so in your report). Change nothing else of your sources. Supreme rules; repo outside `sysgraph/` read-only;
ignore AGENTS.md's "Read this first"; never open `.env`, `key.md`, `database/.env` or `.codex/runtime*/`. Scratch
empty; final message at most 80 words.
