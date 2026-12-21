#!/usr/bin/env python3
"""Exact reproducible certificate for the R39 triple-mixed-coefficient obstruction.
This program is diagnostic mathematics, NOT a Hodge or SAT solver.
"""
import json
from pathlib import Path
import sympy as sp

x,y=sp.symbols('x y')
b,b0,d0,d1,d2,d3=sp.symbols('b b0 d0 d1 d2 d3')
def quad(bb,dd):return x*x+bb*x*y+dd*y*y
def coeff(f,k):return sp.expand(f).coeff(x,10-k).coeff(y,k)
q=[quad(b0,d0),quad(b,d1),quad(b,d2),quad(b,d3)]
M=sp.Matrix([[coeff(f**5,k) for f in q] for k in (0,1,2,4)])
D=sp.factor(M.det())
expected=-250*(b-b0)*(d1-d2)*(d1-d3)*(d2-d3)
assert sp.expand(D-expected)==0,(D,expected)

# If b=b0, the four powers form a Vandermonde system over U=x^2+bxy, V=y^2.
# For a linear combination of (U+d_i V)^5, the coefficients of U^(5-j)V^j
# for j=0..3 have determinant product binom(5,j) * Vandermonde(d_i).
T=sp.Matrix([[sp.binomial(5,j)*di**j for di in (d0,d1,d2,d3)] for j in range(4)])
VD=sp.factor(T.det())
assert sp.expand(VD - 500*(d0-d1)*(d0-d2)*(d0-d3)*(d1-d2)*(d1-d3)*(d2-d3)) == 0
# Exact symbolic irreducible witness and sample from earlier R38 open conditions.
P=Path(__file__).resolve().with_name('next_general_system.json')
data=json.loads(P.read_text())
params={sp.Symbol(k):v for k,v in zip(data['variables'],[2,1,1,1,2,1,3])}
checks=[('delta',data['delta'])]
checks.extend(('discriminant '+str(i),v) for i,v in enumerate(data['discriminants']))
checks.extend(('resultant '+k,v) for k,v in data['homogeneous_resultants'].items())
checks.extend(('involution '+k,v) for k,v in data['r37_involution_invariants'].items())
values={k:int(sp.sympify(v).subs(params)) for k,v in checks}
assert len(values)==46 and all(v!=0 for v in values.values())
forms=[x*y,(x-y)*(x-2*y),quad(1,1),quad(1,2),quad(1,3)]
A=sp.Matrix([[coeff(f**5,k) for f in forms] for k in range(11)])
assert A.rank()==5
assert A.extract([0,1,2,4],[1,2,3,4]).det()==2000
print(json.dumps({'determinant':str(D),'vandermonde':str(VD),
 'sample':{str(k):str(v) for k,v in params.items()},
 'open_checks_nonzero':len(values),'sample_delta':values['delta'],
 'sample_fifth_power_rank':A.rank(),'sample_minor':2000,
 'status':'all exact assertions passed'},indent=2))
