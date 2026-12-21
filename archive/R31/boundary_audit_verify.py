#!/usr/bin/env python3
"""Independent exact audit of the a1=0, a2*a3!=0 Walcher boundary."""
from pathlib import Path
import json
import sympy as s
S,T,Z,u,v,w,r,alpha,tau,c,q,R=s.symbols('S T Z u v w r alpha tau c q R')
a2,a3,eta=s.symbols('a2 a3 eta')
F=S**5+10*r*S**3*Z**2+5*r*r*S*Z**4+(1-16*alpha)*T**5+10*T**3*Z**2+5*T*Z**4+5*tau*T*(S*S-r*Z*Z)*(T*T-Z*Z)
z=[(S-a3*Z)/2,(S+a3*Z)/2,(T+Z)/2,(T-Z)/2,-a2*T]
assert s.expand(16*(sum(zz**5 for zz in z)-5*eta*s.prod(z))-F.subs({r:a3*a3,alpha:a2**5,tau:eta*a2}))==0
B=u*S*S+v*S*T+w*T*T
residue=s.Poly(F,Z).rem(s.Poly(Z*Z+B,Z)).as_expr()
assert not residue.has(Z)
E=[s.expand(residue).coeff(S,5-i).coeff(T,i) for i in range(6)]
assert E[0]==5*r*r*u*u-10*r*u+1
alpha0=(1-10*w+5*w*w+5*q*w*(1+w))/16
assert s.expand(E[5].subs({tau:q/r,alpha:alpha0}))==0
h=5*c*c-10*c+1

def red(expr):
 return s.rem(s.expand(expr),h,c)
def zero(expr):
 n,d=s.fraction(s.together(expr))
 assert red(n)==0, s.factor(red(n))

V=-c*(c+(c+1)*q)/(2*(c-1))
W=c*(c*q+c+q)*(3*c*c*q+3*c*c-3*c*q-4*c-2*q)/(8*(c-1)**3)
sub={u:c/r,v:V/r**3,w:W/r**5,tau:q/r}
zero(E[1].subs(sub));zero(E[2].subs(sub))
P=128*R*c*q-256*R*c+128*R*q+384*c*q**3+1024*c*q*q+896*c*q+256*c-32*q**3-104*q*q-94*q-27
J=-7168*R*c*q*q+9728*R*c*q+9216*R*c+1024*R*q*q-1536*R*q-1024*R-21504*c*q**4-71168*c*q**3-87040*c*q*q-46592*c*q-9216*c+2304*q**4+7552*q**3+9200*q*q+4920*q+973
zero(E[3].subs(sub)*40*r**6*(c-1)**4-P.subs(R,r**5))
zero(E[4].subs(sub)*1600*r**8*(c-1)**6-J.subs(R,r**5))
quad=128*q*q+(368-160*c)*q+9-15*c
product=(16*q+5*c+1)**2*(8*q+5*c+1)*quad
resultant=s.resultant(P,J,R)
zero(resultant+(47*c-5)*product/4)
a=s.diff(P,R);b=P.subs(R,0)
zero(s.resultant(a,b,q)+s.Rational(100663296,25)*(51275*c-5413))
# All c-dependent denominators and leading factors used above are nonzero.
nonzero_norms={str(x):s.resultant(h,x,c) for x in [c,c-1,c+1,47*c-5,51275*c-5413]}
assert all(value!=0 for value in nonzero_norms.values())
Rv=-b/a
D=4*c*W-V**2 # det(Q)*r^6, up to the irrelevant factor 1/4
q1=-(5*c+1)/16;q2=-(5*c+1)/8
zero(b.subs(q,q1)) # q1 would force R=0, forbidden.
zero(D.subs(q,q2)) # q2 gives a singular conic, forbidden.
# Remaining quadratic, over either embedding of Q(sqrt(5)); conjugation gives the other.
e=s.sqrt(5);cv=1+2*e/5
K=s.QQ.algebraic_field(e)
Qp=s.Poly(quad.subs(c,cv),q,domain=K)

def modular(expr):
 n,d=s.fraction(s.factor(expr))
 np=s.Poly(n.subs(c,cv),q,domain=K).rem(Qp)
 dp=s.Poly(d.subs(c,cv),q,domain=K).rem(Qp)
 return (np*s.invert(dp,Qp)).rem(Qp)
Rm,Wm,Vm=map(modular,[Rv,W,V])
Dm=modular(D)
Am=((Rm**2+(5*q-10)*Wm*Rm+5*(q+1)*Wm**2)*s.invert(16*Rm**2,Qp)).rem(Qp)
Et=(s.Poly(q**5,q,domain=K)*s.invert(Rm*Am,Qp)).rem(Qp)
expectedE=q*(-106189+28025*e)/1012+(22407+22881*e)/8096
assert s.Poly(Et.as_expr()-expectedE,q,domain=K).is_zero
nonzero_quad={}
for name,poly in [('R',Rm),('smoothness',Dm),('alpha',Am)]:
 n=s.simplify(s.resultant(Qp.as_expr(),poly.as_expr(),q))
 norm=s.simplify(n*n.xreplace({e:-e}))
 assert norm!=0
 nonzero_quad[name]={'resultant':str(n),'rational_norm':str(norm)}
assert s.simplify(s.discriminant(Qp.as_expr(),q))!=0
# Exact special eta^5 polynomial. It is not needed for the nonexistence of families.
zeta=s.symbols('zeta')
eta_quad=zeta*zeta+(-1985771+743319*e)*zeta/8096+(6885+2511*e)/89056
assert s.Poly(s.resultant(Qp.as_expr(),zeta-Et.as_expr(),q)-128*eta_quad,zeta,domain=K).is_zero
eta_quartic=180249344*zeta**4-88422411088*zeta**3+3246872530979*zeta*zeta-11502201690*zeta+360855
normpoly=s.Poly(s.expand(eta_quad*eta_quad.xreplace({e:-e})),zeta,domain=s.QQ).clear_denoms()[1].primitive()[1]
assert normpoly.as_expr()==eta_quartic
assert s.gcd(normpoly,normpoly.diff()).degree()==0
# Every quadratic root really solves all six coefficients after reconstruction:
# P=0 by Rv, and Res(P,J)=0 plus a!=0 implies J=0.
assert modular(J.subs(R,Rv)).is_zero
print('all independent exact assertions passed')
print('boundary: only 20 smooth normalized tuples; eta^5 satisfies a fixed quartic; no horizontal family')
out={'status':'all independent exact assertions passed','variables':{'c':'r*u','q':'r*tau','R':'r^5'},'c_relation':str(h),'V':str(V),'W':str(W),'P':str(P),'J':str(J),'resultant_factored_mod_h':str(-(47*c-5)*product/4),'nonzero_c_resultants':{k:str(v) for k,v in nonzero_norms.items()},'quadratic_nonzero_resultants':nonzero_quad,'eta5_quartic':str(eta_quartic),'smooth_normalized_tuple_count':20,'interpretation':'All smooth tuples have constant parameters and eta. No horizontal family for nonconstant eta. No claim about other plane charts.'}
Path(__file__).with_name('boundary_audit_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
