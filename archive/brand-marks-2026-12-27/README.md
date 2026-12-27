> **Historical record.** Two brand-mark SVG files that stopped being part of the UI on 2026-12-27 (moved here from
> `apps/web/public/brand/` in commit `fe4ac12`). Current instead: the mark the UI draws inline, `BrandMark` in
> `apps/web/src/components/Brand.tsx`. The SVG files are kept byte for byte, so this README carries their header.
> Historical record: do not cite as the current design.

# Archive: the two brand marks (removed from `apps/web/public/brand/` on 2026-12-27)

These are the Taxrora "T" mark as stand-alone SVG files, 48 × 48. The files are byte for byte as they stood in
`apps/web/public/brand/` at commit `0c2be07`:

| File | What it is |
|---|---|
| `logo-mark.svg` | the mark in dark green (`#173F35`), for light backgrounds |
| `logo-mark-light.svg` | the mark in off-white (`#F7F6F0`), for dark backgrounds |

They were taken out of `apps/web/public/` because nothing linked them:
- `git grep logo-mark` finds no tracked file that names them;
- `apps/web/index.html` links only `favicon.svg` and `apple-touch-icon.png`;
- the UI draws the same mark inline (`apps/web/src/components/Brand.tsx`, `BrandMark`, the same four rectangles).

They are kept here, not deleted, for uses outside the code, such as slides and the final presentation. Nothing in the
system reads this folder. If the mark changes, `BrandMark` is the source; these files do not follow it. See defect 15 in
`sysgraph/process/defects/DEFECTS.md` and `sysgraph/process/cleanup/REGISTER.md`.
