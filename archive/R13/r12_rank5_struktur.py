#!/usr/bin/env python3
"""Exact rational linear algebra for the R12 rank-five Spin obstruction.

No numerical period computation and no assertion about algebraicity of Hodge
classes. Run from any directory; the R05 matrices are read next to this file.
"""
import json
from pathlib import Path
from itertools import combinations
import sympy as sp

ROOT = Path(__file__).resolve().parent
old = json.loads((ROOT / "r05_monodromy_ergebnisse.json").read_text())
A, B, Q = [sp.Matrix(old[k]) for k in ("A", "B", "invariant_form_Q")]
I5 = sp.eye(5)
assert A.T * Q * A == Q and B.T * Q * B == Q
N0 = B - I5
assert N0**5 == sp.zeros(5) and N0**4 != sp.zeros(5)
V = sp.Matrix.hstack(sp.Matrix([-1, 3, -3, 1, 0]),
                     sp.Matrix([0, -1, 3, -3, 1]))
assert V.rank() == 2 and V.T * Q * V == sp.zeros(2)
assert sp.Matrix.hstack(V, N0**3).rank() == 2

# Explicit rational Witt basis. The last vector is scaled to have norm one.
T = sp.Matrix([
    [-1,  0, sp.Rational(97,2592), -sp.Rational(101,5184), sp.Rational(20,11)],
    [ 3, -1, -sp.Rational(593,5184), sp.Rational(715,10368), -sp.Rational(65,11)],
    [-3,  3, sp.Rational(223,1728), -sp.Rational(275,3456), sp.Rational(81,11)],
    [ 1, -3, -sp.Rational(389,5184), sp.Rational(493,10368), -sp.Rational(47,11)],
    [ 0,  1, sp.Rational(83,5184), -sp.Rational(109,10368), 1],
])
T[:,4] *= sp.Rational(11,72)
H = sp.Matrix([[0,0,1,0,0], [0,0,0,1,0],
               [1,0,0,0,0], [0,1,0,0,0], [0,0,0,0,1]])
assert T.det() != 0 and T.T * Q * T == H

# Five-dimensional trace-free symplectically self-adjoint representation.
x1, x2, y1, y2, z = sp.symbols("x1 x2 y1 y2 z")
coords = [x1, x2, y1, y2, z]
Omega = sp.Matrix.vstack(sp.Matrix.hstack(sp.zeros(2),sp.eye(2)),
                         sp.Matrix.hstack(-sp.eye(2),sp.zeros(2)))
P = sp.Matrix([[z,x1],[2*y1,-z]])
D = sp.Matrix([[0,x2],[-x2,0]])
E = sp.Matrix([[0,-2*y2],[2*y2,0]])
M = sp.Matrix.vstack(sp.Matrix.hstack(P,D),sp.Matrix.hstack(E,P.T))
q = z*z + 2*x1*y1 + 2*x2*y2
assert M.trace() == 0
assert M.T * Omega == Omega * M
assert sp.simplify(M*M - q*sp.eye(4)) == sp.zeros(4)
generators = [M.diff(c) for c in coords]
for i, j in combinations(range(5), 2):
    assert generators[i]*generators[j] + generators[j]*generators[i] == 2*H[i,j]*sp.eye(4)
even_products = [sp.eye(4)]
for size in (2,4):
    for ind in combinations(range(5), size):
        prod = sp.eye(4)
        for i in ind:
            prod *= generators[i]
        even_products.append(prod)
even_rank = sp.Matrix.hstack(*[C.reshape(16,1) for C in even_products]).rank()
assert even_rank == 16

# Independent Lie-algebra closure of logarithmic unipotent monodromy.
N = sum((sp.Rational((-1)**(j+1),j)*N0**j for j in range(1,5)), sp.zeros(5))
lie = []
def add_lie(X):
    if X == sp.zeros(5):
        return False
    new = sp.Matrix.hstack(*[Y.reshape(25,1) for Y in lie+[X]])
    if new.rank() > len(lie):
        lie.append(X)
        return True
    return False
for k in range(6):
    add_lie(A**k*N*A**(-k))
changed = True
while changed:
    changed = False
    snapshot = list(lie)
    for X, Y in combinations(snapshot,2):
        if add_lie(X*Y-Y*X):
            changed = True
assert len(lie) == 10
assert all(X.T*Q+Q*X == sp.zeros(5) for X in lie)

# Hodge weights of primitive exterior square, after the Tate twist (1).
spin_types = [(3,0),(2,1),(1,2),(0,3)]
exterior_types = [(p+r-1,q+s-1) for (p,q),(r,s) in combinations(spin_types,2)]
exterior_types.remove((2,2))  # Remove the invariant polarization line.
assert sorted(exterior_types) == [(0,4),(1,3),(2,2),(3,1),(4,0)]
adjoint_grades = {}
for p, r in combinations(range(5), 2):
    grade = p+r-4
    adjoint_grades[grade] = adjoint_grades.get(grade,0)+1
assert adjoint_grades == {-3:1,-2:1,-1:2,0:2,1:2,2:1,3:1}

# In a symplectic Hodge basis, theta(s3)=a*s2 and theta(s2)=b*s1.
# Its derivation on the top exterior vector leaves only b*s3 wedge s1.
a, b = sp.symbols("a b")
theta = sp.zeros(4)
theta[1,0] = a
theta[2,1] = b
def wedge(u, v):
    return sp.Matrix([u[i]*v[j]-u[j]*v[i] for i,j in combinations(range(4),2)])
e = [sp.eye(4)[:,i] for i in range(4)]
assert wedge(theta*e[0], e[1])+wedge(e[0],theta*e[1]) == b*wedge(e[0],e[2])

def matrix_strings(X):
    return [[str(v) for v in X.row(i)] for i in range(X.rows)]
result = {
    "all_exact_assertions_passed": True,
    "source_matrices": "r05_monodromy_ergebnisse.json",
    "isotropic_plane": matrix_strings(V),
    "witt_basis_columns": matrix_strings(T),
    "normalized_Gram": matrix_strings(H),
    "witt_index": 2,
    "split_even_clifford_image_dimension": even_rank,
    "connected_monodromy_Lie_dimension": len(lie),
    "spin_weight_three_Hodge_types": spin_types,
    "rank_five_Hodge_types": exterior_types,
    "adjoint_Hodge_grade_multiplicities": adjoint_grades,
    "clifford_identity": "M(v)^2 = (z^2 + 2*x1*y1 + 2*x2*y2) I4",
    "scope": "Exact rational algebra only. Analytic VHS and nonholomorphy arguments are proved in r12_rank5_struktur.md. No geometric realization of the Spin VHS or algebraicity theorem is asserted."
}
out = ROOT / "r12_rank5_struktur_output.json"
out.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n")
print(json.dumps(result, indent=2, ensure_ascii=False))
