# Euler 1747 — Final certification report v2 (2026-12-07)
Supersedes nothing; v1 (run-page based) is preserved unchanged. Basis: downloaded artifacts re-hashed locally.

## Findings by layer
| Layer | Status | Evidence |
|---|---|---|
| Kernel acceptance in CI | CHECKED | Run 10 (id 47867017691, commit 46c6cae, 40m27s): F8Final.out, F8Verify.out, gate "F8VERIFY GATE PASS", classification chain_ok=true, rp_status=PASS |
| Receipt integrity | CHECKED | 4 archived zips: SHA-256 equals GitHub digest; zip test OK (EVIDENCE-MANIFEST.tsv) |
| Statement fidelity | READ + CHECKED | Theorem `F8Final.euler_1747_unconditional` read against HHKK Thm 1.1; kernel `statement_matches` / `eulerGood_is_A` assertions passed in CI. HHKK is an unrefereed, AI-assisted preprint |
| Controls A, B | CHECKED | Rejected by type mismatch (n%4=0; extra hypothesis 100<n) in R10 F8Verify output |
| Control C | CHECKED | Gate source read; run on genuine output (PASS) and six doctored copies (all FAIL with specific reasons) |
| Pins | CHECKED | PINS.txt: Lean v4.35.0, Mathlib 56a00585…, RamanujanPetersson dd91d581…, Stacks c496df0d… |
| Independent source-level replay | OUTSTANDING | Lean not re-executed outside CI |
| External dependency audit | OUTSTANDING | Ramanujan–Petersson development unaudited |
| External mathematical review | OUTSTANDING | None yet |

## R9 vs R8
R9 receipt (artifact 16070785910, sha256 703275142e…) is distinct from the run-8 receipt (ec25dd53…). R9 F8Final.lean/.olean/.out are byte-identical to R10's; R9 failed on the 4-process harness timeout (NegB empty), R10 used the single-process harness.

## Incident
Accidental overwrite of an existing `f8u-final-receipt.zip` recorded in AUDIT-HISTORY.md. Recovery: run-6 receipt re-downloaded; identity with the lost file INFERRED (size match), not proven.

## Run #11
PREFLIGHT_REJECTED on main: branch guard operated as designed; not a mathematical or certification event.

## Locations
`~/Desktop/geometry/f8-unconditional/r10-evidence-2026-12-07/` (zips, manifest, audit history, inspection/, extracted/, verify-package.sh, SHA256SUMS, README.md).

## Limits
Kernel acceptance in CI is not independent replay and not mathematical review. Claims here are scoped accordingly.
