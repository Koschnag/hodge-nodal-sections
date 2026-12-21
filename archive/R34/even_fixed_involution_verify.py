#!/usr/bin/env python3
"""Exact R34 certificate for the even-fixed double-pair involution case."""
import json
from pathlib import Path
import sympy as s

U,V,D,a,b,c,d,e,delta=s.symbols('U V D a b c d e delta')
R=a*U**2+b*U*V+c*V**2
T=d*U+e*V
A=V**5+10*V**3*R+5*V*R**2
B=T**5+10*T**3*R+5*T*R**2
P=U*(V**2-R)*(T**2-R)

assert s.rem(s.expand((V+D)**5+(V-D)**5-2*A),D**2-R,D)==0
assert s.rem(s.expand((T+D)**5+(T-D)**5-2*B),D**2-R,D)==0
assert s.rem(s.expand(U*(V+D)*(V-D)*(T+D)*(T-D)-P),D**2-R,D)==0
assert s.expand(A.subs(U,0)-(1+10*c+5*c**2)*V**5)==0
assert s.expand(B.subs(U,0)-e*(e**4+10*c*e**2+5*c**2)*V**5)==0
assert s.rem(s.expand(e*(e**4+10*c*e**2+5*c**2)-e*(e**2-1)*(e**2-5*c**2)),5*c**2+10*c+1,c)==0

ap=s.Poly(A,U,V);pp=s.Poly(P,U,V)
ac=[10*b*(1+c),10*a*(1+c)+5*b*b,10*a*b,5*a*a]
pc=[(1-c)*(e*e-c),2*d*e*(1-c)-b*(1+e*e-2*c),
    (1-c)*d*d-2*b*d*e+b*b-a*(1+e*e-2*c),-b*d*d+2*a*b-2*a*d*e]
for j in range(1,5):
 assert s.expand(ap.coeff_monomial(U**j*V**(5-j))-ac[j-1])==0
 assert s.expand(pp.coeff_monomial(U**j*V**(5-j))-pc[j-1])==0

r=s.sqrt(5)
cv=-1+2*r/5
assert s.simplify(5*cv**2+10*cv+1)==0
assert s.simplify(1+cv)!=0
expected=[(1175+525*r)/8,225+100*r,150+50*r]
norms=[s.Rational(625,16),s.Integer(625),s.Integer(10000)]
records=[]
for case,ev,res_expected,norm_expected in zip(['zero','one','golden'],[s.Integer(0),s.Integer(1),2-r],expected,norms):
 assert s.simplify(ev*(ev**2-1)*(ev**2-5*cv**2))==0
 de=s.simplify((1-cv)*(ev*ev-cv)/(10*(1+cv)))
 assert de!=0
 av=s.simplify((2*d*ev*(1-cv)-(1+ev*ev-2*cv)-5*de)/(10*de*(1+cv)))
 point={a:av,b:1,c:cv,e:ev,delta:de}
 assert s.simplify((pc[0]-delta*ac[0]).subs(point))==0
 assert s.simplify((pc[1]-delta*ac[1]).subs(point))==0
 E3=s.Poly(s.expand((pc[2]-delta*ac[2]).subs(point)),d,extension=r)
 E4=s.Poly(s.expand((pc[3]-delta*ac[3]).subs(point)),d,extension=r)
 res=s.simplify(s.resultant(E3.as_expr(),E4.as_expr(),d))
 assert s.simplify(res-res_expected)==0
 conjugate=res.xreplace({r:-r})
 norm=s.simplify(res*conjugate)
 assert norm==norm_expected and norm!=0
 assert s.gcd(E3,E4).degree()==0
 records.append({'case':case,'c':str(cv),'e':str(ev),'delta':str(de),'a':str(av),
  'E3':str(E3.as_expr()),'E4':str(E4.as_expr()),'resultant':str(res),'norm':str(norm)})

cert={'status':'all exact assertions passed','sympy_version':s.__version__,
 'normalization':'U,V are a basis of the even quadratic space; arbitrary nonsingular R=D^2 is retained. No GL2-on-quotient lift is assumed.',
 'cases':records,
 'conclusion':'No full-support five-form rank4 pure-power configuration with ten distinct roots and product in its span admits a shape involution acting as two pairs with even fixed form.',
 'limits':'No global absence conclusion for the full-support five-form stratum without a shape involution; no Chow theorem or formal proof-assistant verification.'}
Path(__file__).with_name('even_fixed_involution_certificate.json').write_text(json.dumps(cert,indent=2)+'\n')
print('PASS: exhaustive even-fixed double-pair cases; exact pair expansions, coefficient reductions, three nonzero resultants and norms.')
for rec in records:print(rec['case'],rec['resultant'],'norm',rec['norm'])
