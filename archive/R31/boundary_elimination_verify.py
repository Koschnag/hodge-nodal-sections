#!/usr/bin/env python3
"""Exact R31 boundary classification, independently derived via scaled coordinates.

All arithmetic is rational or in QQ(sqrt(5)); no floating point or Groebner
basis is used. Includes reconstruction, smoothness and the exact eta^5 locus.
"""
from pathlib import Path
import json
import sympy as s

X,T,Z,c,a2,eta=s.symbols('X T Z c a2 eta', nonzero=True)
q,h,w,lam,beta,alpha,k,D,z=s.symbols('q h w lam beta alpha k D z')
E=q**2-2*q+s.Rational(1,5)
def reduce_q(e):
    n,d=s.fraction(s.cancel(e))
    return s.factor(s.rem(s.rem(n,E,q)*s.invert(d,E,q),E,q))

# Independent original-coordinate derivation; here c=a3, S=cX.
zz=[c*(X-Z)/2,c*(X+Z)/2,(T+Z)/2,(T-Z)/2,-a2*T]
F=lam*(X**5+10*X**3*Z**2+5*X*Z**4)+(1-16*alpha)*T**5+10*T**3*Z**2+5*T*Z**4+5*beta*T*(X**2-Z**2)*(T**2-Z**2)
assert s.expand(16*(sum(zz_i**5 for zz_i in zz)-5*eta*s.prod(zz))-F.subs({lam:c**5,alpha:a2**5,beta:eta*a2*c**2}))==0
assert s.cancel((beta**5/(lam**2*alpha)).subs({lam:c**5,alpha:a2**5,beta:eta*a2*c**2})-eta**5)==0

# Direct remainder by Q=Z²+qX²+hXT+wT².
rem=s.Poly(s.expand(F).subs(Z**4,(q*X**2+h*X*T+w*T**2)**2).subs(Z**2,-q*X**2-h*X*T-w*T**2),X,T)
coeff=[rem.coeff_monomial(X**(5-j)*T**j) for j in range(6)]
assert s.expand(coeff[0]-lam*(5*q*q-10*q+1))==0
expected=[
    0,
    (15*q-1)*beta+10*(q-1)*h*lam+10*q-1,
    5*(h*((2*q+1)*beta+2*q)+lam*h*h+2*lam*(q-1)*w),
    5*((beta+1)*h*h+2*h*lam*w+((2*q+1)*beta+2*q)*w+(q+1)*beta-2*q),
    5*(h*(2*(beta+1)*w+beta-2)+lam*w*w),
    -16*alpha+5*(beta+1)*w*w+(5*beta-10)*w+1]
assert all(reduce_q(a-b)==0 for a,b in zip(coeff,expected))
assert s.gcd(E,(q-1)*(15*q-1)*q)==1

# Set k=lam*h, D=lam². Smoothness excludes k=0: then h=0 and
# coefficient X³T² forces w=0, so 4qw-h²=0.
b=reduce_q(-(10*(q-1)*k+10*q-1)/(15*q-1))
B=reduce_q((2*q+1)*b+2*q)
d=reduce_q(-k*(k+B)/(2*(q-1))) # D*w=d, using D !=0 only.
H=reduce_q((q+1)*b-2*q)
A=reduce_q((b+1)*k*k+(2*k+B)*d)
e=reduce_q(k*(b-2))
C=reduce_q(2*k*(b+1)*d+d*d)
# The remaining equations, after w=d/D, are H D+A=0 and e D+C=0.
assert reduce_q(((b+1)*k*k+D*((2*k+B)*w+H)-(H*D+A)).subs(w,d/D))==0
assert reduce_q(((k*(2*(b+1)*w+b-2)+D*w*w)*D-(e*D+C)).subs(w,d/D))==0
# No exceptional free-D fiber: e=0 and k!=0 imply beta=2, hence H=2.
assert reduce_q(H-(q+1)*(b-2))==2
C3=460800*k**3*q-872960*k**3+79600*k**2*q-150800*k**2+120*k*q-184*k-7*q+5
assert reduce_q(H*C-e*A+s.Rational(5,1024)*k*k*C3)==0
Q2=640*k*k+20*(41*q+1)*k+19-185*q
assert reduce_q(C3-(180*q-341)*(8*k-9*q+1)*Q2/2)==0
assert s.gcd(E,180*q-341)==1

# Linear component always singular; H is a unit here so reconstruction is unique.
ks=(9*q-1)/8
Hs=reduce_q(H.subs(k,ks))
assert s.gcd(E,s.fraction(Hs)[0])==1
Ds=reduce_q((-A/H).subs(k,ks))
ws=reduce_q((d.subs(k,ks))/Ds)
assert reduce_q(4*q*Ds*ws-ks*ks)==0
assert reduce_q(Ds+(65*q-7)/2048)==0
assert reduce_q(ws+2*(3*q-1))==0

