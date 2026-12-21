#!/usr/bin/env python3
"""Generate a tracked exact QQ Bezout unit certificate for the finite i branch."""
import json,time
from pathlib import Path
import sympy as s
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
ROOT=Path(__file__).parent
a,B,j=s.symbols('a B j');I=s.I
K=QQ.algebraic_field(I);R,aa,BB=ring('a,B',K,order='grevlex')
from finite_i_system import necessary_system
exprs=necessary_system()[2]
def tor(p):
 return R.from_dict({mon:K.new([QQ.from_sympy(s.im(co)),QQ.from_sympy(s.re(co))]) for mon,co in s.Poly(p,a,B).terms()})
def exp(p):
 return s.expand(sum(sum(s.Rational(z.numerator,z.denominator)*j**q for q,z in enumerate(reversed(co.to_list())))*a**mon[0]*B**mon[1] for mon,co in p.items()))
gens=list(map(tor,exprs));n=len(gens);G=[];V=[];pairs=set();done=0
def add(p,rep):
 if G:
  qs,p=p.div(G)
  rep=[ri-sum((q*vi[k] for q,vi in zip(qs,V)),R.zero) for k,ri in enumerate(rep)]
 if not p:return
 lc=p.LC;p=p/lc;rep=[ri/lc for ri in rep]
 i=len(G);G.append(p);V.append(rep)
 for h in range(i):pairs.add((h,i))
def get():
 if not G:return None
 qs,rem=R.one.div(G)
 if rem:return None
 return [sum((q*vi[k] for q,vi in zip(qs,V)),R.zero) for k in range(n)]
for i,p in enumerate(gens):
 v=[R.zero]*n;v[i]=R.one;add(p,v)
ans=get();t=time.time()
while ans is None and pairs:
 ij=min(pairs,key=lambda ij:(sum(tuple(max(x,y) for x,y in zip(G[ij[0]].LM,G[ij[1]].LM))),ij));pairs.remove(ij)
 i,h=ij;pi,ph=G[i],G[h];li,lh=pi.LM,ph.LM
 if all(min(x,y)==0 for x,y in zip(li,lh)):continue
 lc=tuple(max(x,y) for x,y in zip(li,lh))
 qi=R.from_dict({tuple(x-y for x,y in zip(lc,li)):K.one/pi.LC})
 qh=R.from_dict({tuple(x-y for x,y in zip(lc,lh)):K.one/ph.LC})
 add(qi*pi-qh*ph,[qi*vi-qh*vh for vi,vh in zip(V[i],V[h])]);done+=1
 if done%10==0:print('pairs',done,'basis',len(G),'seconds',time.time()-t,flush=True)
 ans=get()
assert ans is not None
assert sum((v*p for v,p in zip(ans,gens)),R.zero)==R.one
print('identity overQQi found',done,len(G),time.time()-t,flush=True)
pp=list(map(exp,gens));vv=list(map(exp,ans));diff=s.Poly(s.expand(1-s.Add(*(q*p for q,p in zip(vv,pp)))),j)
q,rem=s.div(diff,s.Poly(j*j+1,j));assert rem.is_zero
pp.append(j*j+1);vv.append(s.expand(q.as_expr()))
assert s.Poly(s.Add(*(q*p for q,p in zip(vv,pp)))-1,a,B,j).is_zero
out={'target':'1','variables':['a','B','j'],'coefficient_field':'QQ','generators':list(map(str,pp)),'multipliers':list(map(str,vv)),'source_equations':['odd pure rank minor','odd product rank minor','even symmetric rank minor','even pure reconstruction residue at V^4 (index2 of rows2..5)','j^2+1'],'max_multiplier_total_degree':max(s.Poly(z,a,B,j).total_degree() for z in vv),'multiplier_terms':sum(len(s.Poly(z,a,B,j).terms()) for z in vv),'processed_pairs':done,'basis_count':len(G)}
(ROOT/'finite_i_unit_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print('saved',out['multiplier_terms'],'terms, degree',out['max_multiplier_total_degree'],flush=True)
