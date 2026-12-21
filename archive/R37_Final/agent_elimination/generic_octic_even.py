#!/usr/bin/env python3
import json,sympy as s,time
from pathlib import Path
from sympy.polys.domains import QQ
from sympy.polys.rings import ring
ROOT=Path(__file__).parent
S,p,a=s.symbols('S p a');loc={'S':S,'p':p,'a':a}
branches=json.loads((ROOT/'generic_octic_branches.json').read_text())
data=json.loads((ROOT.parent/'agent_audit'/'generic_even_system.json').read_text())
parse=lambda v:s.sympify(v,locals=loc)
Z=parse(data['definitions']['Z']);M=parse(data['definitions']['M']);Kpoly=parse(data['definitions']['K']);ZD=parse(data['definitions']['ZD'])
Qa=Z*a*a-M*a+Z+Kpoly*ZD
even=parse(data['four_reduced_even_equations'][0])
for br in branches:
 t=time.time();idx=br['branch'];phi=parse(br['octic']);ss=-parse(br['lex_groebner'][0]).subs(S,0)
 alpha=s.CRootOf(phi,0);K=QQ.algebraic_field(alpha);R,aa=ring('a',K)
 kp=K.new([1,0]);ks=K.new([QQ.from_sympy(z) for z in s.Poly(ss,p).all_coeffs()])
 sp=[K.one];pp=[K.one]
 def evalpoly(expr):
  terms=s.Poly(expr,a,S,p).terms();maxs=max(m[1] for m,c in terms);maxp=max(m[2] for m,c in terms)
  while len(sp)<=maxs:sp.append(sp[-1]*ks)
  while len(pp)<=maxp:pp.append(pp[-1]*kp)
  result={}
  for mon,co in terms:
   m=(mon[0],);result[m]=result.get(m,K.zero)+K.convert(QQ.from_sympy(co))*sp[mon[1]]*pp[mon[2]]
  return R.from_dict(result)
 q=evalpoly(Qa);f=evalpoly(even)
 u,v,g=q.gcdex(f)
 assert u*q+v*f==g
 print('BRANCH',idx,'degrees',q.degree(),f.degree(),'gcd',g,'seconds',time.time()-t,flush=True)
 def expr(poly):
  return s.expand(sum(sum(s.Rational(z.numerator,z.denominator)*p**j for j,z in enumerate(reversed(co.to_list())))*a**mon[0] for mon,co in poly.items()))
 qx,fx,ux,vx,gx=map(expr,[q,f,u,v,g])
 out={'branch':idx,'octic':str(phi),'S_expression':str(ss),'root_quadratic_reduced':str(qx),'first_even_reduced':str(fx),'gcd':str(gx),'u':str(ux),'v':str(vx)}
 if g==R.one:
  diff=s.Poly(s.expand(1-ux*qx-vx*fx),p);w,rem=s.div(diff,s.Poly(phi,p));assert rem.is_zero
  out['phi_multiplier']=str(s.expand(w.as_expr()))
  assert s.Poly(ux*qx+vx*fx+w.as_expr()*phi-1,a,p).is_zero
 (ROOT/f'generic_octic_even_{idx}.json').write_text(json.dumps(out,indent=2)+'\n')
 print('savedbranch',idx,flush=True)
