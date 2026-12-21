#!/usr/bin/env python3
"""R41, exact independent verification of the single repeated mixed-coefficient 4-jet lemma.

This does NOT solve the full seven-parameter saturated ideal or produce Hodge cycles.
"""
from pathlib import Path
import itertools, json, hashlib
import sympy as sp
root=Path(__file__).resolve().parent
X,Y=sp.symbols('X Y')
u,v,C,E,W,Z,T=sp.symbols('u v C E W Z T')
q=lambda B,D:X**2+B*X*Y+D*Y**2

def coef5(poly,j):
    return sp.Poly(poly**5,X,Y).coeff_monomial(X**(10-j)*Y**j)

quad=[q(0,u),q(0,v),q(C,W),q(E,Z)]
M=sp.Matrix([[coef5(f,j) for f in quad] for j in range(5)])
minor3=sp.factor(M.extract([0,1,2],[0,1,2]).det())
assert sp.expand(minor3-25*C*(u-v))==0
# Exact 4x4 initial minor, independent direct symbolic check
first4=sp.factor(M.extract([0,1,2,3],[0,1,2,3]).det())
assert sp.expand(first4 +250*C*E*(u-v)*(C**2-E**2+2*W-2*Z))==0
# Set both T's equal to a single T and construct explicit kernel vector.
subs={W:(T-C**2)/2, Z:(T-E**2)/2}
H=sp.expand((T-2*u)*(T-2*v)+C*E*(3*(C**2+C*E+E**2)-4*T+6*(u+v)))
k=sp.Matrix([(C-E)*(T-3*C*E-2*v),
             (C-E)*(2*u-T+3*C*E),
             2*(u-v)*E,
             -2*(u-v)*C])
res=[sp.factor((M.row(j)*k)[0].subs(subs)) for j in range(5)]
assert all(sp.expand(res[j])==0 for j in range(4)),res
assert sp.expand(res[4]+5*(u-v)*(C-E)*H)==0,(res[4],H)
# In the one-equal-pair stratum C E (C-E) (u-v) != 0 the first three rows
# have rank 3 and the only possible kernel is the line spanned by k.
# Directly check special rational example against original original 46 R38 open factors.
raw=json.loads((root/'next_general_system.json').read_text())
assert raw['variables']==['ell','b2','d2','b3','d3','b4','d4']
values=[sp.Rational(2),sp.Rational(-3),sp.Rational(-57,44),sp.Rational(-2),sp.Rational(1,4),sp.Rational(-1),sp.Rational(-11,4)]
vmap=dict(zip(map(sp.Symbol,raw['variables']),values))
openchecks=[('pivot',raw['delta'])]
openchecks.extend((f'disc{i}',q) for i,q in enumerate(raw['discriminants']))
openchecks.extend((f'resultant_{k}',q) for k,q in raw['homogeneous_resultants'].items())
openchecks.extend((f'involution_{k}',q) for k,q in raw['r37_involution_invariants'].items())
assert len(openchecks)==46
vanished=[k for k,qtext in openchecks if sp.cancel(sp.sympify(qtext).subs(vmap))==0]
assert vanished==[],vanished
assert sp.cancel(sp.sympify(raw['delta']).subs(vmap))==sp.Rational(3625,44)
# independent coefficient matrix from original (unsheared) forms
x,y=sp.symbols('x y')
q_orig=lambda B,D:x**2+B*x*y+D*y**2
F=[x*y,(x-y)*(x-2*y),q_orig(-3,sp.Rational(-57,44)),q_orig(-2,sp.Rational(1,4)),q_orig(-1,sp.Rational(-11,4))]
Mfull=sp.Matrix([[sp.Poly(f**5,x,y).coeff_monomial(x**(10-j)*y**j) for f in F] for j in range(11)])
assert Mfull.extract([0,1,2,3,4],[1,2,3,4]).rank()==3
assert Mfull.rank()==5
pivot_rows=[0,1,2,5,6]
fullminor=Mfull.extract(pivot_rows,[0,1,2,3,4]).det()
assert fullminor==sp.Rational(-31591875,1936)
example={u:sp.Rational(-1,4),v:sp.Rational(-39,11),C:sp.Integer(1),E:sp.Integer(2),W:sp.Rational(-1,2),Z:sp.Integer(-2),T:sp.Integer(0)}
assert sp.expand((C**2+2*W-E**2-2*Z).subs(example))==0
assert H.subs(example)==0
# A distinct independent numerical control: reconstruct low-jet matrix and
# check the kernel vector kills rows 0..4, and that higher rows do not.
A=sp.Matrix([example[u],example[v],example[C],example[E],example[W],example[Z]])
Mlow=M.subs(example)
assert Mlow.rank()==3
assert Mlow*k.subs(example)==sp.zeros(5,1)
# Choose simple random points where the first condition holds but the second not:
# check the direct row-4 obstruction against formula for two exact rational inputs.
for vv in [sp.Rational(3),sp.Rational(-2)]:
    sub={u:1,v:vv,C:1,E:2,T:0}
    sub.update({W:sp.Rational(-1,2),Z:sp.Integer(-2)})
    if vv!=1:
        assert sp.expand((M.subs(sub)*k.subs(sub))[4]+5*(sub[u]-sub[v])*(sub[C]-sub[E])*H.subs(sub))==0
result={
 'status':'PASS',
 'theorem':'one repeated b-pair: rank(first 5 coefficient rows of 4 powers) exactly 3 iff two explicit equations',
 'minor_rows_0_1_2':str(minor3),
 'minor_rows_0_1_2_3':str(first4),
 'kernel_vector':[str(w) for w in k],
 'kernel_residual_rows_0_through_4':[str(j) for j in res],
 'second_polynomial':str(sp.factor(H)),
 'example':{
   'R38_coordinates':dict(zip(raw['variables'],[str(w) for w in values])),
   'sheared_coordinates':{str(j):str(example[j]) for j in [u,v,C,E,W,Z,T]},
   'original_46_open_geometric_factors_nonzero':True,
   'R38_pivot':str(sp.Rational(3625,44)),
   'first_five_four_power_matrix_rank':3,
   'full_eleven_five_power_matrix_rank':5,
   'full_five_by_five_minor_rows':[0,1,2,5,6],
   'full_five_by_five_minor':str(fullminor)
 },
 'prior_R38_json_sha256':hashlib.sha256((root/'next_general_system.json').read_bytes()).hexdigest(),
 'limits':'No decision of the full seven-variable ideal or original Hodge problem.'
}
(root/'r41_pruefergebnisse.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print('R41 PASS: exact low-jet equivalence, 46 original geometric tests, rank 3 versus 5 and nonzero 5x5 minor.')
