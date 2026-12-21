import Std

/- Additive certificates used in Supplement A. Geometry and cohomology are external. -/
namespace Residual

def total (a b c d e f : Int) : Int :=
      (a + b + c) +
      (a + b + d) +
      (a + b + e) +
      (a + b + f) +
      (a + c + d) +
      (a + c + e) +
      (a + c + f) +
      (a + d + e) +
      (a + d + f) +
      (a + e + f) +
      (b + c + d) +
      (b + c + e) +
      (b + c + f) +
      (b + d + e) +
      (b + d + f) +
      (b + e + f) +
      (c + d + e) +
      (c + d + f) +
      (c + e + f) +
      (d + e + f)

theorem recover_a (a b c d e f : Int) :
    5 * ((a + b + c) +
      (a + b + d) +
      (a + b + e) +
      (a + b + f) +
      (a + c + d) +
      (a + c + e) +
      (a + c + f) +
      (a + d + e) +
      (a + d + f) +
      (a + e + f)) -
      2 * total a b c d e f = 30 * a := by
  unfold total
  omega

theorem recover_b (a b c d e f : Int) :
    5 * ((a + b + c) +
      (a + b + d) +
      (a + b + e) +
      (a + b + f) +
      (b + c + d) +
      (b + c + e) +
      (b + c + f) +
      (b + d + e) +
      (b + d + f) +
      (b + e + f)) -
      2 * total a b c d e f = 30 * b := by
  unfold total
  omega

theorem recover_c (a b c d e f : Int) :
    5 * ((a + b + c) +
      (a + c + d) +
      (a + c + e) +
      (a + c + f) +
      (b + c + d) +
      (b + c + e) +
      (b + c + f) +
      (c + d + e) +
      (c + d + f) +
      (c + e + f)) -
      2 * total a b c d e f = 30 * c := by
  unfold total
  omega

theorem recover_d (a b c d e f : Int) :
    5 * ((a + b + d) +
      (a + c + d) +
      (a + d + e) +
      (a + d + f) +
      (b + c + d) +
      (b + d + e) +
      (b + d + f) +
      (c + d + e) +
      (c + d + f) +
      (d + e + f)) -
      2 * total a b c d e f = 30 * d := by
  unfold total
  omega

theorem recover_e (a b c d e f : Int) :
    5 * ((a + b + e) +
      (a + c + e) +
      (a + d + e) +
      (a + e + f) +
      (b + c + e) +
      (b + d + e) +
      (b + e + f) +
      (c + d + e) +
      (c + e + f) +
      (d + e + f)) -
      2 * total a b c d e f = 30 * e := by
  unfold total
  omega

theorem recover_f (a b c d e f : Int) :
    5 * ((a + b + f) +
      (a + c + f) +
      (a + d + f) +
      (a + e + f) +
      (b + c + f) +
      (b + d + f) +
      (b + e + f) +
      (c + d + f) +
      (c + e + f) +
      (d + e + f)) -
      2 * total a b c d e f = 30 * f := by
  unfold total
  omega

theorem cost_bound (d e : Nat) (he : 0 < e) (hed : e < d) :
    d - min e (d-e) ≤ d - 1 := by omega

theorem budget :
    (1 + (360 + 90 + 360 + 360) * 4 : Nat) = 4681 ∧
    4681 + 1170 = 5851 := by decide

#print axioms recover_a
#print axioms recover_b
#print axioms recover_c
#print axioms recover_d
#print axioms recover_e
#print axioms recover_f
#print axioms cost_bound
#print axioms budget
end Residual
