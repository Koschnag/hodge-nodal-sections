"""Generic classification of the three extra resultant factors of R28."""
from system_polys import *
from sympy.polys.rings import ring
from functools import reduce
from pathlib import Path
import json
J=json.loads(Path('factorization.json').read_text())
fac=[s.Poly.from_dict({(i,j):int(c) for i,j,c in z['terms']},(x,y),domain=s.ZZ) for z in J['remaining_factors']]
Hy,Hx,H=fac
assert [z.total_degree() for z in fac]==[4,4,15]
assert Hy.as_expr().subs({x:y,y:x}, simultaneous=True)==Hx.as_expr()

def coeff_poly(z,k):return s.Poly(s.Poly(z,p).nth(k),x,y,domain=s.ZZ)
def mod_evaluate(Q,a,b,m):return sum(int(c)*pow(a,i,m)*pow(b,j,m) for (i,j),c in Q.terms())%m
# Irreducibility over Q via primitive degree-preserving reductions & univariate Rabin test.
def irred_cert(Z,m,a):
 n=Z.degree(x);G=s.Poly(Z,modulus=m);assert G.total_degree()==Z.total_degree() and G.degree(x)==n
 C=[s.Poly.from_dict({(j,):c for (i,j),c in Z.terms() if i==k},y,modulus=m) for k in range(n+1)]
 assert reduce(s.gcd,C).degree()==0
 q=s.Poly.from_dict({(i,):int(c.eval(a))%m for i,c in enumerate(C)},x,modulus=m);assert q.degree()==n and q.is_irreducible
 X=s.Poly(x,x,modulus=m)
 def powmod(z,k):
  b=s.Poly(1,x,modulus=m)
  while k:
   if k&1:b=b*z%q
   z=z*z%q;k//=2
  return b
 z=X
 for i in range(1,n+1):
  z=powmod(z,m)
  if i in {n//int(l) for l in s.factorint(n)}: assert s.gcd(z-X,q).degree()==0
 assert z==X
 print('irreducible over Q witness',Z.total_degree(),m,a,flush=True)
 return dict(degree=Z.total_degree(),prime=m,y=a,ascending_coeffs=[int(q.nth(i))%m for i in range(n+1)])
irreds=[irred_cert(z,m,a) for z,m,a in [(Hy,7,1),(Hx,7,0),(H,11,1)]]

def sample_gcd(Z,m,a,b,expected):
 vals={x:a,y:b};assert mod_evaluate(Z,a,b,m)==0 and int(D.subs(vals))%m
 ff=s.Poly(f.eval(vals).as_expr(),p,modulus=m);gg=s.Poly(g.eval(vals).as_expr(),p,modulus=m)
 assert ff.degree()==gg.degree()==5
 h=s.gcd(ff,gg); assert h==s.Poly(expected,p,modulus=m)
 print('sample',m,a,b,'gcd',h.as_expr(),flush=True)
 return {'prime':m,'point':[a,b],'gcd':str(h.as_expr()),'f': [int(c)%m for c in ff.all_coeffs()],'g':[int(c)%m for c in gg.all_coeffs()]}
# Quartics: p=0 a common root identically, upper bound 1 on gcd; B or A must be zero.
quart=[]
for Z,zero,m,a,b in [(Hy,B,19,1,9),(Hx,A,19,2,7)]:
 assert coeff_poly(f.as_expr(),0).rem(Z).is_zero and coeff_poly(g.as_expr(),0).rem(Z).is_zero
 assert s.Poly(zero.subs(p,0),x,y,domain=s.ZZ).rem(Z).is_zero
 quart.append(sample_gcd(Z,m,a,b,p))
print('both quartics generically excluded by AB != 0',flush=True)
# Degree 15: the common root of T, V0, ... V3 is p0=-w0/w1.
# Retain UNREDUCED w0,w1 for specialization; use reduced forms to speed up exact identity tests.
Rring,X,Y=ring('x,y',s.QQ)
def rp(q):return Rring.from_dict({m:c for m,c in q.terms()})
def rp2(q):return rp(s.Poly(q,x,y,domain=s.QQ))
h=rp(H)
def red(q):return q.rem([h])
t=s.Poly(T,p,domain=s.QQ[x,y]); v=s.Poly(V[0],p,domain=s.QQ[x,y]);w=v.prem(t);assert w.degree()==1
w0orig,w1orig=rp2(w.nth(0)),rp2(w.nth(1)); w0,w1=red(w0orig),red(w1orig); assert w1
for name,z in [('T',T)]+[(f'V{i}',v) for i,v in enumerate(V)]:
 zz=s.Poly(z,p);d=zz.degree();val=Rring.zero
 for i in range(d+1):val+=rp2(zz.nth(i))*(-w0)**i*w1**(d-i)
 assert not red(val),name
 print('exact root identity',name,flush=True)
# Products in f and g then give common factor (p-p0)^2. A rank witness bounds degree by 2.
sing=sample_gcd(H,17,8,15,(p-3)**2)
prime=17;point={x:8,y:15,p:3}
ww=[int(z.evaluate([(X,8),(Y,15)]))%prime for z in (w0orig,w1orig)]
assert ww[1] and (-ww[0]*pow(ww[1],-1,prime))%prime==3
# All four Cramer determinants zero -> rank augmented <=3 provided L rank 3.
# Rank 3 and regular local parameterisation at the sample: first 3 cols/first 3 rows.
aug=L.row_join(s.Matrix([-5*p*D,-5*p*D,0,10*B])); M0=[[int(c.subs(point))%prime for c in row] for row in aug.tolist()]
minor=int(s.Matrix([row[:3] for row in M0[:3]]).det())%prime;assert minor
# Solve the 3 pivot equations for b,E1,E2 with r free, and verify fourth equation.
mat=s.Matrix([row[:3] for row in M0[:3]]); t0=s.symbols('t0'); rhs=s.Matrix([row[4]-row[3]*t0 for row in M0[:3]])
# Rational inverse may have denominators; reduce via exact modular inverse, not float.
def redmod(v):
 a,b=s.fraction(s.cancel(v));return int(a)*pow(int(b)%prime,-1,prime)%prime
u=mat.inv()*rhs
sol=[s.Poly.from_dict({(i,):redmod(s.Poly(z,t0).nth(i)) for i in (0,1)},t0,modulus=prime).as_expr() for z in u]+[t0]
assert all(s.Poly(sum(M0[i][j]*sol[j] for j in range(4))-M0[i][4],t0,modulus=prime).is_zero for i in range(4))
b0,e1,e2,r0=sol; aa=int(A.subs(point))%prime;bb=int(B.subs(point))%prime;dd=int(D.subs(point))%prime
ff=s.Poly(b0*e1-5*aa*r0**2-5*3*dd*r0,t0,modulus=prime);gg=s.Poly(b0*e2-5*bb-5*3*dd*r0,t0,modulus=prime)
assert ff.degree()==gg.degree()==2 and s.gcd(ff,gg).degree()==0
res=int(s.resultant(ff,gg))%prime;assert res
print('degree 15 singular reconstruction generically impossible; sample residuals',ff.as_expr(),gg.as_expr(),'resultant',res,flush=True)
sing.update({'w0_w1_mod17':ww,'augmented_matrix':M0,'pivot_minor':minor,'affine_family':[str(z) for z in sol],'residuals':[str(ff.as_expr()),str(gg.as_expr())],'resultant_mod17':res})
Path('classification_certificate.json').write_text(json.dumps({'irreducibility':irreds,'quartic_sample_gcds':quart,'singular_component':sing},indent=2))
