# Referee checklist v2 for the Euler 1747 classical manuscript v13
Purpose: tell an independent number theorist exactly where to look, in order of risk, and what would falsify each step. The manuscript is a candidate; nothing here has been refereed. Do not circulate as a solved problem. No outreach has been made to any author.

Time estimate: Part 1 (≈ 2–3 hours), Part 2 (≈ 1 day), Part 3 (≈ 1 hour of computer time).


## Part 0. Findings from the v12 referee review and their repairs (check these first)
| ID | Finding in v12 | v13 repair | Where to verify |
|---|---|---|---|
| M1 | False rounding claim for norm-Euclidean property | Strict nrd(x−q) < 1 for all x ∈ ℍ_ℚ, both translates | §4.1 |
| M2 | Prop P(a) ignored half-integral Hurwitz quaternions | z₁,z₂ ∈ ℤ[½][i]; reduction via ℤ[½] → F_p; R_mix ↔ half-integral α | Prop P(a) |
| M3 | "Each prime ≡ 3 mod 4 occurs an even number of times" (false: 21 = 3·7) | Total multiplicity even, hence at least two such primes | §9.2 |
| M4 | Hecke relations without admissibility; ideal uniqueness unproved | Hypotheses restored; local lattice lemma (L); (H1), (H2) | §4 Hecke relations |
| M5 | Local maxima unproved; fifth powers vs roots, exact vs majorant conflated | Ratio proofs, tables, B₁ and C₂⁵ stated; 34.386 not used | §8.4 |
| M6 | Lean claims overstated | Narrowed to named declarations; hand audit labelled | §0, §10 |
| M7 | Splitting transport unchecked | Φ with five checks; χ preserved up to sign | §6.4 |

Residual risk for the referee: the local lemma (L) assumes 𝓗⊗ℤ_q ≅ M₂(ℤ_q) for odd q and the correspondence of right ideals with lattices; the margin B₁^{1/5} ≈ 2.2993 vs 2.3 is thin.

## Part 1. Highest-risk steps (a failure here breaks the derivation)
| # | Where (v13) | Question | Falsified if | Source to compare |
|---|---|---|---|---|
| 1 | §6.1 N1 | Does O′H = bH with O′ maximal force End(E) = bHb⁻¹ for every supersingular E/F̄₂? Is Ram = {2,∞} placed in the *same* algebra as the Hurwitz order? | Any step uses a property of 𝓗 not proved (right-principal ideals is proved in Lean) | Voight 42.1.9, 14.6.1, §14.3 |
| 2 | §6.3 vertices | Vertices of CL's G(2,ℓ,scalars) with N = r ≡ Γ_geom∖PGL₂(F_r), \|Γ\| = 12, Aut(E₀,φ) = {±1} | An automorphism other than ±1 acts as a scalar on E₀[r] for some admissible r | CL Rem 1.2, Def 1.3, Rem 1.16 |
| 3 | §6.3 edges, (6.4) | Out-edges ↔ the ℓ+1 subgroups C; 24 elements of S_ℓ per C; no collapsed or doubled edges | Two distinct C give the same edge, or an edge needs a non-free quotient | CL Def 1.3 ("modulo postcomposition by automorphisms of (E_j,φ_j)") |
| 4 | §6.5 | Prop 2.2.2 with ℓ·Id ∈ H gives A = A*; weights all equal ⇒ A symmetric | CL's (2.2.1) weighting is not a_i = \|Aut(E_i,φ_i)\| as read, or ⟨ℓ⟩ is not trivial for H = scalars | CL (2.2.1), Prop 2.2.2 pp. 147–148 |
| 5 | §6.6 | ⊕ker(w_{i,*}) = {1,χ}^⊥ in both cases (ℓ/r) = ±1; R_H has two points | Rem 2.3.6's description differs when the orbit C_i has two points | CL Def 1.5, Prop 2.3.2, Rem 2.3.6, Def 2.3.1 |
| 6 | §6.7 + §6.8 | **Is CL Theorem 2.3.8's proof valid for p_CL = 2, N = r odd, H scalars?** In particular Thm 4.6 (rigidification by level 3N, orders of ramification (4.8)), Lemma 4.13, Prop 4.12, the Katz–Mazur inputs | A used Katz–Mazur statement fails in characteristic 2 for level (H × B₀(2)) | CL §3–§4, App. A; Katz–Mazur Ch. V Thm 1.6, Prop 1.10, Thm 1.16, Cor 6.10; ch. 5, 6 |
| 7 | §4 (a)–(d) | Constant 8, K_p-membership iff vanishing coordinate pair, equidistribution on determinant classes, μ_p = 6/(p(p−1)) | A different factor than 8 or a coset miscount changes 2/(p(p−1)) | HHKK §3.3 |
| 8 | §4 Hecke relations (H1), (H2), lemma (L) | Factorization counts 24 / 24(ℓ+1); uniqueness of the norm-m ideal containing α𝓗 when gcd(m,n)=1 | α ∈ ℓ𝓗 vs α ∉ ℓ𝓗 case split wrong, or local lattice correspondence fails | Standard Brandt/Eichler theory |

