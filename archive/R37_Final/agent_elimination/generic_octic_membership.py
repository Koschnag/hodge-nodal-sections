#!/usr/bin/env python3
import json,sympy as s,time
from pathlib import Path
from sympy.polys.domains import QQ
from sympy.polys.rings import ring
ROOT=Path(__file__).parent
S,p=s.symbols('S p');loc={'S':S,'p':p}
plane=json.loads((ROOT/'generic_plane_elimination.json').read_text());branches=json.loads((ROOT/'generic_octic_branches.json').read_text())
G=s.sympify(plane['G'],locals=loc);F=s.sympify(plane['R21'],locals=loc)
for br in branches:
 t=time.time();idx=br['branch'];phi=s.sympify(br['octic'],locals=loc);ss=-s.sympify(br['lex_groebner'][0],locals=loc).subs(S,0)
 alpha=s.CRootOf(phi,0);K=QQ.algebraic_field(alpha);R,xx=ring('S',K)
 def tor(expr):
  return R.from_dict({mon:K.new([QQ.from_sympy(z) for z in s.Poly(s.rem(co,phi,p),p).all_coeffs()]) for mon,co in s.Poly(expr,S).terms()})
 g,f=map(tor,[G,F]);u,v,h=g.gcdex(f)
 assert h==tor(S-ss)
 assert u*g+v*f==h
 def expr(poly):
  return s.expand(sum(sum(s.Rational(z.numerator,z.denominator)*p**j for j,z in enumerate(reversed(co.to_list())))*S**mon[0] for mon,co in poly.items()))
 ux,vx,hx=map(expr,[u,v,h])
 diff=s.Poly(s.expand(S-ss-ux*G-vx*F),p)
 w,rem=s.div(diff,s.Poly(phi,p));assert rem.is_zero
 assert s.Poly(ux*G+vx*F+w.as_expr()*phi-(S-ss),S,p).is_zero
 out={'branch':idx,'octic':str(phi),'S_expression':str(ss),'target':str(S-ss),'G':str(G),'R21':str(F),'G_multiplier':str(ux),'R_multiplier':str(vx),'phi_multiplier':str(s.expand(w.as_expr())), 'multiplier_terms':sum(len(s.Poly(z,S,p).terms()) for z in [ux,vx,w.as_expr()]), 'max_multiplier_degree':max(s.Poly(z,S,p).total_degree() for z in [ux,vx,w.as_expr()])}
 (ROOT/f'generic_octic_membership_{idx}.json').write_text(json.dumps(out,indent=2)+'\n')
 print('BRANCH',idx,'directS-expressioncertificateverified','terms',out['multiplier_terms'],'maxdegree',out['max_multiplier_degree'],'seconds',time.time()-t,flush=True)
