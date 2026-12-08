/-! Training project DM3-RV-004: the sum of the first n positive integers. Core Lean only (no Mathlib). -/
namespace SumFirstN

/-- sumTo n = 1 + 2 + ... + n, defined by recursion. -/
def sumTo : Nat → Nat
  | 0 => 0
  | n + 1 => sumTo n + (n + 1)

/-- Statement S-01 in the form 2 * (1+...+n) = n*(n+1), which avoids natural-number division. -/
theorem two_mul_sumTo (n : Nat) : 2 * sumTo n = n * (n + 1) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [sumTo]
    rw [Nat.mul_add, ih]
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
    omega

/-- Statement S-01' (division form), derived from S-01; division is exact because the product is even. -/
theorem sumTo_eq_div (n : Nat) : sumTo n = n * (n + 1) / 2 := by
  have h := two_mul_sumTo n
  omega

end SumFirstN

#print axioms SumFirstN.two_mul_sumTo
#print axioms SumFirstN.sumTo_eq_div
