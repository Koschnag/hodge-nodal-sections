import Std

/- Integer consequences in Supplements J and K.
   The comparison maps, geometric height bound, 5-adic period congruences
   and existence of a surface are outside these declarations. -/
namespace FiveBounds

theorem oddDegree (d intersection : Int) (h : d % 2 = 1) :
    2 * intersection - 9 * d ≠ 0 := by
  omega

theorem finiteBound :
    6 * 19440^2 * 29 * (10^15)^2 < (5^60 : Nat) := by
  decide +kernel

theorem smallMultiple (M t : Int) (ht : M ∣ t) (tl : -M < t) (tu : t < M) :
    t = 0 := by
  by_cases h : 0 < t
  · exact False.elim ((Int.not_le.mpr tu) (Int.le_of_dvd h ht))
  by_cases hn : t < 0
  · have hpos : 0 < -t := Int.neg_pos.mpr hn
    have hle := Int.le_of_dvd hpos (Int.dvd_neg.mpr ht)
    omega
  omega

theorem bounded (X Y Z H M : Int) (x0 : 0 ≤ X) (y0 : 0 ≤ Y) (z0 : 0 ≤ Z)
    (height : 6*X+3*Y+15*Z ≤ H) (bound : 6*H < M)
    (hy : M ∣ 4*Y - 25*X) (hz : M ∣ 4*Z - X) :
    4*Y = 25*X ∧ 4*Z = X := by
  have hh := smallMultiple M _ hy (by omega) (by omega)
  have he := smallMultiple M _ hz (by omega) (by omega)
  omega

-- X, Y, Z stand for the three squared, cleared coordinates.
theorem exactRatios (X Y Z : Int) (x0 : 0 ≤ X) (y0 : 0 ≤ Y) (z0 : 0 ≤ Z)
    (height : 6*X + 3*Y + 15*Z ≤ 19440^2 * 29 * (10^15)^2)
    (hy : (5: Int)^60 ∣ 4*Y - 25*X)
    (hz : (5: Int)^60 ∣ 4*Z - X) :
    4*Y = 25*X ∧ 4*Z = X := by
  exact bounded X Y Z (19440^2 * 29 * (10^15)^2) (5^60) x0 y0 z0 height (by decide +kernel) hy hz

theorem signalDivisible (D N : Int) (h : 38 * (D * D) = 3 * N) :
    D % 3 = 0 := by
  have h0 : D * D % 3 = 0 := by omega
  rw [Int.mul_emod] at h0
  have h1 : D % 3 = 0 ∨ D % 3 = 1 ∨ D % 3 = 2 := by omega
  rcases h1 with h1 | h1 | h1
  · exact h1
  · rw [h1] at h0
    omega
  · rw [h1] at h0
    omega

#print axioms oddDegree
#print axioms finiteBound
#print axioms exactRatios
#print axioms signalDivisible

end FiveBounds
