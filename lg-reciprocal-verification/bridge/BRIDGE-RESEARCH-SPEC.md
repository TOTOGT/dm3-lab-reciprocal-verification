# Research specification: the bridge from Dan's combinatorial formalization to Hilbert polynomials of LG Schubert varieties (v0.3, PROPOSAL)

Status: a specification, not a result. Nothing below is claimed proved or formalized. Rule: no Lean `axiom`, no `sorry`. Anything imported from the literature enters a theorem as an explicit hypothesis (a structure whose fields are the imported statements), is listed in the claim register as IMPORTED, and `#print axioms` of every declaration must stay within {propext, Classical.choice, Quot.sound}. Replaces the sketch in BRIDGE-ANALYSIS.md; Mathlib remarks come from keyword searches of rev 81a5d257 and must be re-checked at the pin d13f23b7.

## Level I (exists): combinatorial layer
Dan's modules: N_k(j), Lemma 2.1, Lemma 4.1, Lemma 4.2 (+ supplementary coverage). Deliverable still missing at this level: a self-contained corollary without Fintype instance arguments (LG-7), compile at the pin.

## Level II: algebraic identification (target for the first new result)
Notation: Lambda = Z^m weight lattice of Sp_2m (basis eps_i); alpha_i = eps_i - eps_{i+1} (i<m), alpha_m = 2 eps_m; omega = eps_1+...+eps_m; character ring Z[Lambda] (Mathlib: AddMonoidAlgebra).
Definitions needed
- D1 `demazureMono i mu : Z[Lambda]`: for n = <mu, alpha_i^vee>: sum_{t=0..n} e^{mu - t alpha_i} if n>=0; 0 if n=-1; -sum_{t=1..-n-1} e^{mu + t alpha_i} if n<=-2; extended linearly (no division). Lemma D1a: D_i f (1 - e^{-alpha_i}) = f - e^{-alpha_i} s_i f.
- D2 `wordOf k`: the canonical word c(k_l)...c(k_1), c(r)=s_{m-r+1}...s_m (paper Thm 6.2 proof). Using this fixed word removes any need for braid relations or independence of reduced words.
- D3 `HD k j := aug (D_{wordOf k} e^{j omega})`, aug = sum of coefficients.
Intermediate theorems (each stated in Lean with the exact quantifiers, each with a numerical oracle already in indep_check.py)
- II-A (algebraic Theorem 1.1(a)): HD k j = F_k(2j) for all j>=0, F_k = # order-preserving g : P_k -> {0..2j}, g even on diagonal. Oracle: "Thm1.1a" checks, m<=4.
- II-B (polynomiality and reciprocity, Theorem 1.1(b)): there is P_k in Q[X] with P_k(j)=F_k(2j) for j>=0 and (-1)^|k| P_k(-j) = N_k(j) for j>=1. Oracle: "Thm1.1b" checks.
- II-C (window, Theorem 1.4 for P_k): combine II-B with Dan's N_pos_iff and N_mono; additionally the sign statement. Oracle: "Thm1.4".
- II-D (Prop 4.3 as polynomial identity): follows from II-B and Lemma 4.2 by interpolation. Oracle: Prop4.3 rows.
- II-E (half-integer values, Theorem 1.5 / Cor 1.6): needs Prop 6.1 (Phi-twisted Demazure), Thm 6.2, Lemma 6.3. Later milestone.
Proof strategies for II-A (unknown feasibility, decide by a spike)
- R-LS: follow the paper (LS paths, Lemma 3.1, 3.2, Prop 3.3). Needs Littelmann's character formula, which Mathlib lacks; as a hypothesis it is IMPORTED, not proved.
- R-IND: induct along wordOf k. State and prove a character-level statement (Z[Lambda]-valued, finer than the count) stable under one more simple reflection, then specialize by aug. A character-level oracle is not yet written; adding one is the first task and may refute a naive formulation.
Proof strategies for II-B
- R-Ehr: order polytope, lattice Lambda', Ehrhart-Macdonald. Mathlib has neither Ehrhart theory nor order polytopes (keyword search).
- R-Rec: combinatorial reciprocity by induction using a peeling recursion for F_k analogous to Lemma 4.2 (Dan's Peeling/Recursion modules are the template), plus uniqueness of polynomial interpolation (Mathlib: Lagrange interpolation); possibly Polynomial.hilbertPoly for the generating-function step. Cost not estimated.
Missing Mathlib (Level II): Demazure operators; the type-C coset representatives and canonical words (Mathlib has CoxeterSystem and RootPairing Weyl groups, not these); Ehrhart/order polytopes if R-Ehr; Littelmann if R-LS.
Acceptance for Level II: compiles at the pin; #print axioms standard for every new declaration; each theorem passes the oracle for m<=4 before any proof is attempted; fidelity review by two independent referees; the claim register row moves from NOT FORMALIZED to FORMALIZED only after both.

## Level III: geometric identification
Statement: for X_k the Schubert variety in LG(m,2m) and O(1) the ample generator, chi(X_k, O(j)) = HD k j for all j, and for the Hilbert polynomial H_k.
Definitions needed: LG(m,2m) as a projective scheme over a field (Plucker embedding or as G/P_m); the B-orbit closure X_k as a reduced closed subscheme; line bundle O(1); coherent cohomology and Euler characteristic of a projective scheme; Hilbert polynomial of a projective scheme.
Theorems needed: Demazure character formula (G1) including vanishing of higher cohomology (Kempf-type vanishing / Frobenius splitting); polynomiality of chi(X,O(j)) (Serre/Snapper); identification of the Schubert variety indexed by k with the Weyl group element w_k (Lemma 3.1(a): dimension and coset-representative bookkeeping).
Missing Mathlib: coherent sheaf cohomology with finiteness, Euler characteristic on projective schemes, Hilbert polynomial of a graded module in the geometric setting, flag varieties as schemes, Schubert varieties, Demazure/Kempf (keyword searches found none; re-check at the pin).
Plan: do not attempt Level III now. State the final theorem as: given DemazureInputs (G1) (and LS if R-LS is used), chi(X_k,O(j)) = F_k(2j) (a), (-1)^|k| chi(X_k,O(-j)) = N_k(j) (b). The hypotheses structure is part of the theorem statement and of the claim register.

## Milestones (no durations estimated)
M0 oracle: character-level checker and the II-A/II-B statements as executable specs. M1 D1-D3 defined and compiled, D1a proved. M2 II-B by R-Rec (independent of II-A). M3 II-A by R-IND or R-LS. M4 II-C, II-D. M5 II-E. M6 Level III conditional statement. Each milestone ends with the pinned compile, standard axioms, two-referee fidelity pass, and a register update.
## Risks
The oracle shares the paper's input (G1) and covers m<=4; a Level II proof is for all m. The paper's own statement that Theorem 1.1, (4.1), Theorem 1.5 have not been line-read by any human applies until Level II lands. A negative outcome (a claim fails at some m) must be recorded as a finding, not hidden.
