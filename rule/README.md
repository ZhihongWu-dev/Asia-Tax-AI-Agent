# rule

The rule layer: the law of the library (`database/`) written as structured rules that a program evaluates, with the
interpretive readings, the judgment points and the golden tests; read-only tools over them and the MCP server
`tax-rule`.

| Path | What it is |
|---|---|
| `rule.csv` | The rules: cell key, condition, effect, citations, readings |
| `variable.csv`, `predicate.csv` | The variables conditions read (client facts, structure variables, derived values) and the judgment points with their factor clauses |
| `decision.csv` | The interpretive readings, with the clause and a verbatim quote |
| `rule_test.csv` | The golden tests: one cell evaluation per row with the expected effect, value and status |
| `STATUS.md` | Written by `tools/build.py` at every build: counts, errors, the golden-test result, coverage gaps; never edited by hand |
| `library_gaps.md` | What the library still lacks or holds doubtfully, as seen from the rules, for the collectors of `database/` |
| `rule_layer_spec.md` | The spec of the layer (English master; `rule_layer_spec.zh.md` is its Chinese translation) |
| `rule_mcp_spec.md` | The spec of `tax-rule` (with `rule_mcp_spec.zh.md`) |
| `tools/` | `build.py` (checks the tables against each other and the library, runs the golden tests, writes `STATUS.md`), `eval.py` (the reference evaluator), `query.py` (judgment points, requirements, options, what-if, gaps), `rule_tool.py` (rule rows with their clauses and parameters), `trace.py` (the trace-back check of evaluation output), `common.py`, `mcp_server.py` (`tax-rule`), `test_mcp_server.py` |

The five tables are law content: a number, rate, condition or citation is never changed to make a test pass; a value
that looks wrong is reported with the evidence.

## Checks

```
python rule/tools/build.py --root rule --db database           # builds the rule layer and runs the golden tests
python rule/tools/test_mcp_server.py
```
