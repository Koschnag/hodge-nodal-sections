#!/usr/bin/env python3
"""Exact R29-M certificate for Delta=0 away from x=y=1-t.
Reconstructs F=Q*C directly and uses only necessary adjugate equations,
including at singular second reconstruction matrices. Requires Python+SymPy.
"""
import json
from pathlib import Path
import sympy as s
x,t,c,b,e1,e2,r=s.symbols('x t c b e1 e2 r')
rel=t*t-3*t+1

def red(expr):
    n,d=s.cancel(expr).as_numer_denom()
    assert not d.has(t), 'Unexpected denominator involving the algebraic parameter'
    return s.factor(s.rem(n,rel,t)/d)

y=t/x
p=-16*(x-1)*(x-t)/x
cs=[-80-x*c,c,None,None]
cs[2]=red((-160+5*p+80*y+(t-1)*c)/x)
cs[3]=red(-80-y*cs[2])
A=red(16+x*cs[0]);B=red(16+y*cs[3])
S,T,Z=s.symbols('S T Z')
Q=x*S**2+S*T+y*T**2+b*Z**2
C=cs[0]*S**3+cs[1]*S**2*T+cs[2]*S*T**2+cs[3]*T**3+Z**2*(e1*S+e2*T)
Ffull=A*(S**5+10*r*S**3*Z**2+5*r**2*S*Z**4)+B*(T**5+10*T**3*Z**2+5*T*Z**4)-16*(S+T)**5+5*p*(S+T)*(S**2-r*Z**2)*(T**2-Z**2)
err=s.Poly(Q*C-Ffull,S,T,Z)
for i in range(6):
    assert red(err.coeff_monomial(S**(5-i)*T**i))==0
D2=[red(err.coeff_monomial(S**(3-i)*T**i*Z**2)) for i in range(4)]
L,R=s.linear_eq_to_matrix(D2,[b,e1,e2,r])
expected=s.Matrix([[cs[0],x,0,-10*A],[cs[1],1,x,0],[cs[2],y,1,5*p],[cs[3],0,y,5*p]])
assert all(red(a-bb)==0 for a,bb in zip(L,expected))
assert all(red(a-bb)==0 for a,bb in zip(R,s.Matrix([-5*p,-5*p,0,10*B])))
assert red(err.coeff_monomial(S*Z**4)-(b*e1-5*A*r**2-5*p*r))==0
assert red(err.coeff_monomial(T*Z**4)-(b*e2-5*B-5*p*r))==0
theta=red(L.det(method='domain-ge'))
N=[]
for j in range(4):
    M=L.copy();M[:,j]=R;N.append(red(M.det(method='domain-ge')))
f=red(N[0]*N[1]-5*A*N[3]**2-5*p*N[3]*theta)
g=red(N[0]*N[2]-5*B*theta**2-5*p*N[3]*theta)
assert s.degree(f,c)==s.degree(g,c)==5
assert red(s.Poly(f,c).LC()+7500*t**5/x**2)==0
assert red(s.Poly(g,c).LC()+7500*(t-1)*t**5/x**3)==0
assert s.gcd(t,rel)==1
# Polynomialize by units on x != 0. No solution is removed.
P=red(x**6*f/2500);H=red(-x**7*g/2500)
s.Poly(P,c,x,t,domain=s.QQ);s.Poly(H,c,x,t,domain=s.QQ)
K=s.QQ.algebraic_field(s.sqrt(5));tplus=(3+s.sqrt(5))/2
PF=s.Poly(P.subs(t,tplus),c,x,domain=K)
PG=s.Poly(H.subs(t,tplus),c,x,domain=K)
resultant=PF.resultant(PG)
assert resultant.degree()==92
monic=resultant.monic()
unit,factors=monic.factor_list()
product=s.Poly(unit,x,domain=K)
for h,m in factors: product*=h**m
assert product==monic
expected_linear=[(0,13),(s.Rational(3,4),1),(4*tplus/3,1),(1,4),(tplus,4),(tplus-1,7)]
remaining=list(factors)
for root,m in expected_linear:
    fac=s.Poly(x-root,x,domain=K)
    assert (fac,m) in remaining
    remaining.remove((fac,m))
assert sorted((h.degree(),m) for h,m in remaining)==[(10,4),(22,1)]
# All nonzero projection candidates, counted without multiplicity: <=37.
nonzero_x_bound=sum(h.degree() for h,m in factors if h!=s.Poly(x,x,domain=K))
assert nonzero_x_bound==37
cert={
 'status':'all exact assertions passed',
 'coefficient_field':'QQ[t]/(t^2-3*t+1), both complex embeddings',
 'assumptions':['x!=0','x+t-1!=0','A*B!=0 for eta conclusion'],
 'p':str(p),'cubic_coefficients':[str(a) for a in cs],
 'A':str(A),'B':str(B),
 'L':[[str(L[i,j]) for j in range(4)] for i in range(4)],'R':[str(a) for a in R],
 'theta':str(theta),'cramer_numerators':[str(a) for a in N],
 'f':str(f),'g':str(g),
 'f_leading':'-7500*t**5/x**2','g_leading':'-7500*(t-1)*t**5/x**3',
 'P':str(P),'H':str(H),
 'resultant_degree':int(resultant.degree()),
 'resultant_leading':str(resultant.LC()),
 'resultant':str(resultant.as_expr()),
 'monic_resultant_factors':[{'polynomial':str(h.as_expr()),'multiplicity':m} for h,m in factors],
 'nonzero_x_bound_per_t':nonzero_x_bound,
 'xc_bound_per_t':nonzero_x_bound*5,
 'conclusion':'Finitely many (x,c), hence finitely many (A,B,p), even if theta=0 and (b,r,e1,e2) vary. This is a necessary-candidate calculation, not sufficiency.'
}
path=Path(__file__).with_name('generic_certificate.json')
path.write_text(json.dumps(cert,indent=2)+'\n')
print(json.dumps({'status':cert['status'],'output':str(path),'resultant_degree':92,'nonzero_x_bound_per_t':37,'xc_bound_per_t':185}))
