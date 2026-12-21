"""Exact rank certificate for generic fibre on P=0, not existence."""
import sympy as s
from hodge_r27_pruefung import P,x,y
from pathlib import Path
import json
p=s.symbols('p')
M=s.Matrix([[1,x,0,0],[y,1,x,0],[0,y,1,x],[0,0,y,1]])
D=s.expand(M.det()); assert D==x*x*y*y-3*x*y+1
N=(M.adjugate()*s.Matrix([-80,-160+5*p,-160+5*p,-80])).applyfunc(s.expand)
A=s.expand(16*D+x*N[0]); B=s.expand(16*D+y*N[3])
L=s.Matrix([[N[0],x,0,-10*A],[N[1],1,x,0],[N[2],y,1,5*p*D],[N[3],0,y,5*p*D]])
R=s.Matrix([-5*p*D,-5*p*D,0,10*B])
T=s.Poly(L.det(method='domain-ge'),x,y,p).as_expr()
V=[]
for i in range(4):
 J=L.copy();J[:,i]=R;V.append(s.Poly(J.det(method='domain-ge'),x,y,p).as_expr())
f=s.Poly(V[0]*V[1]-5*A*V[3]**2-5*p*D*V[3]*T,x,y,p)
g=s.Poly(V[0]*V[2]-5*B*T**2-5*p*D*V[3]*T,x,y,p)
import json, random
from pathlib import Path
from sympy.polys.rings import ring
j=json.loads(Path('result.json').read_text()); k=json.loads(Path('factorization.json').read_text())
R,X,Y=ring('x,y',s.ZZ)
def rp(q): return R.from_dict({m:int(c) for m,c in q.terms()})
def from_terms(ts): return R.from_dict({(i,l):int(c) for i,l,c in ts})
fac=rp(P)*int(k['remaining_constant'])
for h,e in j['factors']: fac*=rp(s.Poly(h,x,y))**e
for h in k['remaining_factors']: fac*=from_terms(h['terms'])**h['multiplicity']
assert fac==from_terms(j['primitive_determinant_terms'])
print('exact factor multiplication passed',flush=True)
# Independent determinant at integer points using SymPy exact matrix det; check sign/scale.
for a,b in [(0,0),(1,3),(2,5),(-1,2),(3,-2),(7,4)]:
 ff=s.Poly(f.eval({x:a,y:b}).as_expr()/3125,p);gg=s.Poly(g.eval({x:a,y:b}).as_expr()/3125,p)
 H=s.Matrix(10,10,lambda i,j:(ff if j<5 else gg).nth(i-j%5) if 0<=i-j%5<=5 else 0)
 v=fac.evaluate([(X,a),(Y,b)])*int(j['numeric_content']); assert H.det()==v
 print('exact point',a,b,'nonzero',bool(v),flush=True)
