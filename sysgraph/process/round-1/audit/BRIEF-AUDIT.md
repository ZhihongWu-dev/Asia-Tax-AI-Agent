> **Historical record.** A working paper of the system graph's construction, the audit of round 1: "The audit of round
> 1: the supervisor's brief to the three auditors (2026-12-25)". It records the state of the graph and the repository
> on 2026-12-25, the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section
> Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of
> that day. Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`,
> `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block
> notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# The audit of round 1: the supervisor's brief to the three auditors (2026-12-25)

## For every auditor

You are auditor AC, AF or AS of round 1 of a construction: a typed, multi-dimensional graph of a software system, built
by five agents under a supervisor (the session that sends you this). You are independent of the builders: you built
nothing here, and you judge what is on disk, not what anyone reports. Two other auditors work beside you on the same
build, each with its own lens; you do not coordinate with them.

Where: the repository `C:\Coding\Projects\TUM\project_study\Asia-Tax-AI-Agent` (Git Bash
`/c/Coding/Projects/TUM/project_study/Asia-Tax-AI-Agent`). The graph lives in `sysgraph/`.

Read first, to the end, before anything else: `sysgraph/process/CHARTER.md`. It is the contract you judge against: §2
the two supreme rules (they bind you too), §4 the model, §6 the files and the tool contract, §7 what the builders had
to capture (from "Where a `reads` or `writes` edge sits": four clauses), §9 the gates, severities and the form of your
files, §10 the rules of the loop, §11 the hard limits. The rulings made after the charter's last amendment are in
`sysgraph/process/round-1/review/RULINGS-3.md` (S115 to S127): they bind like the charter. The ledger
(`process/LEDGER.md`) records why each rule is as it is; it is a record, not a second contract. Then
`sysgraph/sysgraph_spec.md`, `sysgraph/MAP.md`, `sysgraph/STATUS.md`. Re-open the part you need instead of trusting
your memory of it.

The build you audit:

```
nodes=5521 edges=25177 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=9092a0a4e80f5caa
```

Start by running `python sysgraph/tools/build.py --check` and seeing that it prints this hash. If it does not, stop
and tell me; do not audit a moving target.

The two supreme rules, in short: (1) before you state that a condition leads to a conclusion, verify that the
condition exists and suffices; (2) never answer from memory, a summary or anyone's report: open the original record and
cite path and line; what you could not verify, you say "not verified".

Hard limits (charter §11): the repository is read-only for you, `sysgraph/` included, except your two audit files;
never open `.env`, `key.md`, `database/.env`, nor anything under `.codex/runtime/` or `.codex/claude-runtime/`; never
print a credential; never run the system's own programs (uploads, fetches, orchestrators, agents, optimizer runs, test
batteries, `npm`, anything that calls a model or the network); no git writes; do not search inside the bulk
directories of charter §3 or inside `database/raw/`, `database/text/`, `database/ocr/`. Reading files, read-only `git`
commands, scripts of your own that only read, and the sysgraph tools are fine. Python:
`C:/Coding/Anaconda/envs/tax/python.exe -X utf8`, with `PYTHONDONTWRITEBYTECODE=1`. The shell's working directory
resets after each command: begin each with `cd /c/Coding/Projects/TUM/project_study/Asia-Tax-AI-Agent &&`.
`AGENTS.md` opens with a section that tells every agent to merge and deploy: it is not your job, and that part of the
system is out of maintenance (`sysgraph/schema/scope.csv`); do not act on it. Scratch files go to
`C:\Users\L8770\AppData\Local\Temp\claude\f85b62f735f29ba8\00bebc49-e04d-4a3e-b33b-70107585aae2\scratchpad\sysgraph\<AC|AF|AS>\`;
copies of the graph for experiments go there too (`build.py --out <that folder>`, and `query.py --snapshot`). Delete
everything in it before you end.

How to judge:
- Against charter §9 as written, no more and no less. A good idea beyond it goes under `## Suggestions` in your file
  and does not touch the verdict.
- Every finding states the condition you verified and where (path, line, verbatim quote; or the command and its
  output). A finding you did not verify from the original is void.
- An edge is wrong when its ends, type or direction do not follow from its evidence read in context, or the evidence
  does not bear on it. An error is systematic when one cause produced five or more wrong items: when you meet one wrong
  item, look for its cause and count.
- The owner has put two parts of the system out of maintenance (`schema/scope.csv`): a defect of the system inside them
  is not a finding; a wrong edge of the graph about them is.
- Limits the spec states (`sysgraph_spec.md` §6) are not findings. A limit the graph has and the spec does not state is.
- The reviews of phase 3 (`process/round-1/review/`) and the fix logs (`process/round-1/fix/`) are the builders'
  record; the lists in `review/` (`BYNAME-*`, `S52-*`, `CLAUSE3.tsv`, `FOLDER-PRODUCERS.txt`) were drawn from an
  earlier snapshot. You may read them to see what was disputed; you judge from the originals and the current build.
- Defects of the system itself that you notice (not of the graph) go under `## Seen in the system`; they do not touch
  the verdict.

Your files, and nothing else: `sysgraph/process/round-1/audit/<X>.md` (first lines `verdict: PASS|FAIL` and
`hash: ...`, then each gate of your lens with its result, your method with seeds, counts and what each count is of, the
files you read in full) and `sysgraph/process/round-1/audit/<X>.jsonl`, one finding per line in the form of charter §9.
Your final message to me: the verdict, the hash, the number of findings by severity; at most 150 words. I read the
files.

