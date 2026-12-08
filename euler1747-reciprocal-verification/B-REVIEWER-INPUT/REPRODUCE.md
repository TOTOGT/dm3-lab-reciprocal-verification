# REPRODUCE — pinned Lean environment and execution procedure
Run each step yourself and keep the raw output. If a step cannot be run, the dependent requirement is BLOCKED or NOT_RUN with the exact obstacle; it is never PASS. No step here was run by the package preparer on your behalf.

## 0. Package integrity
`sha256sum -c SHA256SUMS` in this folder (every file). Also hash the three CI zips and `F8Final.lean` and compare with `subject/ci-evidence/ARTIFACT-HASHES.tsv` and VERIFICATION_SPEC.md. Compare the artifact digests with those GitHub shows for run 47867017691 (https://github.com/TOTOGT/DM3-lab/actions/runs/47867017691).
If the repository is not readable by your account, requirements A-04..A-07 and B-10 are BLOCKED; say so and continue with the others.

## 1. Source at the frozen commit
```
git clone https://github.com/TOTOGT/DM3-lab && cd DM3-lab
git checkout 46c6cae37e560ddeb5f666eb1a7a27baafd91767     # branch f8-unconditional-euler-ci
git rev-parse HEAD                                        # must print the full commit above
```
The workflow that produced run 10 is `.github/workflows/f8-unconditional-euler.yml` at that commit; it is the authoritative list of build steps. The Lean files of the chain live under `euler/lean/` and the CI-added modules under the `f8-final/` and related directories named in the workflow.

## 2. Toolchain and dependencies (pins)
Lean `v4.35.0` (Lean (version 4.35.0, commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc)); Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`; RamanujanPetersson `dd91d581966c5c49e9b1221afe2530e326718dba`; Stacks `c496df0d9beea9deaeabcea8492605f9a0a2313b`. Confirm the pins against `subject/lean-sources/lake-manifest.json` and PINS.txt. Verify the binary identity yourself (`lean --version` AND a hash of the binary you downloaded against the release you trust); printed text alone is not identity.

## 3. Build and declaration-specific axiom audit
Follow the workflow's build steps. Resource note: the full chain is large (the CI run took about 40 minutes and relies on a restored checkpoint of earlier built modules, artifact 15916696948, which GitHub may no longer retain; if it is gone a cold build may be needed, expect roughly 10 GB or more of disk). Then compile `F8Final.lean` and `F8Verify.lean` and capture:
```
#check @F8Final.euler_1747_unconditional
#print axioms RPCert.singlePrimeRP_certified
#print axioms F8Final.singlePrime_adapter
#print axioms F8Final.euler_1747_unconditional
```
Acceptable axioms: propext, Classical.choice, Quot.sound only. Run `#print axioms` on every declaration in the dependency closure you audit, not only on the top theorem.

## 4. Statement fidelity and dependency inspection
Read the definitions named in CLAIM_REGISTER A-02, A-05, A-06 at the pinned commit. For the external development, check out the pinned commit, record its provenance, and audit its statement and axioms.

## 5. Computational check (A-09)
Write your own script (do not reuse anyone's) that, for every n ≡ 2 (mod 4) in your range, finds a, b with a + b = n and all prime factors of a and of b ≡ 1 (mod 4). Keep the script and its raw output.

## 6. Layer B execution
Run the appendix script of the manuscript (§9.3) and any recomputation you need for §4 and §8; keep raw output.

## 7. What you return
`REPORT.md` (use REPORT_TEMPLATE.md), the filled `COMPLIANCE.tsv`, and an `evidence/` folder; then compute `sha256sum` over all of them.
