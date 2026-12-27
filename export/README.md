# Export

A copy of the law library and the rule layer in plain CSV and JSON, for readers who have no access to the project's Supabase
(the supervisor's request of 2026-11-19). It stands apart from the system: it reads only the local tables, never the remote
library, and no part of the system's run calls it.

```
python export/export.py [--out export/out] [--as-of YYYY-MM-DD]
```

| File | What it holds |
|---|---|
| `tables/<folder>.<table>.csv` / `.json` | the tables of `database/` (param, decision, doc, treaty, treaty_list, jurisdiction, superseded, scope) and `rule/` (rule, variable, predicate, decision) as they stand; the law texts (`clause.csv`, `text/`) are left out, every value keeps its citation and verbatim quote |
| `jurisdictions/<jur>.json` | each concept of `mapping.csv` for one jurisdiction on the as-of date: `value` (with its parameter, citation, quote, dates and variants), `none` (the law has no such rule: the absence record with its statement and citation) or `not_collected` |
| `summary.csv` | the same, one row per jurisdiction and concept |
| `treaties.csv` / `.json` | the dividend article of each treaty pair: reduced rate, holding thresholds, other rate, with citations |
| `mapping.csv` | the mapping used |
| `manifest.json` | when, for which date, from which commit of the tables (and whether they had uncommitted changes), row counts, sha256 of every file the run wrote |

`export/out/` is generated and not kept in git; run the command when a copy is needed. A rerun into the same folder deletes the
files the previous manifest listed and this run did not write (a jurisdiction or table no longer there), and only names that lie
inside the folder; other files in the folder are left alone and not listed. `python export/test_export.py` checks this on the local tables.

## The mapping

`mapping.csv` is the only place where the library meets an outside format. One row per concept:

- `concept`: our name for it; `target_field`: the field of the target format (TaxSailor), a **draft** until their format is fixed;
- `subject` (company, individual or all) and `slot` (outbound_wht, exit, cfc, penalty, ...): where the library keeps it;
- `names`: the parameter names that carry it, in order of preference, separated by `|` (the first one a jurisdiction has is
  taken; the same parameter with a qualifier, such as `.listed` or a year, comes as a variant); `@any` derives yes from any
  parameter of the slot;
- `meaning`: how to read the value, where jurisdictions record it differently.

When the target format arrives: rename `target_field`, add or drop rows, and where a field needs a conversion add it to
`export.py` next to `concept()`. The library itself is not changed for the export; a value it lacks shows as `not_collected`
and goes to the collectors.
