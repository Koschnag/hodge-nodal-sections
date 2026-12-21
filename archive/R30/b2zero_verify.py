#!/usr/bin/env python3
"""Exact certificate for the b2=0 chart of the stated Walcher conic ansatz.
Run: python3 b2zero_verify.py [certificate.json]
No numerical roots; no division by a reconstruction determinant.
"""
import json
from pathlib import Path
import sys
import sympy as s

y,p,b,r,e1,e2=s.symbols('y p b r e1 e2')
A=16+(5*p-160)/y+80/y**2
B=16+(5*p-160)*y+80*y**2
cs=[A-16,-80,-80/y,-160+5*p+80*y]
S,T,Z=s.symbols('S T Z')
Q=S*S+y*T*T+b*Z*Z
C=cs[0]*S**3+cs[1]*S*S*T+cs[2]*S*T*T+cs[3]*T**3+Z*Z*(e1*S+e2*T)
Ffull=A*(S**5+10*r*S**3*Z**2+5*r*r*S*Z**4)+B*(T**5+10*T**3*Z**2+5*T*Z**4)-16*(S+T)**5+5*p*(S+T)*(S*S-r*Z**2)*(T*T-Z**2)
err=s.Poly(Ffull-Q*C,S,T,Z)
for mon,coef in err.terms():
    if mon[2]==0:
        assert s.cancel(coef)==0
L=s.Matrix([[cs[0],1,0,-10*A],[cs[1],0,1,0],[cs[2],y,0,5*p],[cs[3],0,y,5*p]])
R=s.Matrix([-5*p,-5*p,0,10*B])
unknown=s.Matrix([b,e1,e2,r])
for j,mon in enumerate([(3,0,2),(2,1,2),(1,2,2),(0,3,2)]):
    assert s.cancel(err.coeff_monomial(mon)+(L*unknown-R)[j])==0
assert s.cancel(err.coeff_monomial((1,0,4))-(5*A*r*r+5*p*r-b*e1))==0
assert s.cancel(err.coeff_monomial((0,1,4))-(5*B+5*p*r-b*e2))==0
# Cramer relations are necessary also when theta=0. No inverse of L is used.
theta=s.factor(L.det())
nums=[]
for j in range(4):
    Lj=L.copy();Lj[:,j]=R;nums.append(s.factor(Lj.det()))
nb,n1,n2,nr=nums
f=s.cancel(nb*n1-5*A*nr*nr-5*p*nr*theta)
g=s.cancel(nb*n2-5*B*theta*theta-5*p*nr*theta)
F=s.Poly(s.cancel(-y**4*f/s.Integer(800000)),p,y,domain=s.ZZ).as_expr()
G=s.Poly(s.cancel(y**2*g/s.Integer(800000)),p,y,domain=s.ZZ).as_expr()
assert s.Poly(F,p).LC()==9*y**5
assert s.Poly(G,p).LC()==-9*y**3
factors=[y,y-1,y+1,y*y-10*y+5,y*y-3*y+1,5*y*y-10*y+1,23*y**6-50*y**5-32*y**4+149*y**3-32*y*y-50*y+23]
powers=[17,7,15,2,5,2,1]
claimed=s.Integer(2)**84*s.Integer(3)**8
for fac,n in zip(factors,powers):
    claimed*=fac**n
actual=s.resultant(F,G,p)
assert s.expand(actual-claimed)==0
# Independent exact specialization: recalculate the univariate Sylvester result.
check_at_two=s.resultant(F.subs(y,2),G.subs(y,2),p)
assert check_at_two==claimed.subs(y,2)
assert check_at_two!=0
certificate={
 'status':'all exact assertions passed',
 'assumptions':['characteristic zero','b2=0','smooth conic gives x*y*b != 0','normalize x=1','y!=0','A*B!=0 for eta conclusion'],
 'A':str(A),'B':str(B),'cubic_coefficients':[str(c) for c in cs],
 'L':[[str(L[i,j]) for j in range(4)] for i in range(4)],'R':[str(t) for t in R],
 'theta':str(theta),'cramer_numerators':[str(n) for n in nums],
 'f':str(f),'g':str(g),'normalizations':['F=-y^4*f/800000','G=y^2*g/800000'],
 'F':str(F),'G':str(G),'leading_F_in_p':str(s.Poly(F,p).LC()),'leading_G_in_p':str(s.Poly(G,p).LC()),
 'resultant_constant':'2^84*3^8','resultant_factors':[str(t) for t in factors],
 'resultant_multiplicities':powers,'resultant_at_y_2':str(check_at_two),
 'number_of_possible_nonzero_y_upper_bound':14,
 'number_of_possible_y_p_pairs_upper_bound':70,
 'conclusion':'Only finitely many (y,p), hence finitely many (A,B,p). For A*B!=0, eta^5=p^5/(A^2*B^2) has finite image. No component dominates a nonconstant eta base. Necessary candidates are not all asserted to be actual conics; positive fibres in b,r do not alter eta.'}
path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('b2zero_certificate.json')
tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(certificate,indent=2));tmp.replace(path)
print(json.dumps({'status':certificate['status'],'output':str(path),'F_p_degree':int(s.degree(F,p)),'G_p_degree':int(s.degree(G,p)),'resultant_y_degree':int(s.degree(actual,y)),'specialization_y2_nonzero':True}))
