# Euler 1747 — compact evidence index for reciprocal audit (2026-12-07)
Purpose: let you inspect the development without downloading every artifact. Protocol v0.3 is unchanged; see the separate supplement.

| Item | Where | Status |
|---|---|---|
| Theorem statement | leanexplore-package-2026-12-07/sources/F8Final.lean (lines 17-19) | READ |
| Source | TOTOGT/DM3-lab, branch f8-unconditional-euler-ci, commit 46c6cae37e560ddeb5f666eb1a7a27baafd91767 | pinned |
| CI run | https://github.com/TOTOGT/DM3-lab/actions/runs/47867017691 (run 10, success) | CHECKED by Claude from artifacts |
| Axiom report | sources/F8Final.out: propext, Classical.choice, Quot.sound | CHECKED |
| Statement assertion + controls A, B, C | F8Verify.lean / F8Verify.out / F8Verify.gate.txt in the R10 receipt | CHECKED |
| Gate mutation tests | evidence/gate-tests.txt (genuine PASS; 6 doctored copies FAIL) | CHECKED |
| Archive hashes | evidence/EVIDENCE-MANIFEST.tsv | CHECKED vs GitHub digests |
| Pins | sources/PINS.txt | CHECKED |
| History incl. failed runs and overwrite incident | evidence/AUDIT-HISTORY.md, project report v2 | recorded |

Smallest useful inspection path: (1) read F8Final.lean lines 17-19 and the EulerGood definition against HHKK Thm 1.1; (2) read F8Verify.lean and f8u_verify_gate.py (sha256 1fd8b669aff9c294939e84c42b88de31053574fe7102b9aeb0ea1a4d96004869) for the controls; (3) compare F8Final.out to your own `#print axioms`; (4) rebuild at the pinned commit.

Not done by us: independent source-level replay; audit of the Ramanujan–Petersson dependency; external mathematical review. HHKK is an unrefereed, AI-assisted preprint. AI disclosure: Claude (Sonnet 5.5) produced the inspections above; GPT-6.2 assisted the protocol drafting; neither is an independent replay.
Offer: we would welcome your replay or audit and will reciprocate on yours. Nothing here has been sent; sending is Pablo's decision.
