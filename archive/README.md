> **Historical record.** Every file under this folder is a removed part of the system, kept for reading the history.
> Historical record: do not cite as the current design.

# archive

Removed parts kept for history. There is one folder per part, named `<part>-<date it left the system>`, and each folder
has a README saying what the part was and what replaced it. Nothing in the system reads this folder. It has no spec and
no check.

| Folder | Stopped being current | Current instead |
|---|---|---|
| `polish-stage-2026-11-06/` | 2026-11-06: the polish stage left the agent flow (`agent/orchestration_cli_spec.md` §13; commit `6b07c54`, 2026-11-07); its spec moved here on 2026-12-27 (`9b33b6e`) | `agent/analysis_agent_spec.md`, `agent/review_agent_spec.md`, `agent/orchestration_cli_spec.md` §13 (the render step) |
| `brand-marks-2026-12-27/` | 2026-12-27: the two SVG marks left `apps/web/public/brand/` (`fe4ac12`) | `BrandMark` in `apps/web/src/components/Brand.tsx` |

Some texts name other archives (`old-model-2026-10-31`, `before-cloud-merge-2026-11-07`). They are not in this repository:
this folder holds only the two parts listed above. The labels of the history across the
repository are listed in `sysgraph/process/campaign/HISTORY.md`.
