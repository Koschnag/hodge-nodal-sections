"""Independent exact audit of the Delta=0 finite-locus argument.

This file reconstructs the coefficient equations directly.  It does not import
the parent agent's expressions, resultants, or certificates.
"""
import json
from pathlib import Path
import sympy as s

x, y, t, p, c = s.symbols('x y t p c')
q = t*t - 3*t + 1

def red(expr):
    n, d = s.cancel(expr).as_numer_denom()
    # All denominators in this audit are powers of x or rational constants.
    assert not d.has(t)
    return s.cancel(s.rem(n, q, t)/d)

M = s.Matrix([[1,x,0,0],[y,1,x,0],[0,y,1,x],[0,0,y,1]])
rhs = s.Matrix([-80,-160+5*p,-160+5*p,-80])
w = s.Matrix([[-y**3,y*y,x*y*y-y,1-2*x*y]])
delta = x*x*y*y-3*x*y+1
assert s.simplify(w*M-s.Matrix([[0,0,0,delta]])) == s.zeros(1,4)
assert M[:3,:3].det() == 1-2*x*y
assert s.rem((1-2*t)**2-(8*t-3),q,t) == 0
assert s.gcd(q,1-2*t)==1

# Compatibility, including the free-p exceptional point x=y=1-t.
compat = red((w*rhs)[0].subs(y,t/x))
compat_factored = 5*(2*t-1)*(x+t-1)*(p*x+16*(x-1)*(x-t))/x**3
assert red(compat-compat_factored)==0
assert s.rem(s.cancel(compat.subs(x,1-t)).as_numer_denom()[0],q,t) == 0

ys = t/x
cs = [-80-x*c,c,None,None]
cs[2] = red((-160+5*p-ys*cs[0]-cs[1])/x)
cs[3] = red(-80-ys*cs[2])
A, B = red(16+x*cs[0]), red(16+ys*cs[3])
L = s.Matrix([[cs[0],x,0,-10*A],[cs[1],1,x,0],
              [cs[2],ys,1,5*p],[cs[3],0,ys,5*p]])
R = s.Matrix([-5*p,-5*p,0,10*B])
leading = {}
for j, expected_degree in [(0,2),(1,3),(3,2)]:
    T=L.copy(); T[:,j]=R
    poly=s.Poly(red(T.det(method='domain-ge')),c)
    assert poly.degree()==expected_degree
    leading[j]=poly.LC()
f_lead=red(leading[0]*leading[1]-5*s.Poly(A,c).LC()*leading[3]**2)
assert red(f_lead+7500*t**5/x**2)==0
assert not f_lead.has(p)
assert s.gcd(q,55*t-21)==1

# An independent finite-field witness, constructed directly at t=5,x=2.
ell, t0, x0, y0, p0 = 11, 5, 2, 8, 2
# Rational coefficients here have only denominator powers of 2. Map each
# rational coefficient explicitly into GF(11).

def gfpoly(expr, variables=(c,)):
    pp=s.Poly(expr,*variables,domain=s.QQ)
    return s.Poly.from_dict({m:int(z.p)*pow(int(z.q),-1,ell)%ell
                            for m,z in pp.terms()},variables,modulus=ell)

cc=[gfpoly(z.subs({t:t0,x:x0,p:p0})).as_expr() for z in cs]
aa=gfpoly(A.subs({t:t0,x:x0,p:p0})).as_expr()
bb=gfpoly(B.subs({t:t0,x:x0,p:p0})).as_expr()
S,T,D0,b,e1,e2,r=s.symbols('S T D0 b e1 e2 r')
Q=x0*S*S+S*T+y0*T*T+b*D0*D0
C=cc[0]*S**3+cc[1]*S*S*T+cc[2]*S*T*T+cc[3]*T**3+D0**2*(e1*S+e2*T)
F=(aa*(S**5+10*r*S**3*D0**2+5*r*r*S*D0**4)
   +bb*(T**5+10*T**3*D0**2+5*T*D0**4)-16*(S+T)**5
   +5*p0*(S+T)*(S*S-r*D0*D0)*(T*T-D0*D0))
res=s.Poly(s.expand(Q*C-F),S,T,D0)
for k in range(6):
    assert gfpoly(res.coeff_monomial(S**(5-k)*T**k)).is_zero
eq2=[res.coeff_monomial(S**(3-k)*T**k*D0**2) for k in range(4)]
assert gfpoly(res.coeff_monomial(S*D0**4)-(b*e1-5*aa*r*r-5*p0*r),
              (c,b,e1,e2,r)).is_zero
assert gfpoly(res.coeff_monomial(T*D0**4)-(b*e2-5*bb-5*p0*r),
              (c,b,e1,e2,r)).is_zero
Lm,Rm=s.linear_eq_to_matrix(eq2,[b,e1,e2,r])
Lm=Lm.applyfunc(lambda z:gfpoly(z).as_expr())
Rm=Rm.applyfunc(lambda z:gfpoly(z).as_expr())
det=gfpoly(Lm.det()).as_expr()
Ns=[]
for j in range(4):
    Z=Lm.copy();Z[:,j]=Rm;Ns.append(gfpoly(Z.det()).as_expr())
ff=gfpoly(Ns[0]*Ns[1]-5*aa*Ns[3]**2-5*p0*Ns[3]*det)
gg=gfpoly(Ns[0]*Ns[2]-5*bb*det**2-5*p0*Ns[3]*det)
assert ff.degree()==gg.degree()==5
u,v,h=s.gcdex(ff,gg)
assert h==s.Poly(1,c,modulus=ell)
assert u*ff+v*gg==h
rr=int(s.resultant(ff.as_expr(),gg.as_expr(),c))%ell
assert rr==6

cert={
 'status':'passed',
 'correct_left_null_vector':[str(z) for z in w],
 'compatibility_factor':str(compat_factored),
 'leading_coefficients':{str(k):str(v) for k,v in leading.items()},
 'f_leading_coefficient':str(f_lead),
 'f_leading_simplification':'-7500*t**5/x**2',
 'finite_field':{'prime':ell,'t':t0,'x':x0,'y':y0,'p':p0,
                 'f':str(ff.as_expr()),'g':str(gg.as_expr()),
                 'bezout_u':str(u.as_expr()),'bezout_v':str(v.as_expr()),
                 'resultant':rr},
 'scope':'Generic Delta branches have finitely many (x,c), hence finitely many (A,B,p). The free-p exceptional point needs its separate resultant certificate.',
 'audit_correction':'An earlier message erroneously wrote y*(2*t-1) instead of y*(t-1) in the left null vector. This script checks the corrected identity directly.'
}
out=Path(__file__).with_name('audit_r29_certificate.json')
out.write_text(json.dumps(cert,indent=2)+'\n')
print(json.dumps(cert,indent=2))
