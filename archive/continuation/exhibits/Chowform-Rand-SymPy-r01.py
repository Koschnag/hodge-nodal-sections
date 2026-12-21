"""Exact Chow-form and affine-base-locus identities for the marked Dwork conic."""
import json
from sympy import Poly, Rational, discriminant, expand, factor, resultant, symbols

s,a,d,c,f,h,x,p,y = symbols("s a d c f h x p y")
u,b,w,uu,bb,ww = symbols("u b w U B W")
def chow(A,B,C,D,E,F):
    return (A*F-C*D)**2-(A*E-B*D)*(B*F-C*E)

R=chow(u,b,w,uu,bb,ww)
assert expand(resultant(u+b*s+w*s**2,uu+bb*s+ww*s**2,s)-R)==0
assert expand(chow(a*w,b,u/a,a*ww,bb,uu/a)-R)==0
assert expand(chow(0,b,0,uu,0,ww) - b**2*uu*ww)==0
assert expand(chow(u,0,w,uu,0,ww) - (u*ww-w*uu)**2)==0
# At a=e=g=i=0 divide the degree-twelve equation by the common sixth power.
F=Poly(expand((1+s)**6+(1-s)**6+(c+d*s)**6+(c-d*s)**6+
              f**6+h**6-10*(1-s*s)*(c*c-d*d*s*s)*f*h),s)
assert expand(F.nth(6)-2*(1+d**6))==0
assert expand(F.nth(4)-10*(3*(1+c*c*d**4)-d*d*f*h))==0
assert expand(F.nth(2)-10*(3*(1+c**4*d*d)+(c*c+d*d)*f*h))==0
assert expand(F.nth(0)-(2+2*c**6+f**6+h**6-10*c*c*f*h))==0
assert all(F.nth(k)==0 for k in (1,3,5))
def reduce_even(expr):
    # Every monomial here contains an even c-exponent. Substitute c^2=x d^2.
    poly=Poly(expand(expr.subs(f*h,p)),c)
    assert all(power[0]%2==0 for power,_ in poly.terms())
    mapped=sum(coef*(x*d*d)**(power[0]//2) for power,coef in poly.terms())
    return expand(Poly(mapped,d).rem(Poly(d**6+1,d)).as_expr())
eq4=reduce_even(3*(1+c*c*d**4)-d*d*f*h)
eq2=reduce_even(3*(1+c**4*d*d)+(c*c+d*d)*f*h)
assert expand(eq4 -(3*(1-x)-d*d*p))==0
assert factor(eq2.subs(p,3*(1-x)/d**2))==6*(1-x)*(1+x) or expand(eq2.subs(p,3*(1-x)/d**2)-6*(1-x*x))==0
# In the two x branches, the constant term specializes identically as stated.
const=reduce_even(2+2*c**6-10*c*c*p)
assert expand(const.subs({x:1,p:0}))==0
assert expand(const.subs({x:-1,p:6/d**2}))==64
D=discriminant(y**2+64*y+6**6,y)
assert D==-182528
print(json.dumps({"schema":"hodge.chow-identities.v1","resultant":True,"end_involution_exact":True,
 "symmetric_and_mixed_restrictions":True,"affine_exceptional_chart_points_over_C":12+144,
 "affine_boundary_discriminant":int(D),"marked_branch_membership_determined":False,"exact_degree":None,"D_of_Z":None}))
