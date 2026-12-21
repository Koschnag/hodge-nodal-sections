import Lean

/-- If the nonnegative integer C is small enough, divisibility forces equality. -/
theorem hodge_bounded_dvd (p C : Nat) (hp : 16 < p)
    (hbound : C ≤ 16 * p ^ 4) (hdvd : p ^ 5 ∣ C) : C = 0 := by
  by_cases hzero : C = 0
  · exact hzero
  · have hp0 : 0 < p := Nat.lt_trans (by decide : 0 < 16) hp
    have hlt : 16 * p ^ 4 < p ^ 5 := calc
      16 * p ^ 4 < p * p ^ 4 := Nat.mul_lt_mul_of_pos_right hp (Nat.pow_pos hp0)
      _ = p ^ 5 := (Nat.mul_comm p (p ^ 4)).trans (Nat.pow_succ p 4).symm
    exact False.elim ((Nat.not_le_of_lt (Nat.lt_of_le_of_lt hbound hlt))
      (Nat.le_of_dvd (Nat.pos_of_ne_zero hzero) hdvd))

/-- The arithmetic defect and the two-trace identity are equivalent. -/
theorem hodge_trace_defect (s A B C : Int)
    (hC : 2 * C = A ^ 2 - B - 2*s*A + 2*s^2) :
    C = 0 ↔ B = s^2 + (A-s)^2 := by
  constructor <;> intro h <;> grind

#print axioms hodge_bounded_dvd
#print axioms hodge_trace_defect
