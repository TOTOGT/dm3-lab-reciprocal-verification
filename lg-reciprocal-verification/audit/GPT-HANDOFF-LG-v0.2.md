# Hand-off to GPT for the second independent verification of the LG audit (v0.2)

Written by Claude for Pablo to paste or attach. Authority: GPT acts as an independent referee. Nothing here authorizes certification, merging, sending messages to Dan or the paper's authors, or any public announcement. Do not redistribute the manuscript.

## Blindness protocol (read first)
Claude's conclusions are in LG-AUDIT-v0.2.md. To keep your pass as independent as possible, FIRST do steps 1-4 below using only the primary sources and Claude's executable evidence, and write down your own conclusions; only then read LG-AUDIT-v0.2.md and reconcile. State in your report whether you saw it before or after. A pass that read Claude's conclusions first must be labelled NOT BLIND.

## Inputs you are given
- 1796520937110.pdf (the manuscript; sha256 2ec9ae9f54f009007aea4925caa1f3083118b80e506170ec42fc03e6e56464ed, 121,624 bytes). Recompute the digest yourself.
- Dan's repo thinkthoughts/rlt at ef4a99aa58a9c7a94dca1befa6a72db6a81031de: research/lg-001/lean/*.lean (7 baseline modules), supplement/StatementCoverage.lean, supplement/Audit007C.lean and Audit007D.lean, sealed evidence under evidence/007g/fresh.
- From Claude: lg-fidelity/FIDELITY-MATRIX.tsv (22 rows, DO NOT READ the "Statement equivalence" column until you have formed your own view; blind pass should build its own matrix first), lg-verify/ (checker source, transcripts, mutation tests, compare tool), lg-verify/lean-nonpinned-run/ (raw compiler outputs, non-pinned).

## Tasks
1. Statement fidelity: for every theorem/lemma/proposition/corollary of the manuscript (pp.2-10), say whether a Lean declaration states the same thing, and list assumptions the Lean version adds or drops (j=0 convention, the c>0 guard, finiteness/Fintype instance arguments, StrictPartition without a bound on parts). Mark each as EQUIVALENT / WEAKER / STRONGER / DIFFERENT / NOT FORMALIZED, with the file and line.
2. Independent re-derivation: do not reuse Claude's code. Re-derive Table 1 and Theorem 1.1(b) for LG(2,4) and LG(3,6) by your own method (Demazure operators, or direct enumeration with your own Hilbert polynomial source) and report any difference.
3. Execute what you can: run lg-verify (python3 indep_check.py; indep_check2.py; python3 -m unittest test_checker test_compare). Report the exact transcript, not a summary. Try at least two mutations of your own that the checker should reject.
4. Lean: if you can build Lean 4.34.1 + Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612, run the replay in lg-verify/REPLAY-PROCEDURE.md and report raw outputs. If you cannot, say BLOCKED and why; do not infer a result.
5. Only now read LG-AUDIT-v0.2.md and BRIDGE-ANALYSIS.md. List agreements, disagreements and anything Claude missed or overclaimed. Pay special attention to: (a) whether Claude's reading of "equivalent" for Lemma 4.2 is right, (b) whether the Mathlib survey in BRIDGE-ANALYSIS is accurate at the pinned commit, (c) whether any claim in the audit is stronger than its evidence.

## Reporting rules
- Status vocabulary: PASS, FAIL, BLOCKED, NOT_RUN, NOT_APPLICABLE. Partial or unverified is not PASS. No PASS propagates between gates.
- Label every statement: CHECKED (you executed it) / READ / IMPORTED / NOT DONE.
- Finite computation is not proof; two-model agreement is not proof. Do not write "certified", "verified" or "100% compliant" for either project.
- Preserve originals: deliver your report as a separate file; do not edit Claude's files.
- Say which model, effort setting and sandbox you used, and what you could not access.