# Quadratic component: explicit reconstruction and checks at BOTH q roots.
t=s.sqrt(5)
domain=s.QQ.algebraic_field(t)
Pz=180249344*z**4-88422411088*z**3+3246872530979*z**2-11502201690*z+360855
branch_polys=[]
records=[]
for sign in [1,-1]:
    q0=1+sign*2*t/5
    Q=s.Poly(Q2.subs(q,q0),k,domain=domain)
    def rr(f):
        n,den=s.fraction(s.cancel(f.subs(q,q0)))
        num=s.Poly(n,k,domain=domain)
        dp=s.Poly(den,k,domain=domain)
        return s.collect(s.expand((num*dp.invert(Q)).rem(Q).as_expr()),t)
    def unit(f):
        fp=s.Poly(rr(f),k,domain=domain)
        assert fp.gcd(Q).degree()==0
        return str(s.factor(s.resultant(Q.as_expr(),fp.as_expr(),k),extension=t))
    assert Q.gcd(Q.diff()).degree()==0
    unit(k);unit(H)
    bb=rr(b); DD=rr(-A/H); ww=rr(d/DD)
    aa=rr((5*(bb+1)*ww*ww+(5*bb-10)*ww+1)/16)
    # Direct coefficient conditions after multiplying by powers of lam.
    checked=[
        (15*q-1)*bb+10*(q-1)*k+10*q-1,
        k*((2*q+1)*bb+2*q)+k*k+2*DD*(q-1)*ww,
        (bb+1)*k*k+DD*(2*k*ww+((2*q+1)*bb+2*q)*ww+(q+1)*bb-2*q),
        k*(2*(bb+1)*ww+bb-2)+DD*ww*ww,
        -16*aa+5*(bb+1)*ww*ww+(5*bb-10)*ww+1]
    assert all(rr(v)==0 for v in checked)
    det=rr(4*q*DD*ww-k*k)
    units={name:unit(expr) for name,expr in [('beta',bb),('D',DD),('alpha',aa),('smoothness_numerator',det),('H',H)]}
    eta5=rr(bb**5/(DD*aa))
    Qz=z*z+(-s.Integer(1985771)+sign*743319*t)/8096*z+(6885+sign*2511*t)/89056
    assert rr(Qz.subs(z,eta5))==0
    assert rr(Pz.subs(z,eta5))==0
    resultant=s.Poly(s.resultant(Q.as_expr(),z-eta5,k),z,domain=domain).monic().as_expr()
    assert s.expand(resultant-Qz)==0
    branch_polys.append(Qz)
    records.append({'q':str(q0),'quadratic':str(Q.as_expr()),'beta':str(bb),'D':str(DD),'w':str(ww),'alpha':str(aa),'smoothness_numerator':str(det),'eta5':str(eta5),'eta5_polynomial':str(Qz),'unit_resultants':units})
assert s.expand(branch_polys[0]*branch_polys[1]-Pz/s.Integer(180249344))==0
assert s.gcd(Pz,s.diff(Pz,z))==1
assert s.gcd(Pz,z*(z-1))==1
cert={
 'status':'all exact assertions passed',
 'scope':'a1=0, a2*a3 != 0, smooth conics in the explicit original Walcher chart; a2=0 follows by pair exchange',
 'normalization':{'lambda':'a3^5','beta':'eta*a2*a3^2','alpha':'a2^5','q':'a3^2*u','h':'a3*v','D':'lambda^2','k':'lambda*h','eta5':'beta^5/(D*alpha)'},
 'q_equation':str(5*E),'beta':str(b),'D_w':str(d),
 'linear_equations':{'H':str(H),'A':str(A),'e':str(e),'C':str(C)},
 'resultant':'H*C-e*A = -5*k^2*C3/1024',
 'C3':str(C3),'factorization':'C3=(180*q-341)*(8*k-9*q+1)*Q2/2 modulo q^2-2q+1/5',
 'Q2':str(Q2),'singular_factor':'k=(9q-1)/8 gives 4*q*D*w-k^2=0',
 'eta5_polynomial':str(Pz),'eta5_polynomial_degree':4,'eta5_squarefree':True,
 'branches':records,
 'conclusion':'Exactly four nonzero eta^5 values (and twenty eta values) admit smooth conics in this boundary chart; none has eta^5=1. In particular no family exists over a nonconstant eta(s).',
 'sufficiency':'For each reconstructed (q,k,D,w,alpha,beta), choose a3 with a3^10=D, lambda=a3^5 and h=k/lambda. For each eta with eta^5=beta^5/(D*alpha), choose a2=beta/(eta*a3^2); then a2^5=alpha. Set u=q/a3^2,v=h/a3. The verified coefficient identities give F=Q*C and the verified unit determinant gives smoothness.'
}
path=Path(__file__).with_name('boundary_elimination_certificate.json')
path.write_text(json.dumps(cert,indent=2)+'\n')
print('PASS: original-coordinate normalization; all six remainder coefficients; no missed exceptional D fiber; singular linear factor; both smooth quadratic branches; exact eta^5 quartic and sufficiency.')
print('eta^5 polynomial:',Pz)
