# RECIPROCAL_VERIFICATION — reconciliation and sign-off procedure
## The arrangement
dm3-lab submits Euler 1747 (Layers A and B) for verification; Dan submits his Schubert-variety work for verification by dm3-lab's Claude and GPT. Dan's Claude and GPT verify Euler 1747; dm3-lab's Claude and GPT verify Dan's mathematics. Independent reports → reconciliation → researcher sign-off. Neither side's result depends on the other's. Reciprocity is an arrangement, not an achieved state: no claim of reciprocal verification is made until both sides' mandatory requirements are satisfied.

## Separation of two things
(1) Mathematical verification of Euler 1747 — what this package is for. (2) Certification of the verification infrastructure (DM3-RV v0.4.2) — NOT done; 13 findings are open. A PASS in (1) is not a certification of (2), and (2) being open does not by itself invalidate (1), because (1) is decided from raw evidence you produce, not from the infrastructure's gates.

## Reconciliation record
Fill `RECONCILIATION-TEMPLATE.tsv`: one row per requirement with Claude status, GPT status, agreement, evidence for any discrepancy, resolution, final status, who resolved. Each resolution cites a raw file. If the two verifiers differ on a mandatory requirement and you cannot settle it with evidence, the final status is UNRESOLVED and the layer cannot be PASS.

## Final verdict and sign-off
Per layer give: FINAL STATUS (PASS / FAIL / BLOCKED / NOT_RUN), the list of requirements that are not PASS, the hashes of the two frozen reports, the commit, protocol version and package digest, and your signature and date. Sign-off is yours alone; it states what you reviewed, not what you did not.

## What may be said publicly (only with Pablo's and Dan's explicit approval of the exact words)
Nothing is published by this package. The following are TEMPLATES, selected by the final status:
- **Layer A PASS (all mandatory requirements PASS after reconciliation, replay executed):** "The Lean theorem F8Final.euler_1747_unconditional (TOTOGT/DM3-lab, commit 46c6cae37e560ddeb5f666eb1a7a27baafd91767, Lean v4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679, RamanujanPetersson dd91d581966c5c49e9b1221afe2530e326718dba) was independently verified by Dan Hawkley using the dm3-lab Reciprocal Research Verification Protocol (Euler1747 operational edition 1), through separate AI-assisted audits, formal Lean reproduction and documented researcher sign-off. Scope: [state exactly the requirements covered]. Source commit, protocol version, reports' hashes and supporting evidence are published with this statement. This is not a certification of the verification infrastructure."
- **Any requirement BLOCKED/NOT_RUN/UNRESOLVED:** state the scope reached and name every item not completed ("independently audited; Lean replay BLOCKED" etc.). Do not use the word "verified" for the incomplete part.
- **Any FAIL:** publish the failure as found, with the raw evidence.
- **Layer B:** state separately; the manuscript is a candidate derivation; PASS there means the stated checks passed, not that it is peer reviewed.
The same process applies in the other direction to Dan's Schubert-variety paper, on dm3-lab's side, under its own scope and status.
