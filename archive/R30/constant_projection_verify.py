#!/usr/bin/env python3
"""Verify the constant-(x,y) exclusion without running a Groebner algorithm.

Rebuilds the original factorization equations and verifies two explicit ideal
membership certificates by exact polynomial multiplication.  Input files:
membership_certificate.json and diagonal_certificate.json beside this script.
Dependencies: Python and SymPy only.  No pickle or previous-round imports.
"""
import json
from pathlib import Path
import sympy as s
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

base=Path(__file__).parent
x,y,p=s.symbols('x y p')
M=s.Matrix([[1,x,0,0],[y,1,x,0],[0,y,1,x],[0,0,y,1]])
d=s.expand(M.det())
assert d==x*x*y*y-3*x*y+1
N=(M.adjugate()*s.Matrix([-80,-160+5*p,-160+5*p,-80])).applyfunc(s.expand)
a=s.expand(16*d+x*N[0]);z=s.expand(16*d+y*N[3])
L=s.Matrix([[N[0],x,0,-10*a],[N[1],1,x,0],
            [N[2],y,1,5*p*d],[N[3],0,y,5*p*d]])
R=s.Matrix([-5*p*d,-5*p*d,0,10*z])

# Reconstruct and compare the actual scaled original coefficient equations.
S,T,Z,b,E1,E2,r=s.symbols('S T Z b E1 E2 r')
Q=x*S*S+S*T+y*T*T+b*Z*Z
Cbar=N[0]*S**3+N[1]*S*S*T+N[2]*S*T*T+N[3]*T**3+Z*Z*(E1*S+E2*T)
Fbar=(a*(S**5+10*r*S**3*Z**2+5*r*r*S*Z**4)
      +z*(T**5+10*T**3*Z**2+5*T*Z**4)-16*d*(S+T)**5
      +5*p*d*(S+T)*(S*S-r*Z*Z)*(T*T-Z*Z))
err=s.Poly(s.expand(Fbar-Q*Cbar),S,T,Z)
for k in range(6):
    assert err.coeff_monomial(S**(5-k)*T**k)==0
eq=L*s.Matrix([b,E1,E2,r])-R
for k in range(4):
    assert s.expand(err.coeff_monomial(S**(3-k)*T**k*Z**2)+eq[k])==0
assert s.expand(err.coeff_monomial(S*Z**4)-(5*a*r*r+5*p*d*r-b*E1))==0
assert s.expand(err.coeff_monomial(T*Z**4)-(5*z+5*p*d*r-b*E2))==0

theta=L.det(method='domain-ge')
nums=[]
for j in range(4):
    K=L.copy();K[:,j]=R;nums.append(K.det(method='domain-ge'))
f=s.Poly(nums[0]*nums[1]-5*a*nums[3]**2-5*p*d*nums[3]*theta,p)
g=s.Poly(nums[0]*nums[2]-5*z*theta**2-5*p*d*nums[3]*theta,p)
assert f.degree()==g.degree()==5

# Symmetric generators, with their contents removed in a fixed order.
u,v=s.symbols('u v');inputs=[];contents=[]
for j in range(6):
    fj,gj=f.nth(j),g.nth(j)
    assert s.expand(fj-gj.subs({x:y,y:x},simultaneous=True))==0
    diff,rem=s.div(fj-gj,x-y,x,y)
    assert rem==0
    for expr in [fj+gj,diff]:
        zsym,rem,repl=s.symmetrize(expr,[x,y],formal=True)
        assert rem==0
        poly=s.Poly(zsym.subs({repl[0][0]:u,repl[1][0]:v}),u,v,domain=s.QQ)
        content,primitive=poly.primitive()
        assert content!=0
        contents.append(str(content));inputs.append(primitive)

# Replay the exact dependency graph. Each node is explicitly a polynomial
# combination of preceding nodes; the only initial nodes are our 12 inputs.
cert=json.loads((base/'membership_certificate.json').read_text())
RR,uu,vv=ring('u,v',QQ)
def decode(terms):
    ans={}
    for i,j,n,h in terms:
        assert i>=0 and j>=0 and (i,j) not in ans
        num,den=int(n,16),int(h,16)
        assert den>0
        ans[i,j]=QQ(num,den)
    return RR.from_dict(ans)
assert cert['input_count']==len(inputs)==12
nodes=[]
for j,node in enumerate(cert['nodes']):
    value=decode(node['polynomial'])
    if j<12:
        assert node['parents'] is None
        assert value==RR.from_expr(inputs[j].as_expr())
    else:
        derived=RR.zero
        for parent,mult in node['parents']:
            assert 0<=parent<j
            derived+=decode(mult)*nodes[parent]
        assert derived==value
    nodes.append(value)
target=(uu*uu-4*vv)**2
assert decode(cert['target'])==target
assert sum((decode(mult)*nodes[j] for j,mult in cert['target_combination']),RR.zero)==target

# On the diagonal, prove the exact gcd by an explicit Bezout identity.
dcert=json.loads((base/'diagonal_certificate.json').read_text())
diag=[s.Poly(f.nth(j).subs(y,x),x,domain=s.QQ) for j in range(6)]
co=[s.Poly(s.sympify(z),x,domain=s.QQ) for z in dcert['cofactors']]
assert len(co)==6
for actual,stored in zip(diag,dcert['generators']):
    assert actual==s.Poly(s.sympify(stored),x,domain=s.QQ)
q=x*x+x-1
assert sum((a*b for a,b in zip(co,diag)),s.Poly(0,x,domain=s.QQ))==s.Poly(q**5,x,domain=s.QQ)
assert s.expand(s.sympify(dcert['target'])-q**5)==0
for z in diag:assert z.rem(s.Poly(q**5,x,domain=s.QQ)).is_zero
assert s.expand(d.subs(y,x)-q*(x*x-x-1))==0

result={
 'status':'all exact assertions passed',
 'original_equations':'direct scaled Fbar-Q*Cbar coefficient comparison',
 'theta_handling':'necessary adjugate equations; no division by theta',
 'symmetry':'f(x,y,p)=g(y,x,p)',
 'symmetric_generator_order':'ascending p degree j=0,...,5; primitive sum then primitive divided difference',
 'symmetric_contents':contents,
 'identity_one':'(u^2-4v)^2 is an explicit polynomial combination of the 12 symmetric inputs, verified by every dependency identity',
 'identity_one_nodes':len(nodes),
 'identity_two':'(x^2+x-1)^5=sum of six explicit cofactors times f_j(x,x)',
 'coefficient_identity_locus':'exactly x=y and x^2+x-1=0; all have Delta=0',
 'conclusion':'No fixed (x,y) with Delta!=0 admits f(x,y,p)=g(x,y,p)=0 identically in p. Hence no horizontal constant-projection family in the original ansatz with AB!=0 and its eta relation.',
 'limits':'No statement about moving (x,y), other plane/conic ansatzes, or arbitrary algebraic cycles.'}
out=base/'constant_projection_certificate.json'
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
