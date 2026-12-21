#!/usr/bin/env python3
"""Check five direct rational polynomial identities, without Groebner methods.

Each certificate states c+e = sum_i multiplier_i * generator_i in QQ[B,c,e,d].
The first seven generators are reconstructed from the original five forms.
The last is Phi_5(d).  No external input, numerical approximation or extension
field arithmetic is needed by this verifier.
"""
from pathlib import Path
import json, hashlib, time
import sympy as s
ROOT=Path(__file__).parent
x,y,b,c,d,e,h,B=s.symbols('x y b c d e h B')
forms=[x*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,
       x*x+c*x*y+d*y*y,x*x+e*x*y+h*y*y]
def col(poly):
 p=s.Poly(poly,x,y)
 return s.Matrix([p.coeff_monomial(x**(10-j)*y**j) for j in range(11)])
M=s.Matrix.hstack(*(col(f**5) for f in forms))
P=col(s.prod(forms))
J=M.extract([0,1,2],[1,2,3])
delta=s.factor(J.det())
assert s.expand(delta-50*b*(2*b*b-2*c*c-d+1))==0
v=J.adjugate()*P.extract([0,1,2],[0])
res=delta*P-M[:,1:4]*v
assert all(s.expand(res[j])==0 for j in [0,1,2])
assert s.factor(res[10])==10*b*(c+e)*(d-1)*(d**4+d**3+d**2+d+1)
# Necessity does not use delta != 0: for an existing representation with
# coefficient of f4^5 set to zero using a full relation, P_R = J lambda.
l1,l2,l3=s.symbols('l1 l2 l3')
lam=s.Matrix([l1,l2,l3])
assert all(s.expand(z)==0 for z in J.adjugate()*J*lam-delta*lam)
raw=[]
for j in [3,4,6,7,8,9,10]:
 p=s.Poly(s.cancel(res[j]/b),b,c,d,e,h)
 expression=0
 for mon,co in p.terms():
  assert mon[0]%2==0
  expression+=co*B**(mon[0]//2)*c**mon[1]*d**mon[2]*e**mon[3]*h**mon[4]
 raw.append(s.Poly(expression,B,c,d,e,h).primitive()[1].as_expr())
phi=sum(d**j for j in range(5))
assert s.expand((d-1)*phi-(d**5-1))==0
results=[]
for k in range(5):
 path=ROOT/f'cyclo_k{k}_compact.json'
 cert=json.loads(path.read_text())
 assert cert['k']==k and cert['target']=='c + e'
 expected=[s.rem(s.expand(p.subs(h,d**k)),phi,d) for p in raw]+[phi]
 recorded=[s.sympify(q) for q in cert['generators']]
 assert len(recorded)==8
 assert all(s.Poly(a-z,B,c,e,d).is_zero for a,z in zip(expected,recorded))
 multipliers=[s.sympify(q) for q in cert['multipliers']]
 assert len(multipliers)==8
 # Direct multiply, add, compare coefficients -- this is the actual certificate.
 identity=s.Poly(sum(a*g for a,g in zip(multipliers,recorded))-c-e,B,c,e,d)
 assert identity.is_zero
 results.append({'k':k,'h':str(d**k),'identity_verified':True,
                 'file':path.name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
                 'multiplier_terms':cert['multiplier_terms'],
                 'max_multiplier_total_degree':cert['max_multiplier_total_degree']})
 print(f'k={k}: c+e identity verified exactly over QQ; {cert["multiplier_terms"]} multiplier terms.')
out={'status':'all five direct polynomial identities verified','field':'QQ',
     'forms':list(map(str,forms)),'delta':str(delta),
     'product_last_residual':str(s.factor(res[10])),
     'schur_necessity_without_inverting_delta_verified':True,
     'certificate_scope':'If d is a primitive fifth root and h^5=1, the necessary product Schur residuals imply c+e=0. Coefficients and all identities are rational. This is a necessary-condition exclusion certificate, not a witness of existence.',
     'cases':results}
(ROOT/'cyclotomic_verification_summary.json').write_text(json.dumps(out,indent=2)+'\n')
print('All source residuals reconstructed directly from the five forms. No Groebner call used.')