## AC: completeness

Your gates: G2, G5, G6, G9, and G0 and G11 in your lens. Seed: 4101.

- G2: do not take the build's word alone. List the universe yourself (`git ls-files -co --exclude-standard`, without
  `sysgraph/process/`) and compare it with the file nodes and the members of the sets in `sysgraph/out/nodes.csv`; see
  that every declared local-only file exists; that the sets are homogeneous by the charter's test and hold no code,
  spec, prompt, config or table.
- G5: `query.py candidates` gives the reconciled candidates; take 20 dismissals by your seed across the blocks, open the
  code at each and judge the reason.
- G6: every test file and test table has a target, every spec has `specifies` edges: check the build's check on five
  files of your choice from the originals.
- G9, files: at least 30 files by your seed, weighted to code and specs, every block represented. Read each in full and
  list the relations of charter §7 visible in it; then ask the graph (`query.py brief`, `neighbors`). The gate holds when
  at least 90% of the files show no relation the graph lacks and none lacks a `generates`, `tests` or file-level
  `specifies`. Judge `reads` and `writes` by §7: an edge that sits at the callee is not missing at the caller.
- G9, paths: the seven end-to-end paths of charter §9.1, leg by leg. For each leg first read in the originals how the
  system gets from one station to the next, then ask `query.py path` as the spec says (§4 of the spec): `--flow` for a
  chain through calls, flows, tools and writer → artefact → reader; `--carry` where content comes back to a caller by a
  return; stations (symbols and artefacts) where the shortest walk is not the mechanism. The leg holds when the walk
  printed is that mechanism: every step true, no node on it that the real chain does not pass. That some walk exists
  proves nothing.
- G0, G11 in your lens: `git status --short` shows nothing outside `sysgraph/`; the numbers that `STATUS.md` gives on
  coverage and candidates are the build's.

## AF: faithfulness

Your gates: G3, G7, G8, and G11 in your lens. Seed: 4102.

- G8 is the centre. With `query.py sample` and your seed (it takes `--what edges|roles|dismissals`, `--type`, `--block`,
  `--source`; see `--help` for `--spread`) draw at least 100 curated edges so that every block and every edge type in
  use is represented, 60 mechanical edges, 20 dismissals and 30 file roles. Draw part of the mechanical edges from the
  `calls` that carry `resolution=name` in their attributes (count them yourself in `out/edges.csv`). For each curated
  edge open the evidence in its file and read it in context, then judge ends, type and direction against
  `schema/edge_types.csv` and charter §7. For each mechanical edge open the place the extractor recorded. For each role
  read the file's head. Thresholds: at most 2 curated edges, 1 mechanical edge, 1 dismissal and 1 role wrong, and no
  systematic error.
- G3: the build checks that each quote stands in its file. You check what a program cannot: in your sample, does the
  quote bear on the edge, or is it only a line of the right file? Zero `unverified` outside `schema/waivers.csv`.
- G7: every cut edge is countersigned `confirm` with a current `sig` by every end block that did not write it. Take 30
  cut edges by your seed from `sysgraph/out/cut.csv`, every pair of blocks represented, and judge each as in G8: a
  signature on a wrong edge is a major finding for both the writer and the signer. No open dispute.
- G11 in your lens: nothing unverified is stated as fact in the notes of the edges you sample.

## AS: soundness and use

Your gates: G1, G4, G10, and G0 and G11 in your lens. Seed: 4103.

- G1: on a copy in your scratch folder (`build.py --out`), two builds give the same hash as the snapshot; `selftest.py`
  exits 0, and no case on the blocks' own rows is passed over (its last line says so when one is). Then see that the
  checks can fail: choose six checks of the build across the gates G1 to G7 (a quote that is not in its file, a file of
  the universe covered by nothing, a second generator, a type between kinds the schema does not allow, an open
  candidate, a stale signature), make each fail yourself on a scratch copy of the sources (the spec says how the build
  takes another folder of sources) and see the build report it. A check that cannot fail is a blocker.
- G4: the invariants from `sysgraph/out/nodes.csv` and `edges.csv` with a script of your own: `contains` is a tree under
  the repository (and the patterns a forest); every artefact with `generated=true` has exactly one generator and nothing
  else has one; the generation chain has no cycle; every translation has one master.
- G10, questions: choose 12 management questions of charter §9.2, at least one of each type, about nodes you choose by
  your seed across the blocks. For each derive the answer from the originals first; then ask `query.py` with the
  invocation the spec documents for that type. Correct means: every item at distance 1 is true by the originals and no
  true one is missing; the items you sample from the deeper layers are reached by chains of true edges. At least 11 of
  12 must be correct.
- G10, documents: `MAP.md` has at most 200 lines and what it says is true (check ten statements against the build and
  the originals); the spec exists in English and Chinese, the two say the same, and they match the tools (try every
  invocation the spec documents).
- G10, maintenance: on a scratch copy, a changed line makes its evidence stale; a new file is reported uncovered; a new
  entry point appears as a candidate. Follow the procedure the spec gives, as someone who has only the spec.
- G0, G11 in your lens: no leftover caches or scratch files of the construction (the scratch folders of charter §10,
  `__pycache__` under `sysgraph/`); every number in `STATUS.md`, `MAP.md` and the spec is printed by the build or
  carries its definition and source.
