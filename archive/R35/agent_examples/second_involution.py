import sympy as sp
from time import perf_counter
r,b,e,z,w=sp.symbols('r b e z w')
phi=r**4-r**3+r*r-r+1
red=lambda f: sp.rem(sp.expand(f),phi,r)
Sr=lambda rr,bb: [
2*bb*(bb**4-10*bb**2*rr**2+20*bb**2*rr-10*bb**2+5*rr**4-20*rr**3+30*rr**2-20*rr+5),
-5*(rr+1)*(-bb**4+6*bb**2*(rr-1)**2+3*rr**3-5*rr**2+3*rr),
10*bb*(bb**2*(rr**2+1)-2*rr**4+2*rr**3+2*rr-2),
5*(2*bb**2+rr)*(rr+1)*(rr**2-rr+1),
5*bb*(rr**4+1)]
A=lambda rr,bb:rr*z*z+bb*(1+rr)*z+bb*bb+(rr-1)**2
for k in [1,3,7,9]:
 print('CASE',k,flush=True)
 ss=red(r**k); a=[red(q) for q in Sr(r,b)]; c=[red(q) for q in Sr(ss,e)]
 R=sp.Poly(red(A(r,b)*A(ss,e)),z)
 eq=[]
 for j in [1,2,3]:eq.append(red(c[j]*a[4]-a[j]*c[4]))
 for j in [1,2,3]:eq.append(red(a[4]*R.nth(j)-r*ss*a[j]))
 eq=[sp.factor(q) for q in eq]
 # Strip b,e and numerical content, permissible on b*e!=0.
 eq1=[]
 for q in eq:
  cc,fs=sp.factor_list(q)
  for f,n in fs:
   if f not in [b,e]: pass
  q1=sp.prod(f**n for f,n in fs if f not in [b,e])
  eq1.append(q1)
 t=perf_counter(); G=sp.groebner(eq1+[phi],b,e,r,order='grevlex')
 print('Gtime',perf_counter()-t,'LEN',len(G.polys),flush=True)
 for p in G.polys:print(sp.factor(p.as_expr()),flush=True)
 print('lex',flush=True)
 if G.is_zero_dimensional:
  L=G.fglm(order='lex')
  for p in L.polys:print(sp.factor(p.as_expr()),flush=True)
