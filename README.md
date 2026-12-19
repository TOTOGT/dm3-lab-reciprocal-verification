# dm3-lab-reciprocal-verification (PUBLIC repository; see PROVENANCE-NOTE-2026-12-19.md)
dm3-lab / Dan Hawkley (RLT) reciprocal verification: governance documents, tools and evidence. Prepared 2026-12-08. **Nothing here is a certification, and no policy is adopted.** The original manuscript PDF is deliberately NOT in this repository.

## For a reviewer (GPT or human)
- To review **a document**, read only that document's folder (below) plus the evidence it cites. Be aware that this repository also contains the author's conclusions in other folders (audits, ledgers): a review done with access to them is **independent but not blind**; say so in your report.
- To reproduce **LG evidence from sources**, use `gpt-evidence-package/` only: Lean sources, original specs, checker source, fixtures, environment manifests and `REPRODUCE.md`. It holds no conclusions.
- Report format: findings with demonstrable evidence, raw command output, what you could not run.

## Map
| Folder | What | Status |
|---|---|---|
| `governance/DM3-RV-001/v0.2-historical/` | Policies and Procedures Manual v0.2 (preserved unchanged) | historical |
| `governance/DM3-RV-001/v0.3-proposed/` | Manual v0.3 (74 requirements), findings ledger, change record, crosswalk, status vocabulary | PROPOSED |
| `governance/DM3-RV-002/` | Researcher's Quick Start v0.1 (historical) and v0.2 (+ ledger, change log, command reference, pinned-replay sequence) | PROPOSED; NOT VALIDATED |
| `starter-template/` | Project starter with tools (compliance calculator, evidence manifest, project checker, prerequisite checker); 24 tests | tested on Linux only |
| `training-project/` | Sum-of-first-n training project (Lean, independent check, mutation, registers, proposed CI) | built by author; no other researcher has run it |
| `lg-reciprocal-verification/audit/` | LG-AUDIT v0.1, v0.2, v0.3 (provisional) and the v0.2 GPT hand-off note | provisional |
| `lg-reciprocal-verification/dan-pr/` | The four patches (`series/`) and a README. **Locally prepared; NO GitHub pull request exists** | not reviewed by Dan |
| `lg-reciprocal-verification/bridge/` | Fidelity matrix, bridge analysis, geometric-bridge research specification | specification only |
| `lg-reciprocal-verification/compliance/` | Euler and LG compliance registers (separate files) | no gate is PASS for LG |
| `gpt-evidence-package/` | Evidence-only package | see its README |

## Key facts (read before relying on anything)
- Pinned Lean 4.34.1 replay of LG: **BLOCKED** (needs a host with about 10 GB). A non-pinned compile reproduced 149/149 and 373/373 axiom records: supporting evidence only.
- The history test in the patch series skipped in the author's cloud copy: not evidenced until run on a full clone.
- Both Dan's baseline commits (8be1a3d historical, 176e91e candidate) are preserved.
- Dan has not accepted the shared policies. 63 (v0.2) / 74 (v0.3) requirements are all PROPOSED.
- Commit messages carry the line `sluhcdf@gmail.com + Sonnet 5.5` (the owner's attribution rule); remove it from patches before any public PR if undesired.
