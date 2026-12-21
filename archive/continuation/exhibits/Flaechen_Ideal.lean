import Lean

def dworkTripleQ {R : Type} [Lean.Grind.CommRing R] (x y z : R) : R :=
  x^2+y^2+z^2

def dworkTripleA {R : Type} [Lean.Grind.CommRing R] (x y z : R) : R :=
  x^4+y^4+z^4-x^2*y^2-y^2*z^2-z^2*x^2

theorem dworkSurfaceMembership {R : Type} [Lean.Grind.CommRing R]
    (x y z u v w : R) :
    x^6+y^6+z^6+u^6+v^6+w^6-10*(x*y*z)*(u*v*w) =
    dworkTripleQ x y z * dworkTripleA x y z +
    dworkTripleQ u v w * dworkTripleA u v w +
    (3*(x*y*z)-u*v*w)*(x*y*z-3*(u*v*w)) := by
  unfold dworkTripleQ dworkTripleA
  grind

#print axioms dworkSurfaceMembership
