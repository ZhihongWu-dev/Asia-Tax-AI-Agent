# optimization

The optimizer: from one dividend background it enumerates every candidate structure, evaluates each hop through the
rule layer (`rule/tools/eval.py`), and ranks the structures by tax per payment and payback in payments. It writes JSON
products to disk and states no conclusions; the agents read the products. With the MCP server `tax-opt`.

| Path | What it is |
|---|---|
| `move.csv` | The moves the search may make (path, fact and entity moves) with their domains and preconditions. Law content |
| `optimization_test.csv` | The golden tests: an example input and the expected result |
| `counterfactual_test.csv` | Counterfactual tests: a base input, one changed fact, the expected value with the law it is read from |
| `examples/` | Example inputs in the layout of `run --input` (`case001.json` is the end-to-end case `case_end2end/`), and `fx_case001.json`, an exchange-rate table |
| `optimization_layer_spec.md` | The spec of the layer (English master; `optimization_layer_spec.zh.md` is its Chinese translation) |
| `optimization_mcp_spec.md` | The spec of `tax-opt` (with `optimization_mcp_spec.zh.md`) |
| `tools/` | `optimize.py` (`run`, `evaluate`, `requirements`, `diff`, `version`), `relocate.py` (moving the paying company), `fx.py` (exchange rates as each jurisdiction's law prescribes), `check.py` (checks of a products folder and the golden tests), `lever_audit.py` and `savings_map.py` (aids for extending the moves and choosing cases), `mcp_server.py` (`tax-opt`), `test_check.py`, `test_mcp_server.py` |
| `products/` | Not in git: the products of the golden tests (`check.py --tests` writes `test-<test_id>/` here and removes it once its row is checked, unless `--keep`) and of command-line runs given an `--out` here |

A case run writes its products under `cases/<case_id>/intake/products/<run_id>/`, not here.

## Checks

```
python optimization/tools/test_mcp_server.py
python optimization/tools/check.py --products <products dir> --tests
python optimization/tools/test_check.py                         # tampered-copy tests of checks of check.py
```
