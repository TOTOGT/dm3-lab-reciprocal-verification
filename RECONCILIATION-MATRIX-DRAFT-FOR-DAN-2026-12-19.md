# Reconciliation matrix, DRAFT for Dan Hawkley (private; not published; no referee findings included)

Source of every "RLT status" cell: the text of https://rlt-fro.now/RV/ as read on 2026-12-19. "dm3-lab status" cells come from the frozen compliance registers in this private repo (lg-reciprocal-verification/compliance/EULER-COMPLIANCE.tsv, LG-COMPLIANCE.tsv). Every Euler gate there (CERT-01..08) is UNVERIFIED with no reviewer or evidence link filled in; the README states no LG gate is PASS. Where the register has no entry, the cell says PENDING (no frozen evidence).

| # | Requirement | Source | RLT status (per page) | dm3-lab status | Evidence needed to close | Owner |
|---|---|---|---|---|---|---|
| 1 | Euler Layer A: statement fidelity of F8Final.euler_1747_unconditional | frozen package d9f068da..., subject 46c6cae3... | listed as an examination to perform | CERT-04 statement-fidelity: UNVERIFIED (register) | statement vs informal theorem; reviewer sign-off | both |
| 2 | Layer A: dependency closure and axioms | same | pending | CERT-03 axiom-dependencies: UNVERIFIED (register); author CI run #10 exists per RLT page, not an independent result | independent declaration audit | RLT |
| 3 | Layer A: pinned-source replay, Lean 4.35.0 | same | pending (page separates author CI from independent replay) | CERT-06 environment-provenance, CERT-07 replay: UNVERIFIED (register) | replay logs with hashes | RLT |
| 4 | Layer A: external Ramanujan-Petersson development, finite controls | same | pending | PENDING (no frozen evidence) | scope statement and review | both |
| 5 | Layer B: classical manuscript v13 (Codogni-Lido route), derivation, theorem applicability, citations | frozen v13 | pending | CERT-05 mathematical-completeness: UNVERIFIED (register) | independent referee decision, recorded separately from Layer A | both |
| 6 | PR #42 parser correction | commits 17badcd6..., eb1c27b9... | 21/21 corrected parser; PR open | PENDING; local patch series exists, no GitHub PR from dm3-lab other than #42 (see README) | merge decision by upstream owner | Dan |
| 7 | Schubert: Hilbert function vs parity-constrained weak maps; order-polytope lattice count; Ehrhart-Macdonald reciprocity | Draft PDF sha256 2ec9ae9f... (identity unconfirmed) | external review invited | PENDING; no review delivered | dm3-lab review report | dm3-lab |
| 8 | Schubert: RLT-LG replay (8/8 modules, 373 declarations audited, 755 finite instances) | RLT-LG-007G | operator-reported; acceptance pending | Pinned Lean 4.34.1 replay BLOCKED (README); unpinned compile reproduced 149/149 and 373/373 axiom records, supporting only | independent replay | dm3-lab |
| 9 | dm3-lab weighted-character formalization vs RLT-LG at a pinned revision | Pablo's 8 Dec article | outstanding | PENDING (no frozen evidence) | agreed pin and comparison | both |
| 10 | Consolidated report release | both researchers | awaits mutual approval | awaits | signed assessment at fixed revision | both |

Rules for this matrix: disagreement and incomplete evidence stay visible; no row is closed without evidence; unapproved referee findings are not copied here.
