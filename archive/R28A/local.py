import json, sympy as s
from rand_check import K,xx,yy,ev,P,x,y
from pathlib import Path
j=json.loads(Path('result.json').read_text()); rem=s.Poly.from_dict({(i,k):int(c) for i,k,c in j['remaining_terms']},(x,y),domain=s.ZZ)
print('remaining value nonzero?', bool(ev(rem,(xx,yy))),flush=True)
for fac,e in j['factors']:
 print(fac,e,bool(ev(s.Poly(fac,x,y),(xx,yy))),flush=True)
coef,facs=s.factor_list(rem.as_expr()); print('factor degrees/multiplicities',[(s.Poly(f,x,y).total_degree(),m) for f,m in facs],flush=True)
for fac,e in facs:
 v=ev(s.Poly(fac,x,y),(xx,yy));print('other factor',s.Poly(fac,x,y).total_degree(),e,'nonzero?',bool(v),flush=True)
print('coefficient',coef)
Path('factorization.json').write_text(json.dumps({'remaining_constant':str(coef),'remaining_factors':[{'terms':[[i,k,str(c)] for (i,k),c in s.Poly(fac,x,y).terms()],'multiplicity':e,'rand_nonzero':bool(ev(s.Poly(fac,x,y),(xx,yy)))} for fac,e in facs], 'simple_factors_nonzero':{fac:bool(ev(s.Poly(fac,x,y),(xx,yy))) for fac,e in j['factors']}},indent=2))
