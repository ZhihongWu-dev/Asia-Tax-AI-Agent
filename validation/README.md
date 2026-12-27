# validation

The Excel hand calculation: four cases recomputed from the law with formulas and set against the program's figures
(the owner's item 7 of `临时方向.md`). Every client fact and legal value is an input cell with its source, and for the
law its verbatim text; every step is a formula, so changing a fact or a rate recomputes the sheet.

| File | What it is |
|---|---|
| `build_hand_calculation.py` | Builds `hand_calculation.xlsx` from the law values it holds and the program's figures in `program_results.json`; the hand calculation never reads those figures |
| `hand_calculation.xlsx` | The workbook it writes; needs a recalculation after it is written (Excel does it on opening, LibreOffice headless for checks) |
| `program_results.py` | Writes `program_results.json`: cases 2 to 4 by a fresh optimizer run of `optimization/examples/case_relocate_cn.json`, `case_exit_jp_ae.json` and `case_exit_kr_sg.json` in a temporary folder; case 1 from the figures table of a delivered report (`--figures`) or kept from the present file |
| `program_results.json` | The program's figures, with a note saying where and at which commit they came from |

```
python validation/program_results.py --commit <hash>            # the program's figures (a few minutes)
python validation/build_hand_calculation.py                     # the workbook
```

No spec governs the folder and AGENTS.md lists no check of it: the comparison is read in the recalculated workbook.
