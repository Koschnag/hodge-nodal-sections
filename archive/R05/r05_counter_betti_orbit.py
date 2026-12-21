"""Exact rational orbit basis anchored by the explicit Fermat Hodge class.

Geometric input: alpha is the primitive average of one 108-plane orbit,
alpha^2=1/6, and the order-six Fermat symmetry acts as -1 on alpha.
Levelt's convention is A=h_infinity, B=h_0^{-1} in the z=psi^{-6}
descended family.  The sixth powers lift to closed loops in the psi-family.
The associated periods are analytic continuations of a SINGLE normalized
Fermat period.  There is only one common unspecified complex scalar.
"""
import json
import sympy as s
from itertools import product
from collections import Counter

A=s.Matrix([[0,0,0,0,-1],[1,0,0,0,-1],[0,1,0,0,-1],
            [0,0,1,0,-1],[0,0,0,1,-1]])
B=s.Matrix([[0,0,0,0,1],[1,0,0,0,-5],[0,1,0,0,10],
            [0,0,1,0,-10],[0,0,0,1,5]])
Q=s.Matrix([[265,151,-119,-329,-119],
            [151,265,151,-119,-329],
            [-119,151,265,151,-119],
            [-329,-119,151,265,151],
            [-119,-329,-119,151,265]])
v=s.Matrix([1,0,1,0,1])
assert A*v==-v and (A+s.eye(5)).rank()==4
assert A.T*Q*A==Q and B.T*Q*B==Q
assert (v.T*Q*v)[0]==81

orbit=[a for a in product(range(6),repeat=3) if sum(a)%2==0]
counts=Counter(sum(x==0 for x in a) for a in orbit)
Z2=len(orbit)*sum(counts[k]*{0:0,1:1,2:-4,3:21}[k] for k in counts)
alpha2=s.Rational(Z2,108**2)-s.Rational(2,6)+s.Rational(6,36)
assert len(orbit)==108 and Z2==3888 and alpha2==s.Rational(1,6)

def basis(stride):
    K=s.Matrix.hstack(*[B**(stride*j)*v for j in range(5)])
    assert K.det()==243*stride**10
    return K

if __name__=='__main__':
    K1=basis(1);K6=basis(6)
    print(json.dumps({'Fermat_orbit_count':len(orbit),
      'matching_pair_counts':dict(counts),'Z_square':Z2,'alpha_square':str(alpha2),
      'minus_one_eigenvector':list(v),'Q_norm':int((v.T*Q*v)[0]),
      'geometric_polarization_scale':'1/486',
      'descended_orbit_basis':K1.tolist(),'descended_determinant':int(K1.det()),
      'pullback_orbit_basis':K6.tolist(),'pullback_determinant':int(K6.det()),
      'pullback_Gram':(K6.T*Q*K6/486).tolist(),
      'scope':'exact Q-basis of the invariant local system after the stated geometric identification; no transcendental Hodge point constructed'},default=str,indent=2))
