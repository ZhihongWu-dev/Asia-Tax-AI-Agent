> **Historical record.** A report of round 1 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Campaign round 1: worker T". It describes the working tree of that day;
> phase 1 was audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix the open defects, enforce
> move preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1, round 1" to "round 4"). Line
> numbers are those of the tree at the time of writing. Current instead: the closing of each defect in
> `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and the contract
> `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Campaign round 1: worker T

Items (CAMPAIGN.md §5, row T): 40, 41 (the UI parts), 42, 65. Each defect row was re-checked against the code first.
Nothing was committed; DEFECTS.md and LEDGER.md were not touched.

## Item 40: `network` and `attachment_invalid` reach the banner untranslated; no Retry for `network`

**Verified now: yes.**
- Where `network` comes from:
  - `agent/tools/orchestrate.py:234-235` returns `"network"`;
  - both turn kinds of the host pass it on (`apps/api/server.py:236` and `:287`, `code or ...`);
  - `server.py:808-812` sends it as an SSE `error`;
  - `apps/web/src/api.ts` turns it into `ApiError(event.code)`;
  - `App.tsx:203-204` shows `t(`error:${error}`)` and offers Retry only when `isRetryable(error)`.
- Before the fix, `locales/errors.ts` had no `error:network` and no `error:attachment_invalid`, and `translate`
  (`locale.tsx:32-36`) falls back to the key itself.
- `attachment_invalid` is raised in `client_prompt` (`server.py:722, 731`), which the messages endpoint calls
  (`:778`), so it reaches the same banner.
- Retrying is safe:
  - on an error code the host calls `stopped_turn(case_id, put)` and stores no message (`server.py:809`; the
    messages are appended only after success, `:837-838`);
  - Retry re-runs the same send, exactly as for `network_error`, which is already retryable.
- Other banner codes checked: the turn codes are `classify`'s three (`agent_failed`, `rate_limited`, `network`). Every
  `raise failure(...)` code of `server.py` now has a text, except:
  - `panel_not_ready`, which `ReportPanel.tsx:228` handles itself;
  - the two upload codes, which `Composer.tsx:120` handles.

**Change.**
- `apps/web/src/locales/errors.ts:7-8`: `error:network` ("The model service could not be reached. Please retry.")
  and `error:attachment_invalid` (the existing English text, which already had a Chinese translation).
- `apps/web/src/api.ts:9`: `isRetryable` also accepts `network`.
- `apps/web/src/locales/zh.ts:389`: the Chinese text for the network message.

