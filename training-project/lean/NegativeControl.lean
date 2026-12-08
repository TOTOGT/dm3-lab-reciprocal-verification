/-! NEGATIVE CONTROL: this file is EXPECTED TO FAIL to compile (a deliberately wrong formula). -/
def sumTo : Nat → Nat
  | 0 => 0
  | n + 1 => sumTo n + (n + 1)
theorem wrong (n : Nat) : 2 * sumTo n = n * n := by
  induction n with
  | zero => rfl
  | succ k ih => simp only [sumTo]; omega