## Part 2. Items imported and not re-proved here (check applicability, not proofs)
1. Deligne's theorem as used inside CL Thm 3.8 (Weil I, Thm 1.6): the roots of Frobenius on H^i of an abelian variety over F_ℓ have absolute value ℓ^{i/2}.
2. Eichler–Shimura on Pic⁰(M_{K,F_ℓ}) (CL Thm 3.7) for K = H × B₀(2): level prime to ℓ since ℓ is odd and ℓ ∤ r.
3. Néron-model exactness and semi-abelian reduction (Lemma 4.13 pp. 162–163) at primes q ∤ N, including q = 2.
4. Proper smooth base change and the comparison theorem (Thm 4.17, Lemma 4.15) for ℓ′ ∤ 2ℓr.
5. D6: kernel of End(E₀) → End(E₀[r]) is r·End(E₀) — the elementary argument is in the unrefereed v10 addendum; Silverman III.4.11 would also do.
6. Jacobi's four-square theorem; Skolem–Noether.
7. Not needed (redundant for this route): Jacquet–Langlands, Page–Wesolowski, Silverman III.8.1–8.2, V.3.1.

## Part 3. Arithmetic and computational checks
| Check | Procedure | Expected |
|---|---|---|
| Finite certificate (HHKK §7) | Run the appendix script of v13 (numpy, sympy) | 287 primes; 1,344,661 retained; U(313) = 0; Table 1 values (U(1)=2,849,643 … U(289)=1) |
| Final inequality | Evaluate 21/50 + (23/30)(5/4)(4/9)(4/15+1/64) + (44/15)(4/9)(1/15 + 19/(30·64) + 1/64³) in rationals | 21,235,493/33,177,600 < 2/3 |
| Constants | C₂⁵ = 7962624/160225; HHKK's C₁⁵ = 183143120027364343/2849934139195392 (with the cruder local bound (p/(p+1))(e+1)/p^{e/5}) | both < (11/5)⁵, (23/10)⁵ |
| (5.4) | 2Σ_{p≡3(4)} 1/(p(p−1)) | 0.41707… < 21/50 |
| Lean | Build `EDcert`, `EDd6`, `EDb8`, `Section83` at Lean 4.32.0 / Mathlib 81a5d257; read `#print axioms` for `EDcert.euler_finite_k`, `EDcert.euler_1747_of_H31gt3_k`, `EDd6.euler_1747_of_rpeigenAll` | only propext, Classical.choice, Quot.sound; `EDd6.euler_1747_of_rpeigenAll` has hypothesis `RPEigenAll` |
| Lean/classical operator match | Read `StageA4f.U_mk`, `StageA4g.Tn`, `StageA4o.Tl`, `StageA4a.TY_mk` against (4.2) and (6.4) | left multiplication, full Hn n (not mod units), factor 1/24, right cosets Γg |
| Small-case model | Build T_ℓ on Γ∖PGL₂(F_r) for r ∈ {7,11,19,23}; compare spectrum on {1,χ}^⊥ with 2√ℓ | max \|μ\| < 2√ℓ (tests instances, not the proof) |

## Part 4. Known weaknesses the referee should weigh (from §12)
1. N1–N4 audited for consistency, not re-derived.
2. Katz–Mazur imported through CL, not opened; the char-2 reading of CL §3–4 is ours.
3. Local-degree bookkeeping (CL (4.8)) checked for consistency only.
4. v10 addendum unrefereed.
5. Deligne imported; nothing here is independent of it.
6. Lean not recompiled in the audit session.
7. Euler's letter, Dietmann–Elsholtz, Greaves unread.
8. HHKK unrefereed; its architecture is reused after re-derivation.

## Part 5. Questions to put to the referee
1. Is the p_CL = 2, H = scalars, N = r specialization of CL Theorem 1.6/2.3.8 legitimate, i.e. are the Katz–Mazur inputs valid for level H × B₀(2)?
2. Is the identification End(E₀) ≅ Hurwitz order, together with the vertex and edge dictionary of §6.3, complete and correct?
3. Does the Euler statement for n ≡ 2 mod 4 then follow as in §10?
4. Is anything attributed to HHKK or to CL misrepresented?
Please report disagreement with the step number in Part 1.
