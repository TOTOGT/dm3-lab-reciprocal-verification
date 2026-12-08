# v12 → v13 correction ledger (Euler 1747 classical manuscript)
30 Nov 2026. v10, v11 and v12 are untouched. Nothing was pushed, merged, published or dispatched; no outreach. The central Codogni–Lido route is unchanged: no mathematical obstruction was found.

Provenance key: **PREV** = computation or receipt from earlier sessions, carried over, not rerun. **NEW** = check made in this pass. **HAND** = written argument, not machine-checked.

| # | v12 location | Finding | v13 repair | Status |
|---|---|---|---|---|
| M1 | §4.1 | "Rounding gives remainder norm ≤ 1, equality only when the remainder is zero" is false as stated: all coordinates ±1/2 gives norm exactly 1 at an integral translate | Strict remainder-norm argument over both translates (ℤ⁴ and (ℤ+½)⁴): for every x ∈ ℍ_ℚ some q ∈ 𝓗 has nrd(x−q) < 1; division with remainder, then principal right ideals | HAND (NEW). Lean `Section71b–73d` is PREV |
| M2 | Prop P(a) | Coordinates declared in ℤ[i]; Hurwitz elements may be half-integral | z₁,z₂ ∈ ℤ[½][i]; reduction mod odd p through ℤ[½] → F_p; x = α(1+i) with 1±i units mod p; R_mix ↔ half-integral α | HAND (NEW) |
| M3 | §9.2 | "A prime ≡ 3 mod 4 occurs an even number of times" is false (21 = 3·7) | Total multiplicity of primes ≡ 3 mod 4 is even; hence ≥ 2 of them (possibly equal), the smaller ≤ √w < 4096. 21 = 3·7 recorded as regression example | HAND (NEW). Python reproduction of Table 1 is PREV, not rerun |
| M4 | Hecke relations | Admissibility hypotheses dropped; uniqueness of the norm-m ideal containing α𝓗 unproved | Explicit hypotheses (m,n ≥ 1, gcd(m,n)=1, gcd(mn,2p)=1; ℓ prime, ℓ ∤ 2p). New local lemma (L) via lattices in ℤ_q² gives uniqueness (v_q(nrd α)=e) and the 1 vs q+1 split for e=1; (H1), (H2) proved from it | HAND (NEW). Lean `Tn_rel`, `Tn_mult` PREV |
| M5 | §8.4 | Local maxima asserted; exact factors, majorants, fifth powers/roots conflated | Consecutive-term ratio proofs (including e=0 and the decreasing infinite tail; primes ≥ 32 never help). Separated: exact f_p, majorant g_p, h_q, fifth powers vs fifth roots. Proof uses only B₁ = 183143120027364343/2849934139195392 ≈ 64.262 ≥ C₁⁵ (B₁^{1/5} ≈ 2.2993 < 2.3; margin small) and C₂⁵ = 7962624/160225. 34.386 is a product of exact local fifth-power maxima, not used in the proof | Thresholds, maxima and products re-evaluated in exact rational arithmetic (NEW, small) and agree with v12 values (PREV) |
| M6 | §0, §10 | "Every elementary step … Lean-checked" overstated | Status table rewritten; §10 narrowed to the named declarations (`EDd6.hprime_of_rpeigenAll`, `EDb8.H31gt3_of_hprime`, `Section83.h31ndvd_of`, `EDcert.euler_1747_of_H31gt3_k`, `EDcert.euler_finite_k`); classical-to-Lean correspondence stated as hand audit, not kernel-verified; receipts not re-read, nothing recompiled | Wording only |
| M7 | §6.4 | Transport to the geometric quotient not shown to preserve structure | Explicit bijection Φ(Γ_ρ g)=Γ_geom·cg with five checks: well-defined, counting inner product, constant function, intertwining of (6.4) and (4.2), determinant character preserved up to sign ε=(det c/r), so W={1,χ}^⊥ is preserved | HAND (NEW) |
| M8 | Checklist | — | Updated: see EULER-1747-REFEREE-CHECKLIST-v2.md | — |

## Numerical checks in this pass (NEW, small)
Exact rational recomputation of e*(p), local maxima of f_p, g_p, h_q, and their products: all agree with v12. No large experiments were run. The finite certificate (287 primes, 1,344,661 retained, 43 summands, U(313)=0) and the final inequality 21235493/33177600 < 2/3 are PREV and not rerun.

## Not changed
Hurwitz identification N1–N4 (hand audit only); Katz–Mazur and Deligne imported through CL; unrefereed v10 addendum (D6); Lean receipts and Lean files; F8 (unconditional `RPEigenAll`) remains the principal open task; Batch 2 and Batch 3 on HOLD.

## Caveat
M1–M7 were found by a referee reading v12; v13 may contain further errors. Designation unchanged: classical proof candidate, internally audited, awaiting independent review.

## Freeze note
`EULER-1747-CLASSICAL-MANUSCRIPT-v13-FROZEN.md` = v13 plus three wording-only changes: the [LEAN] label and ledger rows D7/D8 now say "reported checked" instead of "proved/kernel-checked", and the title line is marked as the frozen text. No mathematics changed. Hashes in `SHA256SUMS-v13.txt`. Designation unchanged: classical proof candidate, internally audited, awaiting independent review; not peer-reviewed; not machine-verified end to end.
