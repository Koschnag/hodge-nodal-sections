import sympy as S, json
from pathlib import Path
x,y,w,a,c,e,r,d,t,s,k=S.symbols('x y w a c e r d t s k')
F=(-x-a*w/2)**5+(x-a*w/2)**5+(-y-c*w/2)**5+(y-c*w/2)**5+w**5-5*e*(a*a*w*w/4-x*x)*(c*c*w*w/4-y*y)*w
Lx=-S.Rational(5,2)*a**3+S.Rational(5,4)*e*c**2
Ly=-S.Rational(5,2)*c**3+S.Rational(5,4)*e*a**2
L0=1-(a**5+c**5+5*e*a*a*c*c)/16
assert S.expand(F-w*(-5*a*x**4-5*c*y**4-5*e*x*x*y*y+Lx*x*x*w*w+Ly*y*y*w*w+L0*w**4))==0
D=S.factor((Ly-r*Lx).subs(c,a*r*r))
assert S.expand(D+5*a*a*(r**5-1)*(2*a*r+e)/4)==0
# general exchanged pair: coefficient conditions; determinant and exceptional branch
Qp=x*x+r*y*y+t*w*w+d*x*y; Qm=Qp-2*d*x*y
assert S.expand(Qp*Qm-((x*x+r*y*y+t*w*w)**2-d*d*x*x*y*y))==0
mat=S.Matrix([[1,d/2,0],[d/2,r,0],[0,0,t]])
assert S.factor(mat.det().subs(d**2,2*r-e/a))==t*(2*a*r+e)/(4*a) or S.simplify(mat.det().subs(d**2,2*r-e/a)-t*(2*a*r+e)/(4*a))==0
P=64+5*e**2*a**3-40*e*a**4+12*a**5
T=a*(2*a-e)/8
# Direct factorization identity in normalized branch, reduce mod d^2 and P
res=S.expand(F.subs(c,a)+5*a*w*(Qp*Qm).subs({r:1,t:T}))
res=S.Poly(res,d).rem(S.Poly(d*d-2+e/a,d)).as_expr()
assert S.expand(res-w**5*P/64)==0
assert S.expand(P.subs(a,e/2)-(64-S.Rational(3,2)*e**5))==0
Pa=S.diff(P,a).subs(a,e/2).expand(); Pe=S.diff(P,e).subs(a,e/2).expand()
assert Pa==-S.Rational(25,2)*e**4
assert S.diff(P.subs(a,e/2),e)==-S.Rational(15,2)*e**4
# eta(s) branch count
eta=(k*s**5-1)/(5*s**6)
assert S.simplify(S.diff(eta,s)-(6-k*s**5)/(5*s**7))==0
J=5*e*s**6-k*s**5+1
assert S.expand(S.diff(J,s)-5*s**4*(6*e*s-k))==0
assert S.simplify(J.subs(s,k/(6*e))-1+k**6/(6**6*e**5))==0
assert S.simplify(S.diff(J,s,2).subs(s,k/(6*e)))!=0
# a=0,c=0 and isolated conic factorization
assert S.expand(F.subs({a:0,c:0})-w*(w**4-5*e*x*x*y*y))==0
# Kummer model: r0=a/e, independent polynomial in parameter
z=S.symbols('z'); assert S.expand(P.subs(a,z*e)-(64+e**5*z**3*(12*z*z-40*z+5)))==0
assert S.discriminant(12*z*z-40*z+5,z)==1360
# Independent factor check in uncentered coordinates via division, no centered expansion
u,v=S.symbols('u v'); B=a*a*(6+2*d)/8-e*a/8
U=u*u+v*v+d*u*v+a*(1+d/2)*(u+v)*w+B*w*w
assert S.expand(U.subs({u:x-a*w/2,v:y-a*w/2})-(x*x+y*y+d*x*y+T*w*w))==0
F2=(-u-a*w)**5+(-v-a*w)**5+u**5+v**5+w**5-5*e*(-u-a*w)*(-v-a*w)*u*v*w
R=S.Poly(S.expand(F2+5*a*w*U*U.subs(d,-d)),d).rem(S.Poly(d*d-2+e/a,d)).as_expr()
assert S.expand(R-P*w**5/64)==0
# Phase choices in group H: (1,lambda,1,lambda,lambda^-2), product 1, all fifth roots.
# exponent arithmetic modulo 5 verifies normalization a2'/a1' = r^2 * lambda, lambda=r^-2
assert (2-2)%5==0 and (2*(-2)+4)%5==0
cert={'status':'all assertions passed','sympy':S.__version__,'centered_relation':str(D),'normalized_residue':'w^5 P/64','P_at_a_eta_over_2':str(P.subs(a,e/2).expand()),'P_a_at_branch':str(Pa),'P_e_at_branch':str(Pe),'eta_derivative':str(S.factor(S.diff(eta,s))),'cover_critical_value_check':str(S.factor(J.subs(s,k/(6*e)))),'independent_uncentered_check':True,'scope':'polynomial identities only; geometric and valuation arguments in report'}
Path(__file__).with_name('hodge_r24_zertifikat.json').write_text(json.dumps(cert,indent=2)+'\n');print(json.dumps(cert,indent=2))
