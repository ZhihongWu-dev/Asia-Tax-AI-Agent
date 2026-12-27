> **Historical record.** A report of round 3 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Campaign round 3: worker A". It describes the working tree of that day;
> phase 1 was audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix the open defects, enforce
> move preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1, round 1" to "round 4"). Line
> numbers are those of the tree at the time of writing. Current instead: the closing of each defect in
> `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and the contract
> `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Campaign round 3: worker A

Worker A, 2026-12-27. This round changes a label only.

## Defect 33, the part "18 code files without a test"

- **Closing restated:** not confirmed (not checkable). This replaces "Out of scope" in round-2/A.md, because that label is
  reserved for the owner's cloud and sign-in rule (CAMPAIGN §1.1; AU2, round-2/AU2.md, A-33b).
- **Evidence:** `sysgraph/process/defects/V2-result.md:65`. `agent/tools/` has 33 `.py` files, 3 of them tests
  (`test_case_server.py`, `test_codex.py`, `test_orchestrate.py`). The claim does not define "block" or "own test", so the
  figure 18 cannot be checked.
- **Proposed marking:** for this part, not confirmed (not checkable). A concrete request (a named file and the test it
  lacks) would be a new item.
- **Repository:** no file outside this report changed; the graph is untouched.
