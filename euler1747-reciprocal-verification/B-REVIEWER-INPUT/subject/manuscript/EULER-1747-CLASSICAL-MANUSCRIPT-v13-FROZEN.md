# Euler's 1747 statement for n ≡ 2 (mod 4): a classical derivation with the spectral input from supersingular isogeny graphs
Manuscript candidate v13 (frozen text for independent review) · 30 Nov 2026 · prepared by Claude (Sonnet 5.5) for G6 LLC / P. N. Grossi · v10, v11 and v12 are preserved unchanged. v13 corrects the findings M1–M7 of the v12 referee review (see the v12→v13 correction ledger).

**Status in one paragraph.** This is a *candidate* for independent review. It has been audited only by its author-model and by a second internal reader; it is **not peer reviewed**. The mathematics below is a derivation from published theorems (principally Codogni–Lido, JNT 286 (2026) 131–184, Theorem 2.3.8, whose proof rests on Deligne's proof of the Weil conjectures). The proof is therefore **not independent of Deligne** and makes **no claim of priority**: the statement was claimed earlier by HHKK (hexagon:2611.00370v1, an unrefereed preprint). The Lean proof of the arithmetic chain is conditional on the single hypothesis `EDd6.RPEigenAll`; `RPEigenAll` itself is **not** formalized. Do not describe this as a solved problem, a machine-verified proof, or a refereed result.

Labels: **[EXT]** published theorem used as stated · **[PRE]** claim of the unrefereed preprint HHKK · **[NEW]** step derived here from [EXT] · **[LEAN]** Lean declaration in the DM3-lab repository, reported kernel-checked in the project notes (receipts not re-read, nothing recompiled in this session); a [LEAN] tag does not mean the surrounding prose is machine-verified · **[HAND]** argument audited by hand only · **[REPRO]** numeric result recomputed independently in Python in this session.

---

## 0. Verification status (read this first)

| Component | Status |
|---|---|
| Classical spectral bridge (§§6.1–6.7) | Hand-derived candidate; internally audited; not independently refereed |
| Classical-to-Lean correspondence (§§6.4, 7) | Definition-level hand audit (definitions and statements read, proof bodies not read); **not kernel-verified** |
| Prose arithmetic arguments (§§2–5, 8, 9) | Hand-written and hand-checked; each has a named Lean counterpart, but a checked Lean declaration does not by itself verify the sentences of the prose |
| Conditional arithmetic assembly (§10) | Reported kernel-verified conditional on `RPEigenAll`: the four declarations named in §10, with standard axioms per CI receipts recorded in project notes (receipts not re-read, nothing recompiled here) |
| Finite certificate (§9.4) | Reported kernel-verified (`EDcert.euler_finite_k`, per the same notes). The HHKK-style computation of §9.3 is an independent Python run, not a Lean proof |
| Published external inputs (§11) | Cited with precise locations; Deligne and Katz–Mazur are *imported*, not re-proved or re-read |
| Unconditional `RPEigenAll` in Lean | **Open.** Two formal routes exist (F8 theta lift into the Axiom Ramanujan–Petersson development; direct Weil/Eichler–Shimura formalization); neither is complete |
| End-to-end unconditional Lean theorem | **Open** |
| Independent specialist review | **Pending.** See the separate referee checklist |

Known limitations are collected in §12. They are part of the result, not footnotes.

---

## 1. Statement, history, relation to HHKK

**Theorem E.** Every positive integer n ≡ 2 (mod 4) is a sum n = a + b of two positive integers, each of whose prime divisors is ≡ 1 (mod 4) (the summand 1 is allowed).

Let A be the set of positive integers all of whose prime divisors are ≡ 1 (mod 4); 1 ∈ A and A is closed under multiplication.

- Euler stated the assertion in a letter to Goldbach of 6 May 1747 (Letter 115 of the Euler–Goldbach correspondence, Opera Omnia IVA vol. 4, 2016, pp. 935–936). We know the wording only through HHKK §1; **Euler's letter itself has not been read** by us.
- Dietmann–Elsholtz (Banach Center Publ. 118 (2019) 177–179) are reported in HHKK §1 to have proved the statement for all sufficiently large n using Greaves's theorem on four squares with two prime variables. **Not read** by us.
- **HHKK** (W. Howe, G. Huffman, J. Kohlmeyer, L. Kruer, hexagon:2611.00370v1, posted 12 Nov 2026) claim a proof for all n: an explicit analytic threshold 64⁴ = 16,777,216 and an exact finite certificate below it. The preprint's acknowledgment states that OpenAI Codex generated the argument, performed the exact calculations and drafted the manuscript under human direction. It is unrefereed, and we know of no code or certificate release. We read it in full (8 pages) in the course of this work. **Their earlier claimed proof is the source of the architecture of §§3, 4, 8, 9 below**; we re-derived each step and reproduced its numerical constants (§8, §9), but the architecture is theirs.

**The difference between the two routes is confined to one lemma.** Both proofs reduce Theorem E to the same spectral statement about the Hecke operators T_ℓ on functions on Y_r = Γ_r∖PGL₂(F_r) (Lemma S below). HHKK obtain it by the Jacquet–Langlands correspondence and the Ramanujan–Petersson bound for weight-2 newforms. We obtain it (Theorem A, §6) by identifying Y_r with the vertex set of a supersingular isogeny graph in characteristic 2 and applying Codogni–Lido's spectral theorem, which they prove by Eichler–Shimura on the Jacobian of a modular curve over F_ℓ and Deligne's theorem. **Both routes use Deligne. This manuscript does not claim independence from Deligne, nor independence from HHKK's architecture, nor priority.**

---

## 2. Reduction

**Lemma 2.1 (equivalence with the formal target).** For a positive integer a: (a ≡ 1 mod 4 and no divisor of a is ≡ 3 mod 4) ⇔ every prime divisor of a is ≡ 1 mod 4.
*Proof.* (⇒) a is odd, so a prime divisor is ≡ 1 or 3 mod 4; ≡ 3 is excluded as a divisor. (⇐) A product of numbers ≡ 1 mod 4 is ≡ 1 mod 4, so every divisor is ≡ 1 mod 4. ∎
Thus Euler's wording and Theorem E coincide. Lean: `Euler1747.EulerGood a := 0 < a ∧ ∀ p prime, p ∣ a → p % 4 = 1` [LEAN].

**Lemma 2.2 (reduction to n = 2m, all prime factors of m ≡ 3 mod 4).** Let n ≡ 2 (mod 4), n = 2m with m odd. Write m = g·m₀ with g the product of the prime-power parts of m at primes ≡ 1 mod 4 (so g ∈ A) and m₀ the product of those at primes ≡ 3 mod 4. If 2m₀ = a + b with a, b ∈ A, then n = ga + gb with ga, gb ∈ A. ∎
So it suffices to prove Theorem E for n = 2m where m is odd and every prime divisor of m is ≡ 3 (mod 4) (m = 1 allowed). Call such n *reduced*. Let P₃ be the set of primes ≡ 3 (mod 4). [LEAN: strong induction in `EDcert.euler_1747_of_H31gt3_k`.]

---

## 3. Four squares and the obstruction sets

Let n = 2m be reduced, σ, τ the divisor sum and count, R(n) = #{x ∈ ℤ⁴ : Σxᵢ² = n} (signed, ordered).

**3.1 (Jacobi).** R(n) = 24σ(m). [EXT: Jacobi's four-square theorem, r₄(N) = 8Σ_{d|N, 4∤d} d; for N = 2m the sum is 3σ(m).] [REPRO: R(2m) = 24σ(m) checked by enumeration for m ∈ {3,7,9,21,33}.]

**3.2 (mixed representations).** Since n ≡ 2 mod 4 and squares are 0 or 1 mod 4, exactly two coordinates are odd. Permuting coordinates preserves R, and the six placements of the two odd coordinates occur equally often. Let R_mix(n) consist of x with x₁+x₂ and x₃+x₄ both odd (the four placements with one odd coordinate in each pair). Then |R_mix(n)| = (4/6)·R(n) = 16σ(m). [REPRO: checked for the same five m.]

**3.3 (the obstruction).** For p ∈ P₃ let b_p(n) = #{x ∈ R_mix(n) : (p | x₁ and p | x₂) or (p | x₃ and p | x₄)}.
*Claim.* If x ∈ R_mix(n) lies in no exceptional set, then a = x₁²+x₂² and b = x₃²+x₄² satisfy a + b = n, a, b ∈ A.
*Proof.* a is a sum of two squares of opposite parity, hence odd and positive. A prime q | a with q ≡ 3 mod 4 divides x₁²+x₂², and −1 is a non-residue mod q, so q | x₁ and q | x₂, which is excluded. Same for b. ∎
Consequently Theorem E for reduced n follows from

  Σ_{p∈P₃} b_p(n) < |R_mix(n)| = 16σ(m), i.e. (1/R(n)) Σ_p b_p(n) < 2/3.  (3.4)

(Only p ≤ √n contribute: p | x₁,x₂ with (x₁,x₂) ≠ 0 forces p² ≤ x₁²+x₂² ≤ n.)

**3.5 (primes dividing m).** Let p ∈ P₃, p | m. If p | x₁,x₂ then x₃²+x₄² ≡ n ≡ 0 (mod p), so p | x₃,x₄: all four coordinates are divisible by p, whence p² | n, i.e. p² | m. Hence b_p(n) = 0 if p² ∤ m, and otherwise b_p(n) = |R_mix(2m/p²)| = 16σ(m/p²). Writing m = pᵉu with p ∤ u: σ(m/p²)/σ(m) = (p^{e−1}−1)/(p^{e+1}−1) < 1/p². Therefore for p | m:

  b_p(n)/R(n) ≤ 2/(3p²) ≤ 2/(p(p−1)).  (3.6)

---

## 4. The Hurwitz quotient and Proposition P

**4.1 Setup.** Let 𝓗 = ℤ⁴ ∪ (ℤ+½)⁴ ⊂ ℍ_ℚ be the Hurwitz order, nrd = a²+b²+c²+d². It has 24 units and is Euclidean for the norm, so every right ideal is principal. [LEAN: Section71b–73d.] *Proof of the Euclidean property.* Let x ∈ ℍ_ℚ. Round each coordinate of x to a nearest integer to get q ∈ ℤ⁴ ⊂ 𝓗; each coordinate of x − q has absolute value ≤ 1/2, so nrd(x−q) ≤ 4·(1/4) = 1, with equality iff all four coordinates of x − q equal ±1/2. In the equality case x itself has all coordinates in ℤ + ½, i.e. x ∈ (ℤ+½)⁴ ⊂ 𝓗, so q′ := x ∈ 𝓗 gives remainder 0, of norm 0 < 1. In every other case nrd(x − q) < 1. Hence for every x ∈ ℍ_ℚ there is q ∈ 𝓗 with nrd(x − q) < 1 (**strictly**). Given a, b ∈ 𝓗, b ≠ 0, apply this to x = b⁻¹a: there is q ∈ 𝓗 with nrd(b⁻¹a − q) < 1, and r = a − bq ∈ 𝓗 satisfies nrd(r) = nrd(b)·nrd(b⁻¹a − q) < nrd(b). A nonzero right ideal I contains an element b of least positive norm; for a ∈ I, the element r = a − bq lies in I (I is closed under right multiplication by 𝓗) and has nrd(r) < nrd(b), so r = 0, i.e. a = bq ∈ b𝓗. Hence I = b𝓗. (Here the half-integral translate of the lattice is what makes the bound strict.) For odd m let Q_m = {α ∈ 𝓗 : nrd α = m}. Right multiplication by 1+i is a bijection Q_m → R(2m) (the two odd coordinates of an element of R(2m) make the four coordinates of its quotient by 1+i all integral or all half-integral), so |Q_m| = 24σ(m).

For an odd prime p, 𝓗/p𝓗 ≅ M₂(F_p) with nrd ↔ det. Let G_p = PGL₂(F_p), ρ_p the reduction map on {α : p ∤ nrd α}, Γ_p = ρ_p(𝓗^×). The only units with scalar reduction are ±1, so |Γ_p| = 12 and Y_p := Γ_p∖G_p has |Y_p| = p(p²−1)/12. [LEAN: `card_Gam = 12`.] Give ℂ[Y_p] the counting inner product. For m odd, p ∤ m:

  (T_m f)(Γ_p g) = (1/24) Σ_{α∈Q_m} f(Γ_p ρ_p(α) g).  (4.2)

It is well defined (replacing g by γg permutes Q_m by right multiplication by a unit), commutes with right translation by G_p, and:
- **T_m is self-adjoint**: lift functions to G_p; ⟨T_m f, h⟩ = (1/288) Σ_α Σ_g f(ρ(α)g) h̄(g) = (1/288) Σ_α Σ_{g'} f(g') h̄(ρ(ᾱ)g') because ρ(α)⁻¹ = ρ(ᾱ) in PGL₂ (ᾱα = nrd α is scalar), and α ↦ ᾱ permutes Q_m. [LEAN: `Tm_adjoint`.]
- **T_m 1 = σ(m)·1** (|Q_m| = 24σ(m)).
- **T_m χ_p = (m/p)σ(m)·χ_p**, where χ_p(Γ_p g) = (det g / p), well defined because scalars change det by squares and units have det ≡ nrd = 1. Indeed det ρ(α) = nrd α = m. [LEAN: `Tl_one_eig`, `Tl_chi_eig`.]
Let W = {1, χ_p}^⊥; it is T_m-invariant.

**Admissible indices.** T_m is defined (and (4.2) is well defined) only for m ≥ 1 with gcd(m, 2p) = 1. All Hecke statements below carry this restriction explicitly.

**Hecke relations.** Let p be an odd prime.
 (H1) If ℓ is a prime with gcd(ℓ, 2p) = 1 and m ≥ 1 with gcd(m, 2p) = 1: T_m T_ℓ = T_{ℓm} + ℓ·T_{m/ℓ} (the last term absent if ℓ ∤ m).
 (H2) If m, n ≥ 1, gcd(m, n) = 1 and gcd(mn, 2p) = 1: T_mT_n = T_{mn}.

*Local lemma (L).* Let α ∈ 𝓗 with nrd α = N, let q be an odd prime, and let J ⊂ 𝓗 be a right ideal of norm q^e (index q^{2e}) containing α𝓗; write v = v_q(N). (i) If v = e, then J is unique. (ii) If e = 1 and v ≥ 1, then J is unique if α ∉ q𝓗, and there are q+1 choices of J if α ∈ q𝓗.
*Proof.* A right ideal J of norm q^e contains q^e𝓗 (q^e = γγ̄ ∈ γ𝓗 for a generator γ), so J is determined by its image in 𝓗/q^e𝓗 ≅ M₂(ℤ/q^e), i.e. by J ⊗ ℤ_q ⊂ 𝓗 ⊗ ℤ_q ≅ M₂(ℤ_q) (q odd). Right ideals of M₂(ℤ_q) correspond to lattices L ⊂ ℤ_q² via J_L = {X : column space of X ⊂ L}, with index [ℤ_q² : L]² in M₂(ℤ_q); norm q^e means [ℤ_q² : L] = q^e. The condition α ∈ J_L means αℤ_q² ⊂ L. (i) If v_q(det α) = e then [ℤ_q² : αℤ_q²] = q^e = [ℤ_q² : L], so L = αℤ_q²: unique. (ii) e = 1: L has index q and contains αℤ_q² + qℤ_q². If α ∉ qM₂(ℤ_q), the reduction of α mod q has rank 1 (det ≡ 0), so αℤ_q² + qℤ_q² has index q and equals L: unique. If α ∈ qM₂(ℤ_q), then αℤ_q² ⊂ qℤ_q², and every one of the q+1 lattices L of index q (lines in F_q²) contains qℤ_q²: q+1 choices. A right ideal J of norm m contains m𝓗 and is therefore the intersection of its local components at the primes dividing m, so uniqueness at each prime of m gives global uniqueness. ∎

*Proof of (H1).* (T_mT_ℓ f)(Γg) = (1/24²) Σ_{γ∈Q_ℓ} Σ_{β∈Q_m} f(Γρ(γβ)g). For α ∈ Q_{ℓm}, factorizations α = γβ with γ ∈ Q_ℓ, β ∈ Q_m correspond to right ideals J = γ𝓗 of norm ℓ containing α𝓗 (then β = γ⁻¹α ∈ 𝓗 has norm m), together with the 24 choices of generator γ of J (units act freely). By (L)(ii) with q = ℓ, e = 1: 24 factorizations if α ∉ ℓ𝓗, 24(ℓ+1) if α ∈ ℓ𝓗. Hence Σ over factorizations of f(Γρ(αβ…)g) equals 24 Σ_{α∈Q_{ℓm}} f(Γρ(α)g) + 24ℓ Σ_{α∈Q_{ℓm}∩ℓ𝓗} f(Γρ(α)g), and Q_{ℓm} ∩ ℓ𝓗 = ℓ·Q_{m/ℓ} (empty unless ℓ | m) with ρ(ℓα′) = ρ(α′) in PGL₂. Dividing by 24² gives (H1). Note ρ is applied only to elements of norm prime to p.
*Proof of (H2).* For α ∈ Q_{mn}, factorizations α = γβ with nrd γ = m, nrd β = n correspond to right ideals J of norm m containing α𝓗, times 24. For each prime q | m, v_q(nrd α) = v_q(m) because gcd(m, n) = 1, so (L)(i) gives uniqueness of the local component, hence of J (J is the intersection of its local components at q | m, and J ⊃ m𝓗). So there are exactly 24 factorizations, and T_mT_n = T_{mn}. ∎ [LEAN: `Tn_rel`, `Tn_mult`.]

**Lemma S (HHKK Lemma 3.2).** For p ∈ P₃, p ∤ m: ‖T_m|_W‖ ≤ τ(m)√m.
This is proved from Theorem A in §5.

**Proposition P (HHKK Prop. 3.1).** For p ∈ P₃ and reduced n = 2m:

  b_p(n)/R(n) ≤ 2/(p(p−1)) + 1_{p>3} · τ(m)√m / (3σ(m)).  (4.4)

*Proof.* If p | m use (3.6). Let p ∤ m, p ≥ 3.

*(a) Coordinates versus reduction.* Every α ∈ 𝓗 has coordinates (a,b,c,d) either all in ℤ or all in ℤ + ½ (for example α = (1+i+j+k)/2 is a unit of norm 1). Write α = z₁ + z₂j with z₁ = a+bi, z₂ = c+di ∈ ℤ[½][i] (coordinates in ½ℤ); the identity cj + dk = (c+di)j holds in ℍ. Reduction mod an odd prime p is the ring map ℤ[½] → F_p (2 is invertible), which extends to ℤ[½][i] → F_p[i], so the reduction of α is z̄₁ + z̄₂j with z̄₁, z̄₂ ∈ F_p[i]; "a coordinate pair of α is ≡ 0 mod p" means z̄₁ = 0 (resp. z̄₂ = 0) in F_p[i], a condition on the integers or half-integers a,b (resp. c,d) read in ℤ[½]/p = F_p. Since p ≡ 3 mod 4, F_p[i] ≅ F_{p²}, and the reduction of α lies in the algebra F_{p²} ⊕ F_{p²}j (jz = z̄j). Let C_p = F_p[i]^×/F_p^× ⊂ G_p and K_p = C_p ∪ C_pρ_p(j), a subgroup of order 2(p+1). The first coordinate pair of α is ≡ 0 mod p iff z₁ ≡ 0, the second iff z₂ ≡ 0, and an invertible reduction has z₁ = 0 or z₂ = 0 iff its projective class lies in K_p. For x = α(1+i) ∈ ℤ⁴ (x ∈ R(2m)): x = z₁(1+i) + z₂(1−i)j with 1±i of norm 2, units of F_{p²}, so a coordinate pair of x vanishes mod p iff the corresponding pair of α does, i.e. iff ρ_p(α) ∈ K_p. (This covers the integral and the half-integral α alike; the elements of R_mix correspond precisely to the half-integral α ∈ Q_m, since (x₀+x₁)/2 and (x₂−x₃)/2 are half-integers iff x₀+x₁ and x₂−x₃ are odd.)

*(b) Counting.* Hence b_p(n) ≤ #{x ∈ R(2m) with a vanishing pair mod p} = #{α ∈ Q_m : ρ_p(α) ∈ K_p}. Γ_p ∩ K_p consists of the four classes of 1, i, j, k. If ρ(α) ∈ Γ_pK_p, exactly 8 of the 24 elements uα (u a unit) have ρ(uα) ∈ K_p (the units u with ρ(u)γ₀ ∈ Γ∩K number 4·2 counting ±). Put O_p = {Γ_pk : k ∈ K_p}, |O_p| = |K_p|/|Γ_p∩K_p| = (p+1)/2, f_p = 1_{O_p}, μ_p = |O_p|/|Y_p| = 6/(p(p−1)). Then 
  b_p(n) ≤ 8·(T_m f_p)(Γ_p).  (4.5)

*(c) Averaging.* f_p is right-K_p-invariant, so T_mf_p is too, and (T_mf_p)(Γ_p) = ⟨f_p, T_mf_p⟩/|O_p|. The norm F_{p²}^× → F_p^× is onto and det ρ(z) = N(z), det ρ(j) = 1, so χ_p takes the values ±1 equally often on K_p, and the map K_p → O_p has fibres of equal size 4; hence Σ_{O_p}χ_p = 0. With h = f_p − μ_p·1 ∈ W and ‖h‖² = |O_p|(1−μ_p), ⟨f_p, T_mf_p⟩ = μ_p²σ(m)|Y_p| + ⟨h, T_mh⟩ ≤ μ_p²σ(m)|Y_p| + τ(m)√m‖h‖² (Lemma S). Dividing by |O_p|:

  (T_mf_p)(Γ_p) ≤ σ(m)μ_p + τ(m)√m(1−μ_p).

(d) Combining with (4.5) and R(n) = 24σ(m): b_p/R ≤ μ_p/3 + τ√m(1−μ_p)/(3σ) = 2/(p(p−1)) + τ√m(1−μ_p)/(3σ). For p = 3, μ_p = 1 and the second term vanishes. ∎ [LEAN: `StageA4o.pointwise_Kp`, `EDb8.H31gt3_of_hprime`; for p = 3, `Section83.bp3`: b₃(2m) ≤ 8σ(m).]

---

## 5. Lemma S from Theorem A

**Theorem A (§6).** Let r be an odd prime, ℓ an odd prime, ℓ ≠ r, f ∈ ℂ[Y_r], f ≠ 0, f ⟂ 1, f ⟂ χ_r, T_ℓ f = μf with μ real. Then |μ| < 2√ℓ (in particular |μ| ≤ 2√ℓ).

**Proof of Lemma S from Theorem A.** T_ℓ is self-adjoint on W, hence diagonalizable with real eigenvalues; write each as 2√ℓ·cos θ. Put U_e(θ) = sin((e+1)θ)/sin θ (U_e(0) = e+1, U_e(π) = ±(e+1)). The recursion in (4.3) with m = ℓᵉ (e ≥ 1) is T_{ℓ^{e+1}} = T_ℓT_{ℓ^e} − ℓT_{ℓ^{e−1}}, with T_1 = Id; since U_{e+1} = 2cos θ·U_e − U_{e−1}, on a T_ℓ-eigenvector of eigenvalue 2√ℓ cos θ the operator T_{ℓ^e} acts by ℓ^{e/2}U_e(θ), which has absolute value ≤ (e+1)ℓ^{e/2}. Write m = ∏ℓᵢ^{eᵢ}; every ℓᵢ ∈ P₃ is odd and ≠ p because p ∤ m, so Theorem A applies to each. The operators T_{ℓᵢ^{eᵢ}} commute and are self-adjoint, so they are simultaneously diagonalizable on W; by T_m = ∏T_{ℓᵢ^{eᵢ}} (4.3) the eigenvalues of T_m have absolute value ≤ ∏(eᵢ+1)ℓᵢ^{eᵢ/2} = τ(m)√m. ∎ [LEAN: `SectionA4l.reduction`.]

---

## 6. Theorem A: proof via supersingular isogeny graphs in characteristic 2

Sources: Voight, *Quaternion Algebras* (V); Sutherland, MIT 18.783 notes (S); Codogni–Lido, JNT 286 (2026) 131–184 (CL); page numbers as printed.

**6.1 The endomorphism ring [EXT + NEW].** Let E be supersingular over F̄₂, i.e. E[2](F̄₂) = 0 (V Prop 42.1.7). By Deuring, End(E) =: O′ is a maximal order in a quaternion algebra B′ ramified exactly at {2, ∞} (V 42.1.6–42.1.9). Quaternion algebras over ℚ are classified by their ramification set (V Thm 14.6.1), and Ram((−1,−1)_ℚ) = {2,∞} (V §14.3), so B′ ≅ B := (−1,−1)_ℚ ⊃ 𝓗, and we place O′ and 𝓗 in the same algebra.

*Claim N1: O′ ≅ 𝓗.* Let I be the additive span of O′𝓗. It is a full lattice, a right 𝓗-ideal, and left O′-stable. Clearing denominators and using that right ideals of 𝓗 are principal, I = b𝓗 for some b ∈ B^×. The left order of b𝓗 is b𝓗b⁻¹ and contains O′; by maximality O′ = b𝓗b⁻¹. So a ↦ bab⁻¹ is a ring isomorphism ι: 𝓗 → End(E) preserving reduced norm and trace.

*Claim N2: unique curve.* By N1, |Aut(E)| = |𝓗^×| = 24 for every supersingular E over F̄₂. The Eichler mass formula Σ_E 1/|Aut E| = (p−1)/24 (V Cor 42.3.7, (42.3.9)) at p = 2 is 1/24, so there is exactly one supersingular curve E₀ (j = 0).

**6.2 Torsion and the determinant [EXT + NEW].** Fix an odd prime r. [r] is separable and E₀[r] ≅ (ℤ/r)². Fix φ₀: (ℤ/r)² ≅ E₀[r]. For a ∈ 𝓗, deg ι(a) = nrd(a) (the dual isogeny is conjugation, V 42.1.3–4). An endomorphism killing E₀[r] is divisible by [r] (S Thm 5.11 on uniqueness of separable quotients, plus an elementary Galois-theoretic argument for the factoring through [r], recorded in the v10 addendum, **unrefereed**), so End(E₀) → End(E₀[r]) = M₂(F_r) has kernel r·End(E₀); both sides of 𝓗/r𝓗 → M₂(F_r) have r⁴ elements, giving a ring isomorphism ρ_geom: 𝓗/r𝓗 ≅ M₂(F_r). Moreover det ρ_geom(a) = nrd(a) mod r (the characteristic polynomial of a non-scalar matrix equals its minimal polynomial x² − tr(a)x + nrd(a); scalars c satisfy nrd = c² mod r). The Weil pairing is bilinear and alternating (S L23 Thm 23.29), so w(φ₀g) = e₀^{det g} for g ∈ GL₂(F_r), where e₀ = w(φ₀) is a primitive r-th root of unity.

**6.3 The graph G = G(2, ℓ, H), N = r, H = scalars [CL Defs 1.1–1.3, pp. 133–134].** Here p_CL = 2, N = r is an odd prime, ℓ is an odd prime with ℓ ≠ r (so p_CL, ℓ are distinct primes not dividing N, the only hypotheses of Def 1.3; Theorem 1.6 allows any subgroup H). A level-H structure on E is φ: (ℤ/r)² ≅ E[r] modulo scalars; a morphism (E₁,φ₁) → (E₂,φ₂) is an isogeny α with α∘φ₁ = φ₂∘h for some h ∈ H (p. 133–134). Vertices are isomorphism classes of (E, φ) with E supersingular over F̄₂; edges are degree-ℓ morphisms modulo postcomposition by Aut(E₂,φ₂).

*Vertices.* By N2 every vertex is (E₀, φ₀g) with g ∈ PGL₂(F_r); Aut(E₀) acts through Γ_geom := image of ι(𝓗^×) in PGL₂(F_r) via u·φ₀g = φ₀(A_u g), A_u = ρ_geom(ι⁻¹u). The kernel of 𝓗^× → PGL₂(F_r) is {±1} [LEAN: EDc10], so |Γ_geom| = 12 and (E₀,φ₀g) ≅ (E₀,φ₀g′) iff g′ ∈ Γ_geom g. Hence vertices ↔ Γ_geom∖PGL₂(F_r), and Aut(E₀,φ₀g) = {±1} at every vertex (−1 ∈ H = scalars, and no other automorphism has scalar action).

*Edges.* Let ℓ be odd and a ∈ 𝓗 with nrd a = ℓ. Then ι(a) has odd degree, hence is separable, with cyclic kernel of order ℓ. For each of the ℓ+1 subgroups C ⊂ E₀[ℓ], E₀/C is supersingular (the dual of the quotient map has odd-degree kernel and so embeds E′[2] ↪ E₀[2] = 0), hence ≅ E₀ by N2; a lift λα_C = ι(a_C) exists, and exactly 24 elements of S_ℓ = {a ∈ 𝓗 : nrd a = ℓ} have kernel C (they differ by Aut(E₀), which acts freely). So |S_ℓ| = 24(ℓ+1) [LEAN: EDc10]. A morphism (E₀,φ₀g) → (E₀,φ₀g′) of degree ℓ with kernel C exists iff g′ ∈ Γ_geom ρ_geom(a_C)g, and distinct C give distinct edges (modulo ±1). Therefore the out-edge operator on functions F on the vertex set is

  (A^out F)(Γ_geom g) = (1/24) Σ_{a∈S_ℓ} F(Γ_geom ρ_geom(a) g).  (6.4)

**6.4 Splitting.** Lean's operator (4.2) is defined from a splitting ρ_(xs,ys) with xs²+ys² = −1. Both ρ_(xs,ys) and ρ_geom are ring isomorphisms 𝓗/r𝓗 → M₂(F_r), so by Skolem–Noether ρ_geom = cρc⁻¹ for some c ∈ GL₂(F_r); define Φ: Y_ρ → V by Φ(Γ_ρ g) = Γ_geom·cg, where Γ_geom = ρ_geom(𝓗^×) = cΓ_ρc⁻¹. *Checks.* (1) Well defined and bijective: for γ ∈ Γ_ρ, Γ_geom·c·γg = cΓ_ρc⁻¹cγg = cΓ_ρg = Γ_geom·cg, and the inverse is Γ_geom x ↦ Γ_ρ c⁻¹x. (2) **Counting inner product:** Φ is a bijection of finite sets and both sides carry counting measure, so F ↦ F∘Φ is unitary C[V] → C[Y_ρ]. (3) **Constant function:** 1∘Φ = 1. (4) **Intertwining:** Φ(Γ_ρρ(a)g) = Γ_geom·cρ(a)g = Γ_geom·ρ_geom(a)·cg, so (A^out F)∘Φ = T_ℓ^{(ρ)}(F∘Φ) by (6.4) and (4.2). (5) **Determinant character:** define χ_geom(Γ_geom x) = (det x / r) (well defined: units have det ≡ nrd = 1). Then χ_geom(Φ(Γ_ρg)) = (det(cg)/r) = (det c / r)·χ_ρ(Γ_ρg), so F ↦ F∘Φ carries χ_geom to ε·χ_ρ with ε = (det c / r) = ±1 — **not necessarily to χ_ρ itself, but to ±χ_ρ**. Consequently it preserves the line ℂχ, the subspace W = {1,χ}^⊥, and the two χ-level sets (possibly interchanging them when ε = −1); this is all that the identification ⊕ker(w_{i,*}) = {1,χ}^⊥ of §6.6 uses (that identification is stated in terms of the level sets of the Weil invariant, i.e. of χ up to sign). [LEAN: `EDc7`, `EDc8.rpeigenAt_transport` for independence of the choice of (xs, ys); the five checks above are the classical statement of that transport.] Hence T_ℓ^{(ρ)} ≅ A^out on W.

**6.5 Weights and symmetry [CL (2.2.1), Prop 2.2.2, pp. 147–148].** CL define the Hermitian form H(e_i,e_j) = δ_ij a_i with a_i = |Aut(E_i,φ_i)|. By 6.3 all a_i = 2, so H is a multiple of the standard form. Prop 2.2.2 gives A* = ⟨ℓ⁻¹⟩A where ⟨d⟩ sends φ to dφ; since ℓ·Id ∈ H the diamond operator is trivial on vertices, so A = A*. With equal weights, adjoint = transpose, so **the adjacency matrix is symmetric**, and the orientation (in-edges versus out-edges) is immaterial: A = Aᵀ = A^out as matrices. (This is independent of Lean's `Tl_symm`, which gives the same conclusion via (4.2).)

**6.6 Weil fibres [CL Def 1.5, Prop 2.3.2, Rem 2.3.6, Prop 2.3.7, pp. 135, 149–151].** The Weil invariant of (E₀,φ₀g) is e₀^{det g} in R_H = μ_r^×/det(H). For H = scalars, det(H) = squares, so |R_H| = 2 and the fibre of a vertex is determined by the Legendre symbol (det g / r) = χ_r. By 6.2, an edge multiplies det g by ℓ, so it maps a vertex of class ε to class ε·(ℓ/r) (consistent with CL Prop 2.3.2: w ↦ w^ℓ). Cases:
- (ℓ/r) = 1: ℓ acts trivially on R_H; k = order of ℓ in (ℤ/r)^×/det H = 1, n = φ(r)/(k|det H|) = 2; two components, the two χ-level sets.
- (ℓ/r) = −1: k = 2, n = 1; one component containing both fibres.
- r = 3: |Y₃| = 2 and W = 0; Theorem A is vacuous.
By Remark 2.3.6, ker(w_{i,*}) = ⊕_{ξ∈C_i}{x ∈ ℚV_ξ : Σx_v = 0}. Taking all components, ⊕_i ker(w_{i,*}) = {f : Σ_{χ=+1} f = Σ_{χ=−1} f = 0} = {1,χ_r}^⊥ = W. (If S₊, S₋ are the two fibre sums then S₊ + S₋ = ⟨1,f⟩ and S₊ − S₋ = ⟨χ,f⟩, so both vanish iff f ⟂ 1, χ.)

**6.7 Applying Codogni–Lido [EXT].** CL Theorem 2.3.8 (= Theorem 4.18, p. 151 and p. 165): for G = G(p,ℓ,H) as in Def 1.3 and every component G_i, the eigenvalues of A_i restricted to ker(w_{i,*}) ⊗ ℂ have absolute value strictly less than 2√ℓ. Now let f be as in Theorem A. By 6.6, f ∈ W = ⊕ker(w_{i,*}) ⊗ ℂ; by 6.4–6.5, T_ℓ f = μf means A f = μ f with A symmetric, so μ is an eigenvalue of A on W and |μ| < 2√ℓ. This proves Theorem A. ∎ (No use is made of the exceptional eigenvalues (ℓ+1)ζ of Theorem 1.6, of k, k′ or of multiplicity-one statements: this replaces the exceptional-eigenvector argument of v11 §5.6.)

**6.8 What CL's proof uses (audit of char-2 applicability).** Chain: Katz–Mazur moduli M_{H_p} with Borel/Frobenius-kernel structure at p, nodal at supersingular points, coarse spaces commuting with base change (CL §3, pp. 154–156; [21]=Katz–Mazur Ch. V Thm 1.6, Prop 1.10, Thm 1.16, Cor 6.10); Hecke operator T_ℓ = quot_ℓ,* pr_ℓ* (Def 3.6); Eichler–Shimura T_ℓ = Frob + ⟨ℓ⟩Ver on Pic⁰(M_{K,F_ℓ}) (Thm 3.7, pp. 156–157) and Deligne's bound (Thm 3.8, p. 157); the torus T of the nodal Jacobian and its characters ≅ ker(w_*) ⊗ ℚ ((4.2)–(4.5), pp. 158–159, Prop 4.12); the graph–Hecke dictionary (Thm 4.6, pp. 159–161: T_ℓ on T^∨ corresponds to A* on ker(w_{i,*}); proof by Prop A.7, pp. 179–180, over any algebraically closed field); Néron-model exactness (Lemma 4.13, pp. 162–163); comparison with étale cohomology at ℓ′ ∤ pℓN (Lemmas 4.14–4.15, Thm 4.17, pp. 163–164); strictness by the Hasse-type argument (Thm 4.18, p. 165). Findings relevant to p_CL = 2: (i) Def 1.3 and Thm 1.6 impose no restriction on p beyond p ≠ ℓ, p ∤ N; Prop 1.12 and Rem 1.16 treat p = 2 explicitly; (ii) the only p-dependent hypothesis in Thm 4.6 is the use of a full level-3N rigidification to define orders of ramification (p. 160), requiring p ∤ 3N, true for p = 2 and N = r odd (it would fail at p = 3, which is irrelevant here); (iii) Remark 4.10 (pp. 161–162) concerns an optional construction on the stack with p ≥ 5 and is not used in the proof of Theorem 1.6; (iv) the special argument for ℓ = 2 in Thm 4.18 concerns the Hecke prime ℓ (reduction at ℓ), not the characteristic p_CL, so it does not occur for ℓ odd; (v) all automorphism groups Aut(E₀,φ,C) occurring for our H are contained in {±1}, which acts trivially on the coarse space, so no wild ramification enters the orders of vanishing in (4.8), and the −1 bookkeeping is identical in numerator and denominator because −Id ∈ H. Items (ii)–(v) are *our reading*; the Katz–Mazur statements are imported (§12).

---

## 7. Dictionary with the Lean development

| Mathematics | Lean (DM3-lab, euler/lean/EulerLean) |
|---|---|
| Γ_p = ρ_p(𝓗^×), \|Γ_p\| = 12 | `SectionA3b.Gam := (SectionA3a2.rho …).range`, `card_Gam = 12` |
| Y_p = Γ_p∖G_p | `abbrev SectionA3b.Yp := Quotient (QuotientGroup.rightRel (Gam …))` (right cosets Γg) |
| reduction of a quaternion | `SectionA4e.rhoT`, with `rhoT_mul`; `SectionA4b.aH` on `Hm n` |
| Q_n = norm-n Hurwitz quaternions | `Section75a.Hn n = {x \| QH x ∧ Quaternion.normSq x = n}` (all of them, not mod units) |
| (1/24)Σ_{α∈Q_n} f(Γρ(α)g), left multiplication | `SectionA4e.U_mk`: `U n f (Γg) = ∑ x ∈ Hn_finite n, f (Γ (rhoT x * g))`; `SectionA4g.Tn n hn f := U n hn f / 24` |
| well-definedness | `SectionA4a.TY_mk` + `SectionA4b.aH_stable` (right multiplication by units, δ = 1) |
| self-adjointness | `SectionA4b.Tm_adjoint` (conjugation `starEquiv`) |
| Hecke relations (4.3) | `SectionA4g.Tn_rel`, `Tn_mult` |
| inner product, 1, χ_p | `EY := EuclideanSpace ℂ Yp` (counting inner product), `oneY`, `chiE` |
| T_ℓ on EY | `StageA4o.Tl := if h : Adm p n then Tn n h.2 …`, `Adm p n := Odd n ∧ ¬ p ∣ n` |
| Lemma S from the prime bound | `SectionA4l.reduction`, `SectionA4n.pointwise_Yp` |

**The Lean hypothesis (EDd6.lean, verbatim shape).** `RPEigenAll` : for every prime p with p % 4 = 3 and 3 < p, h2 : (2 : ZMod p) ≠ 0, xs ys with xs² + ys² = −1, every prime ℓ with `Adm p ℓ`, every real μ and every nonzero f ∈ EY with ⟨oneY,f⟩ = 0, ⟨chiE,f⟩ = 0 and `Tl ℓ f = μ • f`: |μ| ≤ 2√ℓ.
**Compatibility.** Theorem A covers every odd prime r and odd prime ℓ ≠ r; the Lean statement is the specialization r = p ≡ 3 mod 4, p > 3, ℓ with `Adm p ℓ` (odd, ¬ p ∣ ℓ, hence ℓ ≠ p). f ⟂ oneY, chiE means f ∈ W; `Tl ℓ f = μ f` is T_ℓ f = μ f by the table; the splitting (xs, ys) is immaterial by 6.4; the conclusion |μ| ≤ 2√ℓ is implied by |μ| < 2√ℓ. **RPEigenAll is therefore derived classically from CL Theorem 2.3.8 under §6; it is not proved in Lean.** `EDd6.hprime_of_rpeigenAll` converts it, by symmetry of Tl and invariance of W, into `EDb8.HPrime` (operator-norm bound 2√ℓ for all admissible ℓ).

---

## 8. The analytic range n ≥ 64⁴

Throughout n = 2m is reduced, X = n^{1/4}, P = 2X, and n ≥ 64⁴, i.e. X ≥ 64. All numeric facts below were recomputed in exact rational arithmetic [REPRO].

**8.1 Lattice count.** N_mix(t) := #{(x,y) ∈ ℤ² : x+y odd, x²+y² ≤ t} ≤ 2(t+1). *Proof.* The quarter-turn orbits have 4 elements, each with a unique representative x > 0, y ≥ 0. Put x+y = 2u+1, x−y = 2v+1 (u ≥ 0, −u ≤ v ≤ u) and L = u²+u+v+1; for fixed u, L runs over distinct values u²+1,…,(u+1)². Also (x²+y²+1)/2 = L + v² ≥ L. So at most ⌊(t+1)/2⌋ labels occur; multiply by 4. ∎ [REPRO: verified for 0 ≤ t < 400.]

**8.2 Large primes.** Let M(n) = max_{1≤u≤n} ∏_{q^e∥u, q≡1(4)} (e+1); then r₂(u) ≤ 4M(n) for 1 ≤ u ≤ n. For p ∈ P₃, p > P: if p | x₁,x₂, then (x₁,x₂) = p(u,v) with (u,v) of opposite parity, u²+v² ≤ n/p², at most N_mix(n/p²) ≤ 2(n/p²+1) choices; (x₃,x₄) has positive norm ≤ n, at most 4M(n) choices. Doing the same for the other pair: b_p(n) ≤ 16M(n)(n/p²+1). Since R(n) = 24σ(m) ≥ 12n,

  (1/R) Σ_{p>P} b_p ≤ (4M(n)/3) [ Σ_{p∈P₃, p>P} p⁻² + #{p∈P₃ : P < p ≤ √n}/n ].  (8.3)

**8.3 Prime counting in progressions.** Every prime > 3 in P₃ lies in one of the eight classes S = {7,11,19,23,31,43,47,59} mod 60. Let A(t) count integers ≤ t in these classes; one period shows −14/15 ≤ A(t) − 2t/15 ≤ 14/15. Hence
 (5.2) #{p ∈ P₃ : 3 < p ≤ t} ≤ 2t/15 + 1;
 (5.3) for P ≥ 3: Σ_{p∈P₃, p>P} p⁻² ≤ 2/(15P) + 2/P² (partial summation: Σ_{k>P, k∈S} k⁻² = ∫_P^∞ 2(A(t)−A(P))t⁻³dt with A(t) − A(P) ≤ 2(t−P)/15 + 2);
 (5.4) 2Σ_{p∈P₃} 1/(p(p−1)) < 21/50: the terms for p ∈ {3,7,11,19,23,31,43,47,59} plus, for p > 60, p/(p−1) ≤ 60/59 and (5.3) with P = 60. [REPRO: the bound evaluates to 0.41935… < 0.42; the true sum is 0.41707….]

**8.4 Divisor-function bounds.** Claims: (a) c(m) := τ(m)m/(σ(m)m^{1/5}) ≤ 23/10 for all m ≥ 1 whose prime factors lie in P₃; (b) M(n)/n^{1/5} ≤ 11/5 for all n ≥ 1, where M(n) = max_{u≤n} ∏_{q^e∥u, q≡1(4)}(e+1).

*Terminology.* For a prime p and e ≥ 0 define (all quantities are for the single prime power p^e):
 • the **exact local factor** f_p(e) = (e+1)p^e / (σ(p^e)·p^{e/5}), σ(p^e) = (p^{e+1}−1)/(p−1); f_p(0) = 1;
 • the **majorant** g_p(e) = (p/(p+1))(e+1)/p^{e/5} for e ≥ 1, and g_p(0) = 1. Since σ(p^e) ≥ p^e + p^{e−1} = p^e(p+1)/p for e ≥ 1, f_p(e) ≤ g_p(e) for all e;
 • for q ≡ 1 mod 4, the factor h_q(e) = (e+1)/q^{e/5} (h_q(0) = 1).
Then c(m) = ∏_{p^e∥m} f_p(e) ≤ ∏ g_p(e), and M(n)/n^{1/5} ≤ ∏_{q} max_e h_q(e) over q ≡ 1 mod 4, because ∏q^{e/5} ≤ u^{1/5} ≤ n^{1/5}. **Fifth powers** are taken because they are rational: f_p(e)⁵, g_p(e)⁵, h_q(e)⁵. A bound for a **fifth power** (a number B with c(m)⁵ ≤ B) gives the bound c(m) ≤ B^{1/5} on the **fifth root**.

*Consecutive-term ratios.* Fix p ≥ 3. (1) g_p(e+1)/g_p(e) = (e+2)/((e+1)p^{1/5}) for e ≥ 1, which is non-increasing in e. So g_p increases while (e+2)⁵ ≥ p(e+1)⁵ and decreases afterwards; let e*(p) ≥ 1 be the least e with (e+2)⁵ < p(e+1)⁵; then g_p(e) ≤ g_p(e*) for all e ≥ 1, the **infinite tail e > e* is decreasing and tends to 0**, and the maximum over all e ≥ 0 is max(1, g_p(e*)). (2) For the exact factor, f_p(e+1)/f_p(e) = [(e+2)/((e+1)p^{1/5})]·[p(p^{e+1}−1)/(p^{e+2}−1)], and the second bracket is < 1 (since p^{e+2}−1 > p^{e+2}−p). Hence f_p(e+1) < f_p(e) for every e ≥ e*(p) (the first bracket is already < 1), so sup_e f_p(e) = max_{0≤e≤e*(p)} f_p(e): a **finite** check, including e = 0. (3) For q ≡ 1 mod 4: h_q(e+1)/h_q(e) = (e+2)/((e+1)q^{1/5}) for e ≥ 0 (note h_q(1)/h_q(0) = 2/q^{1/5}); same structure, with the first decreasing step at e*(q) = least e ≥ 0 with (e+2)⁵ < q(e+1)⁵.

*Large primes.* If p ≥ 32, p^{1/5} ≥ 2 > 3/2 ≥ (e+2)/(e+1) for all e ≥ 1, so g_p and f_p are decreasing from e = 1 on, and g_p(1) = 2p/((p+1)p^{1/5}) < 1; hence f_p(e) ≤ g_p(e) ≤ 1 = f_p(0) for all e ≥ 0: these primes never help. Likewise for q ≥ 32: h_q(1) = 2/q^{1/5} ≤ 1 and h_q is decreasing from e = 0 on, so h_q ≤ 1. (Only primes < 32 matter.)

*The table (primes < 32).* Thresholds e*(p) for p ∈ P₃: 3 → 4, 7 → 2, 11 → 1, 19 → 1, 23 → 1, 31 → 1 (for 31, g_31(1) = (31/32)·2/31^{1/5} ≈ 0.975 < 1, so the maximum over e ≥ 0 is the absent prime, e = 0). Majorant maxima (fifth powers): g_3(4)⁵ = ((3/4)·5)⁵/3⁴ = 9375/1024; g_7(2)⁵ = ((7/8)·3)⁵/7² = 83349/32768; g_11(1)⁵ = ((11/12)·2)⁵/11 = 14641/7776; g_19(1)⁵ = ((19/20)·2)⁵/19 = 130321/100000; g_23(1)⁵ = ((23/24)·2)⁵/23 = 279841/248832; and 1 for p = 31. **Their product is exactly 183143120027364343/2849934139195392 ≈ 64.262 [REPRO]; this is the bound B₁ for C₁⁵ used in the proof, and B₁^{1/5} ≈ 2.2993 < 23/10** (the margin is small: (23/10)⁵ ≈ 64.363). For q ≡ 1 mod 4, q < 32: thresholds e*(q) = 2, 1, 1, 1 for q = 5, 13, 17, 29, with h_q(e*)⁵ = 3⁵/5² = 243/25, 2⁵/13, 2⁵/17, 2⁵/29; their product is exactly 7962624/160225 ≈ 49.697 [REPRO], whose fifth root ≈ 2.184 < 11/5. (b) follows.

*The other number (≈ 34.386).* Using the exact factor f_p instead of g_p: sup_e f_p(e) is attained (by (2)) at e = 3, 1, 1, 1, 1, 0 for p = 3, 7, 11, 19, 23, 31 with f_p⁵ ≈ 5.3144, 2.3447, 1.8828, 1.3032, 1.1246, 1; their **product of fifth-power maxima** is 11538016561723953609/335544320000000000 ≈ 34.386 [REPRO, exact rational arithmetic], whose fifth root ≈ 2.029 is the exact value of C₁ = sup c(m) (every prime ≥ 32 contributes at most 1 and the supremum is attained with those primes absent). It is not a local maximum of any single prime; it is the product over the six primes of the maxima of the exact factors, and it is **not used in the proof**: the proof uses only B₁ ≥ C₁⁵ and C₁ ≤ B₁^{1/5} < 23/10. ∎

**8.5 Assembly.** Primes p ≤ P: by Prop P and (5.2), (5.4), 
 (1/R)Σ_{p≤P} b_p ≤ 21/50 + (τ√m/(3σ))(2P/15 + 1) ≤ 21/50 + (23/30)2^{3/10}X^{−1/5}(4/15 + 1/X),
using τ√m/σ ≤ (23/10)m^{−3/10} and m = n/2 = X⁴/2. Primes p > P: by (8.3), 8.4(b) and (5.3), (5.2) at t = √n = X²:
 (1/R)Σ_{p>P} b_p ≤ (44/15)X^{−1/5}(1/15 + 19/(30X) + 1/X³).
For X ≥ 64: 2^{3/10} < 5/4 (8 < (5/4)¹⁰), X^{−1/5} ≤ 4/9 ((4/9)⁵ > 1/64), X⁻¹ ≤ 1/64. Hence
 (1/R) Σ_p b_p ≤ 21/50 + (23/30)(5/4)(4/9)(4/15 + 1/64) + (44/15)(4/9)(1/15 + 19/(30·64) + 1/64³) = 21235493/33177600 ≈ 0.640055 < 2/3. [REPRO: exact rational evaluation reproduces 21,235,493/33,177,600 and the inequality.]
This is (3.4). **Proposition 8.6.** Every reduced n = 2m ≥ 64⁴ lies in A + A, *given Theorem A.* ∎ [LEAN: `Section63b.final_arith`, `Section64`; this step is conditional only through Proposition P.]

---

## 9. The finite range n < 64⁴: method, provenance, reproducibility

**9.1 Statement.** Every n ≡ 2 (mod 4) with 2 ≤ n < 2²⁴ is a sum a + b, a, b ∈ A, with min(a,b) ≤ 313. (All n ≡ 2 mod 4 below 64⁴ = 2²⁴ have this form, so the reduction to reduced n is not needed in this range.)

**9.2 Certificate (HHKK §7) [PRE].** Put H = 2²² − 1 and, for 0 ≤ j ≤ H, ε_j = 1 iff no prime p ∈ P₃ with p ≤ 4096 divides 4j+1. *Lemma.* ε_j = 1 iff 4j+1 ∈ A. *Proof.* 4j+1 ≤ 2²⁴ − 3 < 4096². Let w = 4j+1 ≡ 1 (mod 4) and write w = ∏ qᵢ (primes with multiplicity). Each prime factor is odd, so ≡ 1 or 3 mod 4, and w ≡ 1 mod 4 forces the **total number, counted with multiplicity, of prime factors ≡ 3 mod 4 to be even** (individual primes need not occur an even number of times: 21 = 3·7 ≡ 1 mod 4, each of 3 and 7 occurs once — a regression counterexample to the wording used in v12). Hence if w has any prime factor ≡ 3 mod 4, it has at least two (possibly equal) q₁, q₂ ≡ 3 mod 4 with q₁q₂ | w, so min(q₁,q₂) ≤ √w < 4096; conversely a prime p ≤ 4096, p ∈ P₃, dividing 4j+1 shows 4j+1 ∉ A. ∎ Let J = {0 ≤ i ≤ 78 : ε_i = 1} (43 values, summands 4i+1 ∈ {1,5,13,…,313}). For each k ∈ [0,H], some i ∈ J with i ≤ k has ε_{k−i} = 1; then 4k+2 = (4i+1) + (4(k−i)+1) ∈ A + A.

**9.3 Independent reproduction [REPRO] (this session).** A fresh implementation (numpy sieve over the 287 primes p ≡ 3 mod 4, 3 ≤ p ≤ 4096) gives: 287 primes; 1,344,661 retained indices; 43 summands in J; and the numbers U(a) of unrepresented indices after admitting first summands ≤ a: U(1) = 2,849,643; U(13) = 1,261,334; U(29) = 364,708; U(61) = 71,867; U(101) = 6,561; U(149) = 756; U(193) = 57; U(205) = 23; U(229) = 8; U(277) = 2; U(289) = 1; U(313) = 0 — all equal to HHKK's Table 1. A random sample of 3,000 indices was cross-checked against full integer factorization (sympy). **This is a computation in Python, not a Lean proof, and it was done by the same agent that wrote this manuscript.**

**9.4 Our own certificate [LEAN].** `EDcert.euler_finite_k`: for n ≡ 2 mod 4, n < 64⁴, ∃ a b, EulerGood a ∧ EulerGood b ∧ a + b = n, by `decide +kernel` over 256 chunks of width 65,536 with 43 candidates `candCert` (each good number ≤ 313 given by a coprime sum-of-two-squares witness, `EDcert.good_of_sq_add_sq`), soundness `EDcert.chunk_sound`. CI receipts (run 46304593941 per project notes) list standard axioms only. An independent Python count (`finite_check.py`) reports 0 uncovered of 4,194,304. **The HHKK computation and ours are separate artifacts and must be reported separately.**

**9.5 Reproducibility requirements for a referee.** (i) Rerun the sieve of 9.3 (≈10 s) and compare Table 1. (ii) Rebuild `EDcert` with the pinned toolchain (Lean 4.32.0, Mathlib 81a5d257…) and read `#print axioms` for `euler_finite_k`. (iii) Check that `decide +kernel` (not `native_decide`) is used (the original `EDb9.euler_1747_of_hprime` still lists a native_decide axiom; the `_k` variants do not).

---

## 10. Assembly and the formal chain

**Derivation.** Theorem A ⇒ (§5) Lemma S ⇒ (§4) Proposition P ⇒ (§8) inequality (3.4) for reduced n ≥ 64⁴ ⇒ (§3) n ∈ A + A; reduced n < 64⁴: §9; arbitrary n ≡ 2 mod 4: Lemma 2.2. **Theorem E follows.**

**Lean chain (conditional on RPEigenAll).** `EDd6.hprime_of_rpeigenAll → EDb8.H31gt3_of_hprime → Section83.h31ndvd_of → EDcert.euler_1747_of_H31gt3_k` (and `EDd6.euler_1747_of_rpeigenAll` via `EDb9k.euler_1747_of_hprime_k`). [Reported kernel-verified: these declarations, with standard axioms (propext, Classical.choice, Quot.sound) per the CI receipts recorded in project notes — CI run 46304593941 for the chain named there; receipts not re-read and nothing recompiled in this session.] **Exactly what this does and does not cover.** Covered: the named declarations, as Lean statements, together with the declarations they import. The finite range is `EDcert.euler_finite_k` (§9.4). Other Lean counterparts named in this manuscript (`Section63b.final_arith`, `Section64.large_primes`, `StageA4o.pointwise_Kp`, `SectionA4l.reduction`, `Tn_rel`, `Tn_mult`, `Tm_adjoint`, `Tl_symm`, `bp3`, `EDc10`) are recorded in the project notes as kernel-checked, but **this manuscript does not assert their receipts and does not claim that a checked declaration verifies the corresponding prose argument sentence by sentence**; the prose arguments of §§2–5, 8, 9 are hand arguments. **Not kernel-verified:** the classical spectral bridge of §6 (hand derivation), the classical-to-Lean correspondence of §§6.4 and 7 (definition-level hand audit), and Theorem A (and therefore Deligne's input via Codogni–Lido). `RPEigenAll` is a hypothesis of the Lean chain, not a theorem.

---

## 11. Dependency ledger

| ID | Input | Used for | Hypotheses checked | Read? | Status |
|---|---|---|---|---|---|
| D1 | Jacobi four-square theorem | §3.1 | trivial | not re-read; recomputed for 5 values | textbook |
| D2 | Voight 42.1.3–4, 42.1.6–42.1.9 | §6.1–6.2 (dual = conjugate, deg = nrd, End maximal order, ramification {2,∞}) | supersingular over F̄₂ | read | EXT |
| D3 | Voight 14.6.1, §14.3 | B′ ≅ (−1,−1) | — | read | EXT |
| D4 | Voight Cor 42.3.7, (42.3.9) (mass formula) | uniqueness of E₀ | p = 2 | read | EXT |
| D5 | Sutherland 18.783 L23 Thm 23.29 (Weil pairing) | w(φ₀g) = e₀^{det g} | — | read | EXT |
| D6 | Sutherland L5 Thm 5.11 + elementary factoring argument (v10 addendum) | ker(End → End(E[r])) = r·End | r odd | S read; addendum unrefereed | EXT + HAND |
| D7 | Hurwitz order is right-Euclidean, 24 units | N1, §4 | — | reported checked in Lean (Section71b–73d) | LEAN |
| D8 | ker(𝓗^× → PGL₂(F_r)) = {±1}, \|S_ℓ\| = 24(ℓ+1) | §6.3 | — | reported checked in Lean (EDc10) | LEAN |
| D9 | Skolem–Noether | §6.4 | M₂(F_r) | textbook | EXT |
| D10 | **CL Theorem 2.3.8 (=4.18), Rem 2.3.6, Prop 2.3.7, Prop 2.2.2, Def 1.1/1.3/1.5, Rem 1.16** | principal spectral input | p_CL = 2, N = r odd prime, ℓ odd ≠ r, H scalars (checked, §6.8) | statements and proofs of Thm 4.6/4.17/4.18, Lemmas 4.13–4.15, App. A read (30 Nov 2026) | EXT (published JNT 286 (2026) 131–184, doi 10.1016/j.jnt.2026.02.006) |
| D11 | **Deligne, La conjecture de Weil I** (through CL Thm 3.8) | Weil bound on Pic⁰(M_{K,F_ℓ}) | — | not read | **EXT, imported; Route B depends on it** |
| D12 | Katz–Mazur, *Arithmetic moduli of elliptic curves* (Ch. V Thm 1.6, Prop 1.10, Thm 1.16/Var 1.18, Cor 6.10, Prop 6.7, Thm 6.9; full-level rigidity) | moduli curves, nodal fibre, base change, rigidification | via CL's citations | **not read** | EXT, imported |
| D13 | Eichler–Shimura relation | CL Thm 3.7 (proved there) | ℓ ∤ level 2r | read in CL | EXT |
| D14 | Néron-model exactness (Bosch–Lütkebohmert–Raynaud), proper smooth base change, comparison theorem (Milne) | CL Lemma 4.13–4.17 | via CL | not read | EXT, imported via CL |
| D15 | HHKK §§2–7 | architecture of §§3–4, 8, 9 | each step re-derived here | read in full | PRE (unrefereed) |
| D16 | Euler's letter 115; Dietmann–Elsholtz; Greaves | history only | — | **not read** | not used in the proof |
| — | Jacquet–Langlands; Page–Wesolowski; Silverman III.4.11, III.8.1–8.2, V.3.1 | not used by this route | — | not read | **redundant** (superseded by D2, D5, D6 and CL's own Prop 2.3.2) |

---

## 12. Limitations (explicitly part of the status)

1. **Not refereed.** The derivation was audited by the model that wrote it and by a second internal reader, never by an independent mathematician.
2. **The Hurwitz identification is not re-derived in this version.** §6.1–6.5 (N1–N4) were audited for consistency against CL's definitions (Defs 1.1–1.3, Rem 1.16, Prop 2.2.2, Rem 2.3.6) and numerically against the finite model (project `hecke.py`: r ∈ {5,7,11,13,19,23}, ℓ ∈ {3,…,17}; an independent rerun this session for r ∈ {3,7,11,19,23}, composite m up to 33), but their proofs are the v10 text, not a new derivation. Numerical agreement tests instances of the conclusion, not the proof.
3. **Katz–Mazur is imported through CL and not opened.** The reading of CL's proof for characteristic 2 (§6.8 (ii)–(v)) is ours; a specialist should confirm it.
4. **Local-degree bookkeeping.** The formula for ord(quot_ℓ) in CL (4.8) was checked for internal consistency (the ±1 factors cancel because −Id ∈ H), not derived independently.
5. **The v10 addendum for D6 is unrefereed**, as is the elementary factoring-through-[r] argument.
6. **Deligne's theorem is imported through CL.** Nothing here is independent of it. An Axiom-Math Lean development claims a formalization of Ramanujan–Petersson; it has not been audited here, and Batch 2 (its CI replay) is on hold.
7. **Lean statements** are as recorded in project notes and CI summaries; this session did not recompile them (no Lean toolchain run on the Euler branch). The finite certificate of §9.3 is a Python computation by the author-model.
8. **HHKK is unrefereed** and its provenance statement says an AI system generated the argument; we use its architecture only after re-deriving each step.
9. **Euler's letter, Dietmann–Elsholtz and Greaves are unread**; §1's history is second-hand.
10. **Page numbers** for CL refer to the published JNT pagination as read from the journal PDF; arXiv numbering differs.
11. v13 corrections M1–M7 (Euclidean property, half-integral coordinates, multiplicity-parity wording, Hecke admissibility and the ideal-uniqueness lemma, local maxima, narrowed Lean claims, splitting transport) are local repairs that did not change the structure of the argument; they were found by a referee reading v12 and may not be exhaustive.
12. CL's Remark 1.16 identifies the curve with "integral Hermite quaternions Z[i,j,k]" inside the order; the identification of the order with the Hurwitz order is **our** N1, not CL's statement.

---

## 13. Bibliography
[CL] G. Codogni, G. M. Lido, *Spectral theory of isogeny graphs*, J. Number Theory 286 (2026) 131–184, doi:10.1016/j.jnt.2026.02.006.
[HHKK] W. Howe, G. Huffman, J. Kohlmeyer, L. Kruer, *Euler's 1747 conjecture on sums of integers with restricted prime factors*, hexagon:2611.00370v1 (12 Nov 2026; unrefereed).
[V] J. Voight, *Quaternion Algebras*, GTM 288. [S] A. Sutherland, MIT 18.783 lecture notes. [KM] N. Katz, B. Mazur, *Arithmetic Moduli of Elliptic Curves*. [D] P. Deligne, La conjecture de Weil I, Publ. IHES 43 (1974). [DE] R. Dietmann, C. Elsholtz, Banach Center Publ. 118 (2019) 177–179. [E] L. Euler to C. Goldbach, 6 May 1747, Letter 115, Opera Omnia IVA/4 (2016) 935–936.

## Appendix: reproduction script for §9.3 (Python 3, numpy, sympy)
```
import numpy as np
from sympy import primerange
H=2**22-1
P3=[p for p in primerange(3,4097) if p%4==3]; assert len(P3)==287
eps=np.ones(H+1,dtype=bool)
for p in P3: eps[(-pow(4,-1,p))%p::p]=False        # 4j+1 ≡ 0 mod p
print(int(eps.sum()))                                # 1344661
J=[i for i in range(79) if eps[i]]                   # 43 summands 4i+1 ≤ 313
cov=np.zeros(H+1,dtype=bool)
for i in J:
    cov[i:] |= eps[:H+1-i]                           # k covered if eps[k-i]
    print(4*i+1,int((~cov).sum()))                   # U(a); ends with U(313)=0
```
