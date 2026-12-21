import Lean

namespace HodgeDwork

/-- Characteristic determinant det(H - t I) of H = 36 h I - 6 h J in rank three. -/
theorem hessian_characteristic (h t : Int) :
    (30*h-t)^3 + 2*(-6*h)^3 - 3*(30*h-t)*(-6*h)^2 =
    (36*h-t)^2*(18*h-t) := by
  grind

/-- The two trace identities force the stated reciprocal rank-five factorization. -/
theorem trace_factor (A B s c t : Int)
    (trace2 : B = s^2 + (A+s)^2 - 2*c)
    (defect : B = s^2 + (A-s)^2) :
    (1+s*t)*(1-(A+s)*t+c*t^2-(A+s)*s^2*t^3+s^4*t^4) =
    (1-s*t)^2*(1+s*t)*(1-(A-s)*t+s^2*t^2) := by
  have hc : c = 2*s*A := by grind
  rw [hc]
  grind

#print axioms hessian_characteristic
#print axioms trace_factor

end HodgeDwork
