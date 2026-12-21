import Std

/- Supplement G. These are arithmetic certificates. They do not formalize
   étale comparison, finite field point counts, or the correspondence theorem. -/
namespace TwoPrimes

def residues : List Nat := List.range 41

def f17 (x : Nat) : Nat := (x^4 + 12*x^3 + 16*x^2 + 7*x + 16) % 41

def f31 (x : Nat) : Nat := (x^4 + 37*x^3 + 32*x^2 + 16*x + 16) % 41

-- In a monic quadratic factorization with first factor x²+u*x+v,
-- the top coefficients force w and z in the second factor x²+w*x+z.
def matches17 (u v : Nat) : Bool :=
  let w := (12 + 41 - u) % 41
  let z := (16 + 41*41 - v - u*w) % 41
  (u*z + v*w) % 41 == 7 && (v*z) % 41 == 16

set_option maxHeartbeats 6000000 in
set_option maxRecDepth 8192 in
theorem noQuadratic17 :
    (residues.all fun u => residues.all fun v => !(matches17 u v)) = true := by
  decide +kernel

theorem noLinear17 : (residues.all fun x => f17 x != 0) = true := by
  decide +kernel

theorem roots31 :
    residues.filter (fun x => f31 x == 0) = [25,31] ∧
    (residues.all fun x => (x*x + 11*x + 37) % 41 != 0) = true ∧
    (residues.all fun x =>
      f31 x == ((x+10)*(x+16)*(x*x+11*x+37)) % 41) = true ∧
    f31 (31^2 % 41) ≠ 0 := by
  decide +kernel

theorem negativeSignImpossible :
    (17^4 + (154 - 17^2)^2 - 219794 : Int) = -118048 ∧
    (31^4 + (637 - 31^2)^2 - 1727237 : Int) = -698740 := by decide

theorem multiplicityIdentity (a b : Int) :
    5*(a^2+4*b^2)-(a+4*b)^2 = 4*(a-b)^2 := by grind

#print axioms noQuadratic17
#print axioms noLinear17
#print axioms roots31
#print axioms negativeSignImpossible
#print axioms multiplicityIdentity
end TwoPrimes
