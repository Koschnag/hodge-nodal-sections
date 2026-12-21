#!/usr/bin/env python3
"""Regenerate the five explicit Bezout certificates from the original forms.

Uses tracked Buchberger operations in QQ(zeta_5)[B,c,e], then converts each
certificate to a direct identity over QQ[B,c,e,d]. To verify existing results,
use verify_cyclotomic_certificates.py; that verifier uses no Groebner methods.
Optional integer arguments select k values in 0,...,4.
"""
import json,time,sys
from pathlib import Path
import sympy as s
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
ROOT=Path(__file__).parent
b,c,d,e,h,B=s.symbols('b c d e h B')
phi=sum(d**j for j in range(5))
alpha=s.CRootOf(phi,0)
K=QQ.algebraic_field(alpha)
R,BB,cc,ee=ring('B,c,e',K,order='grevlex')
def make(expr):
 p=s.Poly(s.cancel(s.sympify(expr)/b),b,c,d,e,h)
 out=0
 for mon,co in p.terms():
  assert mon[0]%2==0
  out+=co*B**(mon[0]//2)*c**mon[1]*d**mon[2]*e**mon[3]*h**mon[4]
 return s.Poly(out,B,c,d,e,h).primitive()[1].as_expr()
x,y=s.symbols('x y')
forms=[x*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,
       x*x+c*x*y+d*y*y,x*x+e*x*y+h*y*y]
def col(poly):
 pp=s.Poly(poly,x,y)
 return s.Matrix([pp.coeff_monomial(x**(10-j)*y**j) for j in range(11)])
M=s.Matrix.hstack(*(col(f**5) for f in forms))
P=col(s.prod(forms))
J=M.extract([0,1,2],[1,2,3])
delta=J.det()
v=J.adjugate()*P.extract([0,1,2],[0])
res=delta*P-M[:,1:4]*v
raw=[make(res[j]) for j in [3,4,6,7,8,9,10]]
def certificate(generators,target):
 n=len(generators); G=[]; V=[]; pairs=set(); done=0
 def add(p,rep):
  if G:
   qs,p=p.div(G)
   rep=[ri-sum((q*vi[j] for q,vi in zip(qs,V)),R.zero) for j,ri in enumerate(rep)]
  if not p:return
  lc=p.LC;p=p/lc;rep=[ri/lc for ri in rep]
  i=len(G);G.append(p);V.append(rep)
  for j in range(i):pairs.add((j,i))
 def get():
  if not G:return None
  qs,rem=target.div(G)
  if rem:return None
  return [sum((q*vi[j] for q,vi in zip(qs,V)),R.zero) for j in range(n)]
 for i,p in enumerate(generators):
  rep=[R.zero for j in range(n)];rep[i]=R.one
  add(p,rep)
  ans=get()
  if ans is not None:return ans,len(G),done
 while pairs:
  pair=min(pairs,key=lambda ij:(sum(tuple(max(a,b) for a,b in zip(G[ij[0]].LM,G[ij[1]].LM))),ij))
  pairs.remove(pair);i,j=pair;gi,gj=G[i],G[j]
  li,lj=gi.LM,gj.LM
  if all(min(a,b)==0 for a,b in zip(li,lj)):continue
  lcm=tuple(max(a,b) for a,b in zip(li,lj))
  qi=R.from_dict({tuple(a-b for a,b in zip(lcm,li)):K.one/gi.LC})
  qj=R.from_dict({tuple(a-b for a,b in zip(lcm,lj)):K.one/gj.LC})
  p=qi*gi-qj*gj
  rep=[qi*vi-qj*vj for vi,vj in zip(V[i],V[j])]
  add(p,rep);done+=1
  ans=get()
  if ans is not None:return ans,len(G),done
 raise RuntimeError('Target not in generated ideal')
def polyconvert(expr):
 pp=s.Poly(expr,B,c,e)
 return R.from_dict({mon:K.new([QQ.from_sympy(z) for z in s.Poly(co,d).all_coeffs()]) for mon,co in pp.terms()})
def polyexpr(p):
 return sum(sum(s.Rational(z.numerator,z.denominator)*d**j for j,z in enumerate(reversed(co.to_list())))*B**mon[0]*c**mon[1]*e**mon[2] for mon,co in p.items())
for k in map(int,sys.argv[1:] or range(5)):
 t=time.time()
 exprs=[s.rem(s.expand(p.subs(h,d**k)),phi,d) for p in raw]
 generators=list(map(polyconvert,exprs))
 answer,nb,np=certificate(generators,cc+ee)
 assert sum((a*g for a,g in zip(answer,generators)),R.zero)==cc+ee
 ae=[s.expand(polyexpr(p)) for p in answer]
 diff=s.Poly(s.expand(c+e-s.Add(*(a*g for a,g in zip(ae,exprs)))),d)
 q,rem=s.div(diff,s.Poly(phi,d))
 assert rem.is_zero
 ae.append(s.expand(q.as_expr()));exprs.append(phi)
 assert s.expand(sum(a*g for a,g in zip(ae,exprs))-c-e)==0
 out={'k':k,'coefficient_field':'QQ','variable_order':['B','c','e','d'],
      'target':'c + e','generators':list(map(str,exprs)),
      'multipliers':list(map(str,ae)),
      'generators_note':'First seven are primitive product Schur residuals divided by b, after B=b²,h=d^k and reduction modulo Phi5(d); eighth is Phi5(d).',
      'basis_count_at_certificate':nb,'processed_pairs':np,'generation_seconds':time.time()-t,
      'max_multiplier_total_degree':max((s.Poly(p,B,c,e,d).total_degree() for p in ae if p),default=0),
      'multiplier_terms':sum(len(s.Poly(p,B,c,e,d).terms()) for p in ae if p)}
 (ROOT/f'cyclo_k{k}_compact.json').write_text(json.dumps(out,indent=2)+'\n')
 print(k,'CERTIFIED',round(time.time()-t,3),'sec',nb,'basis',np,'pairs',out['multiplier_terms'],'terms',flush=True)
