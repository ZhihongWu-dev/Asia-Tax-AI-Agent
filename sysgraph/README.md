# sysgraph

The system graph: every file, symbol, spec section, artefact, service and rule of this repository and how they relate
(who generates, specifies, tests, reads, calls, governs). Ask it before changing something: what a file is, who writes
and reads it, which spec and house rules govern it, what to run after the change. Start at `MAP.md`.

| Path | What it is |
|---|---|
| `MAP.md`, `STATUS.md` | The one-page map and the build's report (gates, coverage, the defects the graph shows); written by the full build, never edited by hand |
| `sysgraph_spec.md` | The spec: the model, who writes what, the tools, how to ask, maintenance, limits (English master; `sysgraph_spec.zh.md` is its Chinese translation) |
| `schema/` | The schema tables: dimensions, node kinds, edge types, file roles, blocks, scope rules, waivers (the supervisor's) |
| `blocks/<block>/` | The curated sources of each block (T, L, R, A, W): file roles, sets, nodes, edges with verbatim evidence, dismissals, countersignatures, `NOTES.md`; each written only by its block's owner |
| `tools/` | `build.py` (extract, merge, validate, write), `query.py` (`brief`, `impact`, `path`, `neighbors`, ...), `selftest.py`, and the `sg_*.py` modules they share; standard library only |
| `out/` | The node, edge, candidate, cut and violation tables of the last full build |
| `process/` | The records of the graph's construction and of the campaigns (charters, ledgers, rounds, audits, defects, registers); records about the graph, outside it, not current design |

## Use and checks

```
python sysgraph/tools/query.py brief <path|id>                  # what it is, its generator, specs, readers, writers, tests
python sysgraph/tools/query.py impact <id>                      # what a change of it reaches, by distance
python sysgraph/tools/build.py --check                          # the graph against the working tree; writes nothing
python sysgraph/tools/selftest.py
```

After a change, run `build.py --check` and fix what it reports (`sysgraph_spec.md` §5); the plain build, which rewrites
`out/`, `MAP.md` and `STATUS.md`, is the supervisor's.
