# VERIFICATION_SPEC — Euler 1747 (frozen research package)
Protocol: dm3-lab Reciprocal Research Verification, Euler1747 operational edition 1 (2026-12-08). Nothing in this package is certified. You are asked to reach your OWN, evidence-backed verdict.

## 1. Subject (frozen)
**Layer A — Lean theorem (primary).** Repository `TOTOGT/DM3-lab`, branch `f8-unconditional-euler-ci`, commit `46c6cae37e560ddeb5f666eb1a7a27baafd91767`. File `subject/lean-sources/F8Final.lean` (sha256 a96a3e6b62481417c8d0d372ac218778a3c601dfd4a3e4d3371f0eb4c7f47535). Claimed theorem:
```lean
theorem F8Final.euler_1747_unconditional (n : ℕ) (hn4 : n % 4 = 2) :
    ∃ a b : ℕ, Euler1747.EulerGood a ∧ Euler1747.EulerGood b ∧ a + b = n
def Euler1747.EulerGood (a : ℕ) : Prop := 0 < a ∧ ∀ p : ℕ, p.Prime → p ∣ a → p % 4 = 1
```
Informal statement: every positive integer n ≡ 2 (mod 4) is a sum of two positive integers all of whose prime divisors are ≡ 1 (mod 4) (the summand 1 is allowed). This is the statement of Theorem 1.1 of HHKK (Howe, Huffman, Kohlmeyer, Kruer, hexagon:2611.00370v1, 12 Nov 2026, an UNREFEREED, AI-assisted preprint; obtain it yourself). The Lean route uses a theta-lift into an external Ramanujan–Petersson development; it is a different route from HHKK's.
Environment pins (`subject/lean-sources/PINS.txt`, `lake-manifest.json`): Lean v4.35.0 (commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc); Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679; RamanujanPetersson dd91d581966c5c49e9b1221afe2530e326718dba; Stacks c496df0d9beea9deaeabcea8492605f9a0a2313b; L9 checkpoint artifact 15916696948. CI run 47867017691 (run 10); artifact hashes in `subject/ci-evidence/ARTIFACT-HASHES.tsv`.

**Layer B — classical manuscript.** `subject/manuscript/EULER-1747-CLASSICAL-MANUSCRIPT-v13-FROZEN.md` (sha256 8f4e9e499ed1129b36edf9670686ecf22e136f6f380aee031c44ff47f850ac11): a hand-written derivation of the same statement from Codogni–Lido Theorem 2.3.8 (Route B). It was frozen on 30 Nov 2026, BEFORE the Layer A result existed, so its statements about the Lean status are historical; judge its mathematics, not its status table. Layer B is independent of Layer A: a Layer B failure does not refute Layer A, and vice versa. Report them separately.

## 2. What you must decide
For each requirement in `COMPLIANCE.tsv` give exactly one of **PASS, FAIL, BLOCKED, NOT_RUN** (and NOT_APPLICABLE only with a stated reason). Do not force a binary verdict when mandatory evidence is incomplete: an unexecuted replay is BLOCKED or NOT_RUN, never PASS. Evidence classes: VERIFIED (you executed it, raw output kept), READ (you read the source, no execution), CITED (relies on a published result, location given), AUTHOR-REPORTED (relies on the authors' statement), UNRESOLVED.

## 3. Acceptance criteria (per requirement)
A requirement is PASS only if you hold raw evidence that you produced yourself (or, for provenance items, that you hashed yourself) and the evidence meets the criterion in the `acceptance` column. READ is sufficient for statement-fidelity items only. Everything else needs execution or an explicit citation with location.

## 4. Independence and boundaries
Work only from this package and public sources. Do not ask dm3-lab, Pablo or any other reviewer session for conclusions before your report is frozen. The package contains no earlier verdicts; if you are shown or find any, say so in the report (independence declaration P-01) and continue. Reproduction commands: `REPRODUCE.md`. Known infrastructure limitations: `KNOWN_LIMITATIONS.md` (read before starting; it changes which tools you may trust).
