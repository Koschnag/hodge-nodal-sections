#!/usr/bin/env python3
"""Exact algebraic interfaces for R17.

The monodromy theorem, analytic continuation, and Pila--Wilkie are proved
or cited in r17_perioden_zaehlung.md, not formalized by this program.
"""
import json
from pathlib import Path
import sympy as sp

G = sp.Matrix([
    [3,-29,-29,-29,-29],
    [-29,3,131,419,579],
    [-29,131,3,131,419],
    [-29,419,131,3,131],
    [-29,579,419,131,3],
])/18
E = sp.eye(5)[:, [0,1,4]]
GS = E.T*G*E
assert GS.det() == -sp.Rational(512,81)
assert G.det() != 0
perp_columns = (E.T*G).nullspace()
assert len(perp_columns) == 2
N = sp.Matrix.hstack(*perp_columns)
assert E.T*G*N == sp.zeros(3,2)
assert (N.T*G*N).det() != 0

# After a complex orthonormal change of basis, v=e1 and S=<e1,e2,e3>.
# This explicit point, moved by O(S), gives all nonisotropic target lines.
U = sp.Matrix([[0,0],[1,0],[0,1],[sp.I,0],[0,sp.I]])
Sstandard = sp.eye(5)[:, [0,1,2]]
assert U.rank() == 2
assert U.T*U == sp.zeros(2,2)
restriction = U.T*Sstandard
assert restriction.rank() == 2
assert restriction.nullspace() == [sp.Matrix([1,0,0])]

# Height/norm conversion for the primitive representative (a,b,0,0,d).
a,b,d,u = sp.symbols("a b d u")
vector = sp.Matrix([a,-d-u,0,0,d])
norm = sp.expand((vector.T*G*vector)[0])
N18 = 3*a*a-1152*d*d+3*u*u+(58*a-1152*d)*u
assert sp.expand(18*norm-N18) == 0
lower18 = sp.Rational(23619,9409)
positive_remainder = (
    1152*(4*a*a/sp.Integer(9409)-d*d)
    +3*u*u+(58*a-1152*d)*u
)
assert sp.expand(18*norm-lower18*a*a-positive_remainder) == 0
assert sp.Rational(58)*sp.Rational(97,2)-1152 == 1661
norm_coefficient = lower18/18
assert norm_coefficient > sp.Rational(1,9)

# Rational projective height bounds the coordinatewise affine height:
# these finite examples only check the implementation of the definitions.
def reduced_height(numerator,denominator):
    q=sp.Rational(numerator,denominator)
    return max(abs(int(q.p)),int(q.q))
examples=[]
for aa,bb,dd in [(49,-2,1),(100,-11,2),(1001,-31,17),(997,-991,31)]:
    g=sp.gcd(sp.gcd(aa,bb),dd)
    aa,bb,dd = int(aa/g),int(bb/g),int(dd/g)
    projective=max(abs(aa),abs(bb),dd)
    affine=max(reduced_height(aa,dd),reduced_height(bb,dd))
    assert affine<=projective
    examples.append({"primitive":[aa,bb,dd],"projective_height":projective,
                     "coordinatewise_affine_height":affine})

result={
    "round":"R17",
    "S_indices":[0,1,4],
    "Gram_S":[[str(x) for x in row] for row in GS.tolist()],
    "det_Gram_S":str(GS.det()),
    "det_full_Gram":str(G.det()),
    "S_orthogonal_complement_basis":[[str(x) for x in row] for row in N.tolist()],
    "standard_isotropic_plane_rank":U.rank(),
    "standard_restriction_rank":restriction.rank(),
    "standard_target_line":[1,0,0],
    "exact_norm_polynomial":str(norm),
    "norm_lower_coefficient_given_R15_A_bound":str(norm_coefficient),
    "height_conclusion":"H=a<3*sqrt(Q) for primitive rational Hodge lines on (0,1)",
    "height_examples":examples,
    "all_exact_assertions_passed":True,
    "limits":[
        "Pila--Wilkie bounds distinct rational projective lines/parameters, not their integral multiples.",
        "No rational point is found or excluded by the asymptotic estimate alone.",
        "The external monodromy and counting theorems are not formalized."
    ]
}
if __name__=="__main__":
    Path(__file__).with_name("r17_perioden_zaehlung_zertifikat.json").write_text(
        json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(result,indent=2,ensure_ascii=False))
