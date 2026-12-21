import json
import sympy as sp

r,x,H=sp.symbols('r x H')
B=sp.Rational(10,3)
u,w,q=2*B-3*r,B-r,3*r-B
crit=sp.Poly(B**2*u**2*w*q**2*r-4*u*q-(q-r)*(q**3*r-u**3*w),r,domain=sp.QQ).monic()
assert crit.degree()==6 and crit.is_sqf
def red(a):
 num,den=sp.fraction(sp.cancel(a))
 return sp.Poly(num,r,domain=sp.QQ).rem(crit).mul(sp.invert(sp.Poly(den,r,domain=sp.QQ),crit)).rem(crit).as_expr()
def redx(a):
 a=sp.cancel(a)
 num,den=sp.fraction(a)
 Q=sp.Poly(x*x-B*x+T,x,domain=sp.QQ.frac_field(r))
 return sp.Poly(num,x,domain=Q.domain).rem(Q).mul(sp.invert(sp.Poly(den,x,domain=Q.domain),Q)).rem(Q).as_expr()
T=red(1/(u*w*q*r))
J=red(-q/(u*u*w))
assert red(B*B-4*T)!=0
assert sp.Poly(red(B*B-4*T),r,domain=sp.QQ).gcd(crit).degree()==0
# No zero denominators x-J or T-xJ after elimination.
assert sp.Poly(red(J*J-B*J+T),r,domain=sp.QQ).gcd(crit).degree()==0
# alpha^2=(T-xJ)^2/(T(x-J)^2), and conjugation x -> B-x inverts it.
d=redx((T-x*J)**2/(T*(x-J)**2))
norm=redx(d*d.subs(x,B-x))
assert all(red(a-(1 if b[0]==0 else 0))==0 for b,a in sp.Poly(norm,x).terms())
tt=redx(d+d.subs(x,B-x))
pp=sp.Poly(tt,x)
assert all(red(c0)==0 for j,c0 in pp.terms() if j[0]!=0)
hh=red(pp.coeff_monomial(1))
res=sp.Poly(sp.resultant(crit.as_expr(),H-hh,r),H,domain=sp.QQ).monic()
factors=res.sqf_list()[1]
assert res.degree()==6 and len(factors)==1
alpha_invariants,multiplicity=factors[0]
assert alpha_invariants.degree()==3 and multiplicity==2
assert alpha_invariants.eval(2)!=0 and alpha_invariants.eval(-2)!=0
assert crit.eval(B/2)!=0
assert red(hh-hh.subs(r,B-r))==0
assert sp.Poly(crit.as_expr().subs(r,B-r),r).monic()==crit
centers=[str(sp.factor(crit.as_expr())),str(sp.factor(alpha_invariants.clear_denoms()[1].as_expr()))]
print(json.dumps({"critical_r_degree":6,"distinct_critical_r":True,
 "distinct_alpha_invariants":3,"distinct_finite_alpha":12,"nodes_per_exceptional_alpha":2,"all_nodes_ordinary":True,
 "critical_polynomial":centers[0],"alpha_invariant_polynomial":centers[1]},sort_keys=True))