**Tests.** `cd apps/web && npm run build`: built, with no type errors (Vite's chunk-size notice only).

**Graph.** Block W's rows of apps/web: change note sent to W. Its `errors.ts` mirrors (`blocks/W/edges.jsonl:891`)
covers the codes that changed.

**Proposed marking: Fixed** (2026-12-27): both codes have a text in both languages, and `network` offers Retry.

## Item 41, the UI parts: unused upload codes, `case_limit`, Attachment id

**Verified now: yes.**
- The host's upload endpoint only stores the file. It returns `{"id", "name", "kind", "page_count": 1, "pages":
  [{"page": 1, "text": ""}], "empty_pages": []}` (`server.py:859-870`) and raises only `attachment_type` (`:863`) and
  `pdf_too_large` (`:866`).
- The UI adds `pdf_invalid` as its own fallback (`attachments.ts:30`).
- `git grep` over the repository finds none of the other 13 keys of `pdfErrors` (the six `pdf_*` and seven
  `attachment_*` codes), nor `case_limit`, nor the 3 warning keys, outside `apps/web/src`.
- Nothing reads `attachmentWarnings` or an attachment's `warnings` (`git grep` over `apps/web/src`).
- `attachment_invalid` is raised by the messages endpoint, so its text belongs to the banner (item 40), not to the
  upload line.
- The type `Attachment` (`attachments.ts:2`) had no `id`, although the host returns one (`server.py:870`) and reads it
  back (`:720`).

**Change.**
- `apps/web/src/attachments.ts`:
  - the type gains `id?: string`, with a comment on what it is, and loses the never-filled `warnings?`. `id` is
    optional because `splitAttachments` also parses stored messages;
  - `pdfErrors` keeps the three codes that can occur, with a comment naming their source;
  - removed: the 13 other codes, `attachmentWarnings`, and `attachmentText` (exported and used nowhere: `git grep`
    finds only its definition, noted in `round-3/fix/T.md`; a sibling unused part in the same file).
- `apps/web/src/locales/errors.ts`: `error:case_limit` removed.
- `apps/web/src/locales/zh.ts`: the 16 translations of the removed strings deleted. Before deleting, I checked that
  no other source file uses any of these strings (grep per string: 0 files).

**Kept, not verified.** `thumbnail` and `imageThumbnail` stay. The host no longer returns a thumbnail, but messages
stored earlier under `cases/` may carry one, and those files were not searched: a possible consumer outside the
code.

**Tests.** `npm run build` passes.

**Graph.** Change note to W. Two of its rows quote removed lines: `blocks/W/edges.jsonl:318` (the old type line) and
`:838` (the `attachment_invalid` line of `pdfErrors`; its note counts 16 keys).

**Proposed register rows** for the supervisor to enter in `process/cleanup/REGISTER.md`, Removed:

| Part | Where | Evidence |
|---|---|---|
| 13 upload error texts never produced (`pdf_too_many_pages`, `pdf_too_much_text`, `pdf_encrypted`, `pdf_no_text`, `pdf_timeout`, `pdf_busy`, `attachment_image_dimensions`, `attachment_no_text`, `attachment_expanded_limit`, `attachment_sheet_limit`, `attachment_cell_limit`, `attachment_doc_unavailable`; `attachment_invalid` moved to `errors.ts`) | `apps/web/src/attachments.ts`, `locales/zh.ts` | the upload endpoint raises only `attachment_type` and `pdf_too_large` (`server.py:863, 866`); `git grep` finds the keys nowhere else (defect 41) |
| `attachmentWarnings` and the `warnings` field | same files | nothing produces or reads them (`git grep` over `apps/web/src` and the Python code) |
| `error:case_limit` | `apps/web/src/locales/errors.ts`, `locales/zh.ts` | no code raises it (`git grep`; defect 41) |
| `attachmentText` | `apps/web/src/attachments.ts` | only its definition (`git grep attachmentText`) |

**Proposed marking: Fixed** (2026-12-27): the UI parts of the row.

## Item 42: belongs to W and A, not to T

**Verified now: yes, every point still holds**, but none lies in T's paths for this campaign.
- **Jargon filter.** `apps/api/server.py:48` `FRONT_JARGON` (15 terms) against `agent/front_agent_spec.md:21` and
  `:108` (9 terms; 7 shared).
- **"polished report".** `server.py:59` "Part 1 of the po[lished report]" and `:297` "This run's polished report".
- **Two word counters.** `server.py:69` `WORD` with `round`, against `agent/tools/report_form.py:69-71` with floor and
  the U+4E00 range.
- **README folders.** `README.md:5-14` lacks `export/` and `validation/`.
- **`TAXRORA_API_URL`.** It appears only in `apps/web/vite.config.ts:4, 6`. The fix is a sentence in `README.md:28`,
  next to `npm run dev`, which is W's file. `vite.config.ts` already explains it in its comment, so nothing in
  `apps/web` needs to change.

**Route:** W for `server.py` and `README.md`; A for `report_form.py` and the spec list, agreed with W. No change by T.

## Item 65: THIRD_PARTY_NOTICES omits five UI dependencies

**Verified now: yes.**
- The file named 4 packages: lucide-react, React, React DOM and scheduler. The five direct dependencies d3-geo,
  topojson-client, world-atlas, react-markdown and remark-gfm (`package.json:14-23`) were missing.
- Their own transitive packages were missing as well. `package-lock.json` lists 113 non-dev packages: 106 MIT, 7 ISC.

**Change.** `apps/web/public/THIRD_PARTY_NOTICES.txt`:
- lines 3-4, a scope line: the production dependency tree, without the type-only `@types` packages;
- 100 packages appended, each with name, version, licence type and its licence file verbatim from `node_modules`.
  Every package has one (checked by script: none missing);
- the existing text unchanged (git diff: 2,619 insertions, 0 deletions);
- the generator was a one-off script in my scratch folder (now deleted).

A package that a production build may not actually bundle (for example `debug`, `commander`) is listed anyway. Extra
notices do no harm, and which packages are bundled was not verified.

**Tests.** `npm run build` passes.

**Graph.** Change note to W. W's AC-R3-02 mirrors quotes the unchanged lines and still stands.

**Proposed marking: Fixed** (2026-12-27).

## Item 15, the logo part (routed by W): "logo-mark x2"

**Verified now: yes.**
- `apps/web/public/brand/` held four tracked files (`git ls-files`): `favicon.svg`, `apple-touch-icon.png`,
  `logo-mark.svg` and `logo-mark-light.svg`.
- `apps/web/index.html:7-8` links only the first two.
- `git grep "logo-mark"` and `git grep -i logo` over `apps`, `agent`, `ui`, `case_end2end`, `README.md` and
  `AGENTS.md` find no use of the two marks. The only hits are `logout`, `LogOut` and route names.
- The page draws the mark inline instead: `apps/web/src/components/Brand.tsx::BrandMark`, lines 2-11.
- The two SVGs are that same four-rectangle geometry in fixed colours: `#173F35` dark and `#F7F6F0` light.
  `favicon.svg` holds it too.
