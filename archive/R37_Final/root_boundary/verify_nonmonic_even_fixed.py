#!/usr/bin/env python3
"""Independent exact audit of the remaining nonmonic even-fixed chart.
No Groebner computation, numerical approximation or previous certificates.
"""
from pathlib import Path
import json, hashlib
import sympy as s
ROOT=Path(__file__).parent
x,y,U,V,z,a,b,c,e,B,C,E=s.symbols('x y U V z a b c e B C E')
forms=[x*x+a*y*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,
       x*x+c*x*y,x*y+e*y*y]
H1=5*(U+V)**4+10*B*(U+V)**2*U*V+B*B*U*U*V*V
H3=5*U**4+10*C*U**3*V+C*C*U*U*V*V
H4=U*U*V*V+10*E*U*V**3+5*E*E*V**4
expected=[0,b*H1,-b*H1,c*H3,H4]
for form,odd in zip(forms,expected):
 actual=s.expand((form**5-(form.subs(x,-x))**5)/2)
 target=(x*y*odd).subs({U:x*x,V:y*y,B:b*b,C:c*c,E:e*e})
 assert s.expand(actual-target)==0
Q=(U+V)**2-B*U*V
P=s.prod(forms)
Podd=s.expand((P-P.subs(x,-x))/2)
assert s.expand(Podd-(x*y*(U+a*V)*Q*(U+c*e*V)).subs({U:x*x,V:y*y,B:b*b}))==0
Peven=s.expand((P+P.subs(x,-x))/2)
assert s.expand(Peven-((c+e)*U*V*(U+a*V)*Q).subs({U:x*x,V:y*y,B:b*b}))==0
# Exact equations obtained after dividing the nonzero pure odd coefficient T.
# Leading and trailing rows have set r3*c/T=-1 and r4/T=-1/E².
rel=s.Poly(H1-H3-H4/(E*E),U,V)
coef=[s.factor(rel.coeff_monomial(U**(4-j)*V**j)) for j in range(5)]
assert coef[0]==0 and coef[4]==0
assert s.expand(coef[1]-10*(B+2-C))==0
assert s.cancel(coef[3]-10*(B+2-1/E))==0
f=B*B-12*B-22
assert s.cancel(coef[2].subs({C:B+2,E:1/(B+2)})+f)==0
# Product divisibility criterion from two exact linear remainders modulo Q.
q=Q.subs({U:z,V:1})
r1=s.rem(H1.subs({U:z,V:1}),q,z)
r3=s.rem(H3.subs({U:z,V:1}),q,z)
remmat=s.Matrix([[s.expand(r1).coeff(z),s.expand(r3).coeff(z)],
                 [r1.subs(z,0),r3.subs(z,0)]])
det=s.factor(remmat.det())
assert s.expand(det+80*B*B*(B+2*C-2))==0
g=3*B+2
assert s.expand((B+2*C-2).subs(C,B+2)-g)==0
assert s.expand((3*B-38)*g-9*f)==122
print('All five odd power components reconstructed and verified.')
print('Pure odd rows imply C=B+2, E(B+2)=1, B²−12B−22=0.')
print('Product odd component reconstructed and remainder determinant verified.')
print('Product implies 3B+2=0; exact identity ((3B−38)(3B+2)−9(B²−12B−22))/122=1.')
# Verify simple normal-form rescalings used in the coverage argument.
d=s.symbols('d')
monic_other=x*x+c*x*y+d*y*y
boundary=x*y+e*y*y
swapped_other=monic_other.xreplace({x:y,y:x})
swapped_boundary=boundary.xreplace({x:y,y:x})
assert s.expand(swapped_other/d-(x*x+(c/d)*x*y+(1/d)*y*y))==0
assert s.expand(swapped_boundary/e-(x*x+(1/e)*x*y))==0
assert s.expand(forms[0].xreplace({x:y,y:x})/a-(x*x+(1/a)*y*y))==0
assert forms[1].xreplace({x:y,y:x})==forms[1]
assert forms[2].xreplace({x:y,y:x})==forms[2]
print('Axis-swap monic normalization identities verified for a*d*e≠0.')
out={'status':'all exact identities verified','field':'QQ',
 'forms':list(map(str,forms)),
 'odd_quartics':list(map(str,[H1,H3,H4])),
 'product_odd_divided_by_xy':str((U+a*V)*Q*(U+c*e*V)),
 'normalized_pure_odd_coefficients':list(map(str,coef)),
 'necessary_f':str(f),'necessary_g':str(g),
 'remainder_determinant':str(det),
 'unit_identity':'((3*B-38)*(3*B+2)-9*(B**2-12*B-22))/122 = 1',
 'nonzero_factors_used':['b','c','e','r3','r4'],
 'coverage_scope':'Excludes the only genuinely remaining nonmonic chart after the complete monic case and the odd-fixed xy case have been established. Does not itself reprove those prior cases.',
 'no_groebner_or_numeric_method':True}
(ROOT/'nonmonic_even_fixed_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
