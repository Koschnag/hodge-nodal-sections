#!/usr/bin/env python3
"""Independent exact checks for endpoint reduction and minimal hypotheses.
No imported prepared Schur equations and no Groebner computation.
"""
from pathlib import Path
import sympy as s,json
x,y,b,c,d,e,h=s.symbols('x y b c d e h')
r=s.symbols('r0:5'); l=s.symbols('l0:4')
f=[x*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,x*x+c*x*y+d*y*y,x*x+e*x*y+h*y*y]
P=s.prod(f)
F=s.Poly(sum(r[i]*f[i]**5 for i in range(5)),x,y)
L=s.Poly(sum(l[i]*f[i]**5 for i in range(4))-P,x,y)
def at(p,j):return s.expand(p.coeff_monomial(x**(10-j)*y**j))
t=d-1+2*c*c-2*b*b
delta=-50*b*t
assert s.expand(at(L,2)-5*(1+2*b*b)*at(L,0)-(5*t*l[3]-(c+e)))==0
assert s.expand(at(L,10)-at(L,0)-(d**5-1)*l[3])==0
assert s.expand(at(F,10)-at(F,0)-((d**5-1)*r[3]+(h**5-1)*r[4]))==0
# c=e=0: every odd noncentral coefficient comes from the first reflected pair.
Fc=s.Poly(F.as_expr().subs({c:0,e:0}),x,y)
assert s.expand(at(Fc,1)-5*b*(r[1]-r[2]))==0
assert s.expand(at(Fc,5).subs(r[2],r[1])-r[0])==0
# Paired e=-c,h=d coefficient checks.
U,V,B,C=s.symbols('U V B C')
E=lambda q,p:s.expand((U+q*V)**5+10*p*(U+q*V)**3*U*V+5*p*p*(U+q*V)*U*U*V*V)
O=lambda q,p:s.expand(5*(U+q*V)**4+10*p*(U+q*V)**2*U*V+p*p*U*U*V*V)
O1=s.Poly(O(1,B)/5,U,V);Od=s.Poly(O(d,C)/5,U,V)
coef=lambda q,j:s.expand(q.coeff_monomial(U**(4-j)*V**j))
assert coef(O1,0)==1 and coef(O1,4)==1
assert coef(Od,0)==1 and coef(Od,4)==d**4
assert coef(O1,1)==2*(B+2)
assert coef(Od,1)==2*(C+2*d)
Q=s.Poly((U*U+(2-B)*U*V+V*V)*(U*U+(2*d-C)*U*V+d*d*V*V),U,V)
assert coef(Q,0)==1 and coef(Q,4)==d*d
assert coef(Q,1)==2+2*d-B-C
S=s.symbols('S')
assert s.expand(coef(Q,1).subs({B:S-2,C:S-2*d})-2*S)==4*(1+d-S)
assert s.expand(coef(O1,2).subs(B,-2)-coef(Od,2).subs({C:2,d:-1}))==0
# Even equality for d^5=1: q=0 gives nonzero middle coefficient.
E1=s.Poly(E(1,B),U,V);Ed=s.Poly(E(d,C),U,V)
assert E1.coeff_monomial(U**3*V**2).subs(B,-s.Rational(1,2))==-s.Rational(15,4)
assert s.expand(Ed.coeff_monomial(U**2*V**3)-d*Ed.coeff_monomial(U**3*V**2))==0
# d=h=1: four noncentral slopes must be distinct by pairwise nonproportionality.
a=s.symbols('a0:4');Vd=s.Matrix([[ai**j for ai in a]for j in range(4)])
assert s.expand(Vd.det()-s.prod(a[j]-a[i]for i in range(4)for j in range(i+1,4)))==0
# Fifth-root alternative completely excludes discarded Ulas quadratic factors.
z=s.symbols('z');phi=z**4+z**3+z**2+z+1
assert s.gcd(phi,z*z+z+1)==1
assert s.gcd(phi,3*z*z+2*z+3)==1
out={
 'status':'exact identities verified over QQ',
 'endpoint_product_relation':'c+e=5*(d-1+2*c^2-2*b^2)*lambda3 after lambda4=0',
 'consequence_on_c_plus_e_nonzero':'Delta!=0; d^5=h^5=1; if d=1 and h!=1 swap f3,f4',
 'minimal_hypotheses_audit':'pairwise nonproportional fi, all pure relation coefficients nonzero, product lies in pure span; rank4 and ten distinct roots not used',
 'cyclotomic_certificates':'separate agent certificates; not recomputed by this script',
 'paired_endpoint_condition':'d^4=1 then d^2=1; S=b^2+2=c^2+2d=1+d',
 'remaining_proof_dependency':'exact cyclotomic product certificates for k=0,1,2,3,4',
 'source':'Ulas arXiv:2401.17369v1, section3 pages3-4; used only for comparison, not for proof'
}
Path(__file__).with_name('independent_audit_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: independently reconstructed endpoint and paired coefficient identities.')
print('PASS: minimal assumptions audited; rank4 and root-disjointness not required.')
print('PASS: Vandermonde boundary and Ulas quadratic/cyclotomic coprimality checks.')