- No consumer outside the code was found. The files stay in git history (last commit touching them: `0c2be07`).

**Change.** Deleted `apps/web/public/brand/logo-mark.svg` and `logo-mark-light.svg` from the working tree. There was
no git write.

**Tests.** `npm run build` built. Afterwards `dist/brand/` holds only `apple-touch-icon.png` and `favicon.svg`.

**Graph.**
- `build.py --check --block W` shows no violation about the brand folder.
- The label and reason of W's `set:apps/web/public/brand/*` (`blocks/W/sets.jsonl:1`: "two logo marks",
  "4 static image files") are now out of date. Change note sent to W.
- `--check --block T`: 0 in every column.

**Proposed register row** (Removed): `logo-mark.svg`, `logo-mark-light.svg` | `apps/web/public/brand/` | no tracked
file names them (`git grep`); `index.html` links only the favicon and the touch icon; the page draws the mark inline
(`Brand.tsx::BrandMark`); recoverable from `0c2be07`.

**Proposed marking for row 15:** the "logo-mark x2" part is Fixed (2026-12-27). The rest of the row stays with W.

## Checks and graph

- `cd apps/web && npm run build`: built in 0.7 s, no errors.
- `python sysgraph/tools/build.py --check --block T`: 0 in every column.
- The full check shows errors in blocks L, A and W. Those from my changes are two W rows (318 and 838 above); the rest
  come from other workers' concurrent edits (AGENTS.md quotes, export tests, `test_case_server.py`), which I did not
  touch.
- Change note sent to W (agent `a49ce21c9f345d8e6`).

## For OWNER.md

None.

## Files read

- `CAMPAIGN.md` (in full).
- `DEFECTS.md` rows 1-19, 40-42 and 65; `V3-result.md` items 40-42; `LEDGER.md:437`;
  `maintenance/2026-12-26-defect-41.md`.
- `apps/web/src/api.ts`, `attachments.ts`, `locales/errors.ts`, `vite.config.ts`, `package.json` (in full).
- In part: `locale.tsx` 32-80; `locales/zh.ts` 376-420; `App.tsx` 198-208; `hooks/useWorkspace.ts` 60-140;
  `Composer.tsx` 120; `apps/api/server.py` 48-80, 108-114, 210-290, 700-740, 760-875 (line numbers as of the end of this round: W was editing the file at the same time);
  `agent/tools/orchestrate.py` 225-240; `agent/tools/report_form.py` 69-71; `agent/front_agent_spec.md` 21, 108;
  `README.md` 1-28; `cleanup/REGISTER.md`.

**Slip.** One `git grep` for `TAXRORA_API_URL` and `5173` ran without excluding `database/raw`. I read no file
contents from that folder; it only listed binary matches.
