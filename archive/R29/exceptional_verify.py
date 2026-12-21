#!/usr/bin/env python3
"""Exact Δ=0 exceptional-fibre certificate; no numerical algebra.
Run: python3 exceptional_verify.py [output_certificate.json]
Uses SymPy and QQ[q]/(q^2+q-1). All equalities are checked for both embeddings.
"""
import json
from pathlib import Path
import sys
import sympy as s
q,p,v,r,b,e1,e2=s.symbols('q p v r b e1 e2')
rel=q*q+q-1

def red(expr):
    n,d=s.fraction(s.cancel(expr))
    inv=s.invert(d,rel,q)
    return s.cancel(s.rem(s.expand(s.rem(n,rel,q)*inv),rel,q))

u=-(5*p+80*q)/2
w=s.Rational(5,2)*p*(q+1)-80*q-40
cs=[u+v,w-(q+1)*v,w+(q+1)*v,u-v]
A=red(16+q*cs[0])
B=red(16+q*cs[3])
S,T,D0=s.symbols('S T D0')
Q=q*S*S+S*T+q*T*T+b*D0*D0
C=cs[0]*S**3+cs[1]*S*S*T+cs[2]*S*T*T+cs[3]*T**3+D0*D0*(e1*S+e2*T)
Ffull=A*(S**5+10*r*S**3*D0**2+5*r*r*S*D0**4)+B*(T**5+10*T**3*D0**2+5*T*D0**4)-16*(S+T)**5+5*p*(S+T)*(S*S-r*D0**2)*(T*T-D0**2)
err=s.Poly(Ffull-Q*C,S,T,D0)
# The D0^0 equations hold identically; all other coefficients are direct inputs.
for mon,coef in err.terms():
    if mon[2]==0:
        assert red(coef)==0
L=s.Matrix([[cs[0],q,0,-10*A],[cs[1],1,q,0],[cs[2],q,1,5*p],[cs[3],0,q,5*p]])
R=s.Matrix([-5*p,-5*p,0,10*B])
unknown=s.Matrix([b,e1,e2,r])
for j,mon in enumerate([(3,0,2),(2,1,2),(1,2,2),(0,3,2)]):
    assert red(err.coeff_monomial(mon)+(L*unknown-R)[j])==0
assert red(err.coeff_monomial((1,0,4))-(5*A*r*r+5*p*r-b*e1))==0
assert red(err.coeff_monomial((0,1,4))-(5*B+5*p*r-b*e2))==0
# Cramer numerators used only as necessary relations, never divided through.
theta=red(L.det())
nums=[]
for j in range(4):
    Lj=L.copy(); Lj[:,j]=R; nums.append(red(Lj.det()))
nb,ne1,ne2,nr=nums
f=red(nb*ne1-5*A*nr*nr-5*p*nr*theta)
g=red(nb*ne2-5*B*theta*theta-5*p*nr*theta)
# f+g is even, (f-g)/v is even. Split without losing the v=0 case.
z=s.symbols('z')
feven=s.Poly((f+g)/625,v)
geven=s.Poly(s.cancel((f-g)/(1250*v)),v)
assert all(m[0]%2==0 for m,c in feven.terms()+geven.terms())
F=sum(c*z**(m[0]//2) for m,c in feven.terms())
G=sum(c*z**(m[0]//2) for m,c in geven.terms())
assert red(s.Poly(G,z).LC()-12*(2*q-1))==0
assert s.gcd(12*(2*q-1),rel)==1
Cres=26002401792-42072847872*q
K1=p-s.Rational(352,31)+s.Rational(608,31)*q
K2=p-s.Rational(16,3)+8*q
K3=p**3+(-s.Rational(250353,2081)+s.Rational(502110,2081)*q)*p**2+(s.Rational(11750208,2081)-s.Rational(19143200,2081)*q)*p-s.Rational(156024576,2081)+s.Rational(252488960,2081)*q
assert s.gcd(Cres,rel)==1
resultant=red(s.resultant(F,G,z))
assert red(resultant-Cres*p*p*K1**4*K2*K3)==0
CF=-29475+46980*q
L1=p-s.Rational(256,31)+s.Rational(400,31)*q
L2=p**2+(-s.Rational(22976,739)+s.Rational(14624,739)*q)*p+s.Rational(170752,739)-s.Rational(265984,739)*q
assert s.gcd(CF,rel)==1
assert red(F.subs(z,0)-CF*L1*K2**2*L2)==0
certificate={
 'status':'all exact assertions passed',
 'coefficient_field':'QQ[q]/(q^2+q-1), either embedding into C',
 'relation':str(rel),'A':str(A),'B':str(B),
 'cubic_coefficients':[str(x) for x in cs],
 'L':[[str(L[i,j]) for j in range(4)] for i in range(4)],'R':[str(t) for t in R],
 'theta':str(theta),'cramer_numerators':[str(n) for n in nums],
 'f':str(f),'g':str(g),'F':str(F),'G':str(G),
 'splitting':['f+g=625*F(p,v^2)','f-g=1250*v*G(p,v^2)'],
 'resultant_constant':str(Cres),'resultant_factors':[str(p),str(K1),str(K2),str(K3)],
 'resultant_multiplicities':[2,4,1,1],
 'resultant_raw':str(resultant),
 'v_zero_constant':str(CF),'v_zero_factors':[str(L1),str(K2),str(L2)],
 'v_zero_multiplicities':[1,2,1],
 'G_leading_z':str(s.Poly(G,z).LC()),
 'conclusion':'Finite (p,v) for each q, hence finite (A,B,p). For AB!=0, eta^5=p^5/(A^2*B^2), so no component dominates a nonconstant eta base. No assertion that all finite candidates are actual conics.'}
path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('exceptional_certificate.json')
tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(certificate,indent=2));tmp.replace(path)
print(json.dumps({'status':certificate['status'],'output':str(path),'p_nonzero_v_resultant_degree':int(s.degree(resultant,p)),'v_zero_polynomial_degree':int(s.degree(F.subs(z,0),p)),'G_degree_z':int(s.degree(G,z)),'finite_pairs_upper_bound_per_q':28}))
