#!/usr/bin/env python3
"""Verify exact resultant factorization and direct exclusion of both octic branches.

No Groebner method and no algebraic-number field is used by this verifier.
The parent derivation of the necessary equations is a separately audited input.
"""
from pathlib import Path
import hashlib,json
import sympy as s
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
ROOT=Path(__file__).parent
S,p,a=s.symbols('S p a');loc={'S':S,'p':p,'a':a,'t':s.Symbol('t')}
parse=lambda z:s.sympify(z,locals=loc)
source_path=ROOT.parent/'root_analysis'/'generic_symmetric_system.json'
even_path=ROOT.parent/'agent_audit'/'generic_even_system.json'
source=json.loads(source_path.read_text());even_source=json.loads(even_path.read_text())
plane=json.loads((ROOT/'generic_plane_elimination.json').read_text())
G=s.cancel(parse(source['pure_numerator'])/(2*(-S+p+1)))
R=max((parse(z['poly']) for z in source['resultant_factors']),key=lambda z:s.Poly(z,S,p).total_degree())
assert s.Poly(G,S,p).total_degree()==6 and s.Poly(R,S,p).total_degree()==21
assert s.Poly(G,S).LC()==-61  # no vertical component from polynomial content in p
assert s.Poly(G-parse(plane['G']),S,p).is_zero
assert s.Poly(R-parse(plane['R21']),S,p).is_zero
res=s.resultant(G,R,S)
factor_product=parse(plane['resultant_constant'])*s.prod(parse(z['poly'])**z['power'] for z in plane['resultant_factors'])
assert s.Poly(res-parse(plane['resultant_eliminate_S']),p).is_zero
assert s.Poly(res-factor_product,p).is_zero and not s.Poly(res,p).is_zero
assert s.degree(res,p)==122
print('Exact resultant verified: nonzero degree122, all seven factors retained.')
print('Hence G and R21 have no common curve; degree bound6*21=126 is applicable.')
Z=parse(even_source['definitions']['Z']);M=parse(even_source['definitions']['M']);K=parse(even_source['definitions']['K']);ZD=parse(even_source['definitions']['ZD'])
Qa=Z*a*a-M*a+Z+K*ZD
F_even=parse(even_source['four_reduced_even_equations'][0])
Rp,pp=ring('p',QQ)
results=[]
for idx in range(2):
 mem_path=ROOT/f'generic_octic_membership_{idx}.json'
 unit_path=ROOT/f'generic_octic_even_{idx}.json'
 mem=json.loads(mem_path.read_text());unit=json.loads(unit_path.read_text())
 phi=parse(mem['octic']);ss=parse(mem['S_expression'])
 assert s.Poly(phi-parse(unit['octic']),p).is_zero
 assert s.Poly(ss-parse(unit['S_expression']),p).is_zero
 assert s.degree(phi,p)==8
 assert s.Poly(parse(mem['G'])-G,S,p).is_zero
 assert s.Poly(parse(mem['R21'])-R,S,p).is_zero
 # Direct polynomial membership, with original G and R21.
 identity=parse(mem['G_multiplier'])*G+parse(mem['R_multiplier'])*R+parse(mem['phi_multiplier'])*phi-(S-ss)
 assert s.Poly(identity,S,p).is_zero
 ph=Rp.from_expr(phi);sp=[Rp.one];ppow=[Rp.one];ssr=Rp.from_expr(ss)
 def specialize_reduce(expr):
  terms=s.Poly(expr,a,S,p,domain=s.QQ).terms()
  ms=max(mon[1] for mon,c in terms);mp=max(mon[2] for mon,c in terms)
  while len(sp)<=ms:sp.append((sp[-1]*ssr)%ph)
  while len(ppow)<=mp:ppow.append((ppow[-1]*pp)%ph)
  coefs={}
  for mon,co in terms:
   v=(sp[mon[1]]*ppow[mon[2]])%ph
   coefs[mon[0]]=coefs.get(mon[0],Rp.zero)+v*QQ.from_sympy(co)
  return s.expand(sum(a**j*((z%ph).as_expr()) for j,z in coefs.items()))
 q=specialize_reduce(Qa);f=specialize_reduce(F_even)
 assert s.Poly(q-parse(unit['root_quadratic_reduced']),a,p).is_zero
 assert s.Poly(f-parse(unit['first_even_reduced']),a,p).is_zero
 assert s.Poly(parse(unit['u'])*q+parse(unit['v'])*f+parse(unit['phi_multiplier'])*phi-1,a,p).is_zero
 results.append({'branch':idx,'degree':8,'membership_verified':True,'unit_verified':True,
  'membership_sha256':hashlib.sha256(mem_path.read_bytes()).hexdigest(),
  'unit_sha256':hashlib.sha256(unit_path.read_bytes()).hexdigest()})
 print(f'Octic branch{idx}: direct S-membership, source specialization and direct unit identity all verified.')
out={'status':'all checks passed','field':'QQ',
 'resultant_degree':122,'factor_degrees_powers':[(z['degree'],z['power']) for z in plane['resultant_factors']],
 'unrestricted_affine_intersection_bound':126,
 'octic_branches_excluded':results,
 'source_sha256':hashlib.sha256(source_path.read_bytes()).hexdigest(),
 'even_source_sha256':hashlib.sha256(even_path.read_bytes()).hexdigest(),
 'scope':'Conditional on parent-certified necessary equations and open factors. No univariate factor has been silently removed; this file excludes only the two degree8 branches.',
 'no_groebner_method_or_numberfield_used_by_verifier':True}
(ROOT/'generic_elimination_verification_summary.json').write_text(json.dumps(out,indent=2)+'\n')
