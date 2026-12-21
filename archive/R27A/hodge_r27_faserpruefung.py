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
assert f.degree(p)==g.degree(p)==5
mod=13; point={x:1,y:2}; root=6
assert P.eval(point)%mod==0
assert P.diff(x).eval(point)%mod or P.diff(y).eval(point)%mod
ff=s.Poly(f.eval(point).as_expr(),p,modulus=mod);gg=s.Poly(g.eval(point).as_expr(),p,modulus=mod)
assert ff.degree()==gg.degree()==5
h=s.gcd(ff,gg); assert h.as_expr()==p-6
# Explicit Sylvester matrix for map (U,V) -> Uf+Vg, deg U,V <= 4
H=s.Matrix(10,10,lambda i,j: (int((ff if j<5 else gg).nth(i-(j%5)))%mod if 0<=i-j%5<=5 else 0))
assert H.det()%mod==0
minor=None
for i in range(10):
 for j in range(10):
  m=int(H.minor_submatrix(i,j).det())%mod
  if m: minor=[i,j,m];break
 if minor:break
assert minor is not None
w={**point,p:root}; d=int(D.subs(w))%mod; t=int(T.subs(w))%mod
assert d and t
vals=[int(z.subs(w))*pow(t,-1,mod)%mod for z in V]
AA=int(A.subs(w))*pow(d,-1,mod)%mod;BB=int(B.subs(w))*pow(d,-1,mod)%mod
cc=[int(z.subs(w))*pow(d,-1,mod)%mod for z in N]
# Direct, original ternary factorisation independent of elimination construction
S,Z,W=s.symbols('S Z W'); b,E1,E2,r=vals
E1=E1*pow(d,-1,mod)%mod;E2=E2*pow(d,-1,mod)%mod
F=AA*(S**5+10*r*S**3*W**2+5*r*r*S*W**4)+BB*(Z**5+10*Z**3*W**2+5*Z*W**4)-16*(S+Z)**5+5*root*(S+Z)*(S*S-r*W*W)*(Z*Z-W*W)
Q= S*S+S*Z+2*Z*Z+b*W*W
C=sum(cc[i]*S**(3-i)*Z**i for i in range(4))+W*W*(E1*S+E2*Z)
assert s.Poly(F-Q*C,S,Z,W,modulus=mod).is_zero
cert=dict(prime=mod,point=[1,2],f=[int(c)%mod for c in ff.all_coeffs()],g=[int(c)%mod for c in gg.all_coeffs()],gcd='p-6',sylvester_nonzero_minor_delete_row_col_det=minor,D=d,T=t,root=root,A=AA,B=BB,r=r,b=b,c=cc,e=[E1,E2],direct_factorisation=True)
print(cert)
Path(__file__).with_name('hodge_r27_faserzertifikat.json').write_text(json.dumps(cert,indent=2))
