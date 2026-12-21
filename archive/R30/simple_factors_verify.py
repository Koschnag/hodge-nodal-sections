"""Exact generic reconstruction on x=3/4, with no division by theta before testing."""
import sympy as s
from time import perf_counter
start=perf_counter()
y,p=s.symbols('y p');x=s.Rational(3,4)
M=s.Matrix([[1,x,0,0],[y,1,x,0],[0,y,1,x],[0,0,y,1]])
D=s.factor(M.det())
N=(M.adjugate()*s.Matrix([-80,-160+5*p,-160+5*p,-80])).applyfunc(s.expand)
A=s.expand(16*D+x*N[0]);B=s.expand(16*D+y*N[3])
L=s.Matrix([[N[0],x,0,-10*A],[N[1],1,x,0],[N[2],y,1,5*p*D],[N[3],0,y,5*p*D]])
R=s.Matrix([-5*p*D,-5*p*D,0,10*B])
theta=s.factor(L.det(method='domain-ge'))
V=[]
for i in range(4):
 J=L.copy();J[:,i]=R;V.append(s.factor(J.det(method='domain-ge')))
f=s.factor(V[0]*V[1]-5*A*V[3]**2-5*p*D*V[3]*theta)
g=s.factor(V[0]*V[2]-5*B*theta**2-5*p*D*V[3]*theta)
K=s.QQ.frac_field(y)
gg=s.Poly(f,p,domain=K).gcd(s.Poly(g,p,domain=K)).monic()
print('D =',D,flush=True)
print('theta =',theta,flush=True)
print('gcd_p =',s.factor(gg.as_expr()),flush=True)
print('factor_gcd =',s.factor_list(gg.as_expr(),p),flush=True)
assert gg.as_expr()==p+4*y-4
for idx,p0 in enumerate(s.solve(gg.as_expr(),p)):
 print('p0 =',s.factor(p0),flush=True)
 tt=s.factor(theta.subs(p,p0));print('theta(p0) =',tt,flush=True)
 if tt==0:
  cc=[s.factor(n.subs(p,p0)/D) for n in N]
  aa=s.factor(A.subs(p,p0)/D);bb=s.factor(B.subs(p,p0)/D)
  assert all(s.factor(a-b)==0 for a,b in zip(cc,[-20,-80,-80,80*(y-1)]))
  assert aa==1 and s.factor(bb-16*(5*y*y-5*y+1))==0
  L0=s.Matrix([[cc[0],x,0,-10*aa],[cc[1],1,x,0],
               [cc[2],y,1,5*p0],[cc[3],0,y,5*p0]])
  R0=s.Matrix([-5*p0,-5*p0,0,10*bb])
  ww=s.Matrix([[28*y*y-44*y+16,-4*y*y+24*y-12,-17*y+9,3*y-1]])
  assert all(s.factor(v)==0 for v in ww*L0)
  obstruction=s.factor((ww*R0)[0])
  assert s.factor(obstruction-80*(3*y-1)**2*(4*y-3))==0
  assert obstruction!=0
  assert L0.rank()==3
  assert L0.row_join(R0).rank()==4
  print('Original singular system inconsistent generically:',obstruction,flush=True)
  print('Potential compatibility points only y=1/3 or 3/4; these have constant projection.',flush=True)
  continue
 vals=[s.factor(v.subs(p,p0)/tt) for v in V]
 aa=s.factor(A.subs(p,p0)/D);bb=s.factor(B.subs(p,p0)/D)
 print('A =',aa,'B =',bb,flush=True)
 print('(b,E1,E2,r) =',vals,flush=True)
 # Exact check in original F=Q*C, not merely the elimination equations.
 S,T,W=s.symbols('S T W')
 b,e1,e2,r=vals[0],vals[1]/D,vals[2]/D,vals[3]
 c=[s.factor(n.subs(p,p0)/D) for n in N]
 F=aa*(S**5+10*r*S**3*W+5*r*r*S*W**2)+bb*(T**5+10*T**3*W+5*T*W**2)-16*(S+T)**5+5*p0*(S+T)*(S*S-r*W)*(T*T-W)
 Q=x*S*S+S*T+y*T*T+b*W
 C=c[0]*S**3+c[1]*S*S*T+c[2]*S*T*T+c[3]*T**3+W*(e1*S+e2*T)
 assert s.Poly(s.together(F-Q*C),S,T,W).is_zero
 print('original identity checked',flush=True)
 print('elapsed',perf_counter()-start,flush=True)
