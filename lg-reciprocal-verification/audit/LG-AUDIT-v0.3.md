# LG-AUDIT-v0.3 — PROVISIONAL RESEARCH RECORD (not a certification)

Subject: formalization of "Strict reciprocity for Schubert varieties in the Lagrangian Grassmannian" (thinkthoughts/rlt ef4a99aa, research/lg-001). Date: 2026-12-08. Auditor: dm3-lab.

## Standing policies recorded
1. v0.1 and v0.2 are preserved unchanged; v0.2 is accepted as a provisional research record only.
2. Both commits are kept: 8be1a3d799b2 (historical baseline) and 176e91e6a9bd (repaired candidate). Provenance is never rewritten.
3. No certification, merge or announcement is authorized. Neither project is certified until both meet 100% of the jointly agreed mandatory requirements.
4. Principle: we do not lower the verification standard to accommodate the available infrastructure; we improve the infrastructure until it can satisfy the standard.

## Progress register
| Item | Status | Evidence |
|---|---|---|
| Independent Demazure verifier | DONE, CHECKED | 1,230 + 469 checks, 0 failures; 18 tests incl. 4 mutations |
| LG-1 manifest/provenance (both baselines) | PATCH PREPARED, tested on fresh clone | 21 tests (1 skips without history) |
| LG-2 preflight Mathlib root | PATCH PREPARED | 4 tests; sealed JSON NOT re-sealed |
| LG-3 documentation reconciliation | PROPOSAL (text only) | verification-system/STATUS-RECONCILIATION-PROPOSAL.md |
| Pinned-replay workflow | PROPOSED, NOT RUN | ci/lg-pinned-replay.yml.proposed |
| Non-pinned Lean compile | CHECKED, supporting evidence only | 149/149 public, 373/373 census; toolchain is not Dan's pin |
| Fidelity matrix | DONE | 22 rows; bridge analysis |
| Policies and Procedures Manual v0.2 | DRAFT | 40 chapters, 63 mandatory requirements, all PROPOSED |
| Researcher quick start | DRAFT, untested by Dan | 14 topics |
| Geometric bridge spec | DONE as a specification | no axioms introduced; bridge NOT formalized |
| GPT evidence package | DONE | evidence only; later review is not blind |

## Remaining (honest list)
- Pinned Lean v4.34.1 + Mathlib d13f23b replay: BLOCKED (needs a host with ~10 GB).
- Geometric bridge (Level III): OPEN.
- Referee pass on LG: NOT DONE; the referee has already seen summaries, so it is not blind.
- Dan's acceptance of the shared policies: PENDING. The roles of 8be1a3d/176e91e are Dan's call.
- Upstream PR: does NOT exist. The delivered series is a locally prepared patch series, not an opened GitHub PR.
- The user has not independently executed the latest series.
- LG-5 (single-host evidence), LG-6 (toolchain file says v4.34.0-rc2), LG-7: open.

No gate is PASS. CERT statuses for Schubert: 01 FAIL, 02 NOT_RUN, 03 NOT_RUN, 04 NOT_RUN, 05 FAIL, 06 BLOCKED, 07 NOT_RUN, 08 NOT_RUN. Euler and LG records stay separate.

## Update (same day, later)
- Added: manual DM3-RV-001 v0.3 (PROPOSED) answering GPT's 15 findings; Quick Start DM3-RV-002 v0.2 (PROPOSED, NOT VALIDATED) with starter template and training project; tools compliance_calc.py (13 tests), evidence_manifest.py (7), check_project.py and starter tests (24 total with the tool tests).
- Pre-submission checks on the patch series: no bare assert statements; tests pass with and without -O; README now states where the patches must be; proposed CI made fail-closed (skipped tests and missing evidence fail).
- Correction: an earlier note said the history test executed in the cloud copy; it SKIPPED there (no upstream history). Not evidenced until run on a full clone.
- Still open: pinned replay (BLOCKED); Dan's acceptance; remote PR does not exist; independent re-review of manual v0.3 and Quick Start v0.2; any run by a second researcher.
