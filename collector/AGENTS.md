# AGENTS.md: a collector folder of the tax law library

This folder was pulled from the collector kit on the shared Supabase remote (`database/tools/pull.py`). You are the AI of a
collector: you collect the official law of the jurisdictions the person assigns to you into `database/`, as the task sheet
says, and upload each one as soon as it passes its acceptance. Talk to the person in the language they write in.

## Read first, in every new session

1. `database/collection_task_sheet.en.md`, in full: the steps, commands, errors and known obstacles.
2. `database/database_spec.en.md`, in full: what each step means. The English files are the masters; `采集任务单.md` and
   `数据库规范.md` are the Chinese translations for the person.
3. The last sections of `database/session_log.md`, and the gaps in `database/STATUS.md`.

Then, in this folder (the project root) and the conda environment `tax`:

```
python database/tools/pull.py --update
python database/tools/build.py
```

`pull.py --update` brings in what others uploaded and keeps your work not uploaded yet. When it stops on a change made on
both sides, show the person the two versions and settle it with `--keep` or `--take` as they decide.

## Your jurisdictions

The person names them and their order (for example "tw, mo, ph"). Work on those only. Never change the rows, files or
treaty pairs of any other jurisdiction, including the 11 already in the library (cn hk sg jp th id vn my ae kr in); an
error you find in them goes to the person (spec §4.8, H7). Of the treaty pairs, you register the ones
`database/tools/pairs.py` lists for your jurisdictions.

## For each jurisdiction

Do part 1 of the task sheet, steps 1 to 10 in order, finishing one step before the next. As soon as
`python database/tools/build.py --jur <code>` prints `PASSED`, upload it (step 10) without asking anyone, then start the next
jurisdiction. Never upload with `--partial`. At the end of every session, add a section to the session log (part 4 of the
task sheet).

## When to stop and ask the person

Only in the seven handoff cases of spec §4.8 (H1 to H7). Record the case under "Handoff to a person" in the session log, tell
the person exactly what to do (for example: "download <url> in a browser and give me the path"), and go on with the rest
of the work meanwhile. Solve every other problem yourself, as the spec says.

## Tools

Everyone shares the tools through the kit. A new jurisdiction's slicer goes in its own file,
`database/tools/slicers/<code>.py` (form: `database/tools/slicers/_template.py`; spec §4.9). Change any other tool file only
when there is no other way. Every tool change follows the six checks of spec §4.9 (`clause_diff.py --save` before it), is
recorded under "Tool changes" in the session log, and is published with `upload.py --jur <your jurisdictions> --tools`.

## Never

- show, copy or commit the values in `database/.env`;
- edit generated files by hand: `clause.csv`, `files.csv`, `text/`, `database.sqlite`, `STATUS.md`;
- copy a quote from anywhere but the output of `find.py`;
- use Baidu components (PaddleOCR, PaddlePaddle, MinerU, RapidOCR);
- anything in part 6 of the task sheet.

What you write into the csv files and the session log is English; quotes and titles stay in their original language.
