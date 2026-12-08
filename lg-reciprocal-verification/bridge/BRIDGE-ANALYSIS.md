# The geometric identification bridge: what it is and what it needs (v0.2, PROVISIONAL)

Scope. Dan's formalization covers the combinatorial statements S-01..S-07 of FIDELITY-MATRIX.tsv. The paper's headline results (Theorem 1.1, 1.4 for H_k, 1.5, Cor 1.6, Prop 4.3) are statements about H_k(j) = chi(X_k, O(j)), the Hilbert polynomial of a Schubert variety in LG(m,2m). Nothing in the 8 Lean modules mentions X_k. This file separates what is missing into tiers, with an honest estimate of feasibility. It is an assessment from reading the paper and surveying Mathlib; it is not a proof plan that anyone has executed.

Mathlib survey caveat: a keyword and file-name search of the Mathlib checkout available here (rev 81a5d257, the v4.32.0 line, NOT Dan's pinned d13f23b). Absence of a keyword is evidence, not proof, of absence; repeat at the pin.

## Tier 0: what the paper actually imports (the two black boxes)
(G1) Demazure character formula: for the Schubert variety X_w in G/P and dominant lambda, H^i(X_w, L_lambda)=0 for i>0 and char H^0(X_w, L_lambda)^* = D_w(e^lambda).
(LS) Littelmann: D_w(e^lambda) = sum over LS paths pi of shape lambda with initial direction <= w of e^{pi(1)}.
Everything else in the paper (Lemmas 3.1, 3.2, Prop 3.3, Theorem 1.1) is derived from (G1)+(LS) plus Ehrhart-Macdonald reciprocity.

## Tier A: algebraic bridge (the realistic target)
Replace the geometric H_k(j) by its algebraic definition H^D_k(j) := augmentation of D_{w_k}(e^{j omega}) in the group ring Z[X(T)] of the type-C weight lattice. Claim to formalize: H^D_k(j) = F_k(2j) = #{order-preserving g : P_k -> {0..2j}, g even on diagonal} for all j>=0 (Theorem 1.1(a) in algebraic form).
 - Verified numerically here for every strict k with m<=4 (S-08): H^D_k from the monomial Demazure operator equals F_k(2j). The checker implements exactly this H^D_k, so Tier A is an exact formal target, not a guess.
 - Infrastructure: Mathlib has CoxeterSystem (GroupTheory/Coxeter), RootPairing and a Weyl group (LinearAlgebra/RootSystem/WeylGroup), MonoidAlgebra/AddMonoidAlgebra. It does NOT appear to have Demazure operators (the two hits for the keyword are in RootSystem files and are unrelated to divided-difference operators; to be confirmed), minimal coset representatives with explicit reduced words for this Weyl group, or Littelmann paths.
 - Route 1 (follow the paper): formalize LS paths and Littelmann's character formula. That is a published research-level theorem; formalizing it is a substantial project.
 - Route 2 (avoid LS paths): prove H^D_k(j)=F_k(2j) directly by induction on the reduced word c(k_l)...c(k_1) of Theorem 6.2, using Lemma 3.1 (Bruhat covers as adding a box) and the divided-difference identity for each simple step. This is a new proof, not in the paper; it may or may not exist in short form. Unknown feasibility; the finite verification suggests the identity is true.
 - Cost estimate: not computed; do not quote a number.

## Tier B: polynomiality and reciprocity (Theorem 1.1(b), (c))
Needs: F_k(2j) is a polynomial in j of degree |k|, and its values at negative j equal (-1)^|k| N_k(j).
 - Paper route: order polytope, lattice Lambda, Ehrhart-Macdonald reciprocity. Mathlib has no Ehrhart theory and no order polytopes (keyword search: none).
 - Alternative that stays combinatorial: a direct reciprocity argument for the parity-constrained counts by induction, using a peeling recursion for F_k analogous to Lemma 4.2. Dan's Lemma 4.2 (already formalized) is the N-side recursion. The F-side recursion and the interpolation argument (equal polynomial values at all nonnegative integers imply equality) are the missing pieces. Mathlib has Polynomial.hilbertPoly (RingTheory/Polynomial/HilbertPoly.lean) which turns rational generating functions numerator/(1-X)^d into polynomials; that may supply the polynomiality step.
 - Feasibility: plausible with moderate effort once Tier A is stated; this is the part closest to Dan's existing code.

## Tier C: the genuinely geometric statement
Identify H^D_k(j) with chi(X_k, O(j)) where X_k is a Schubert variety (B-orbit closure) in LG(m,2m) and O(1) the ample generator. Needs: the Lagrangian Grassmannian as a scheme with its Plucker embedding, Schubert varieties as closed subschemes, line bundles, coherent sheaf cohomology and Euler characteristic of projective schemes, Hilbert polynomial of a projective scheme, and the Demazure character formula itself (Kempf vanishing / Frobenius splitting or equivalent). Mathlib (rev surveyed) has Proj, affine schemes, a module Grassmannian (RingTheory/Grassmannian.lean) and Lie-theoretic root data, but no coherent cohomology theory, no Schubert varieties, and no Demazure character formula (keyword searches). I regard Tier C as out of reach for a bounded project. The recommended handling is to keep (G1) and (LS) as explicit, named hypotheses of the final Lean theorem (hypotheses, never Lean `axiom` declarations), so the statement reads: given (G1) and (LS), Theorem 1.1(a) holds for H_k = chi(X_k,O(j)). The assumption ledger then shows exactly what remains imported from the literature, matching the paper's own "(G1),(LS) and nothing else" boundary.

## Recommended order
1. Fix the combinatorial layer first (done in source; pinned compile outstanding).
2. State Tier A and Tier B as Lean statements with sorry-free interfaces and verify them numerically against the Python checker for small m (the checker is the oracle).
3. Prove Tier B (combinatorial reciprocity) in Lean.
4. Attempt Tier A by Route 2; fall back to Route 1 only if a proof is shown to be unavailable.
5. State the final theorem with (G1),(LS) as explicit hypotheses; list them in the claim register with status IMPORTED.

## What this does not do
It does not claim that Dan's modules are wrong, nor that the paper is correct. The independent Demazure computation supports the paper's displayed identities for m<=4 (1,699 exact checks, 0 failures); it does not prove them. Two caveats on that evidence: it uses the Demazure character formula (G1), which is exactly the paper's input, so it does not test (G1) itself; and it tests m<=4 only.
