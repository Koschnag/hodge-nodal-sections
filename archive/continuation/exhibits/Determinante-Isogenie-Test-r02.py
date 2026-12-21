"""Exact controls for Notiz 8152 and for the degree-two elliptic graph. Python 3, SymPy."""
from fractions import Fraction
from itertools import permutations
import sympy as sp
from sympy.polys.rings import ring

def sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1, len(p)))

def poly_det(rows, R):
    ans = R.zero
    for p in permutations(range(len(rows))):
        term = R.one
        for i,j in enumerate(p):
            if not rows[i][j]:
                break
            term *= rows[i][j]
        else:
            ans += sign(p)*term
    return ans

def invariant_coefficient(P, degree_step, c):
    out = P.ring.domain.zero
    for powers, coeff in P.items():
        r = powers[0] % 6
        if sum(powers) != 6*degree_step:
            raise ValueError("unexpected degree")
        if all(e % 6 == r for e in powers):
            out += coeff*c**(degree_step-r)
    return out

def ci_controls():
    R, *x = ring("x,y,z,u,v,w", sp.QQ)
    k = 10
    c = sp.QQ(k,6)
    M = sp.prod(x)
    F = sum(a**6 for a in x)-k*M
    P, Q = sp.prod(x[:3]), sp.prod(x[3:])
    def quad(b):
        return sum(a*a for a in b)
    def quart(b):
        return sum(a**4 for a in b)-sum((b[i]*b[j])**2 for i,j in ((0,1),(0,2),(1,2)))
    first = [quad(x[:3]),quart(x[:3]),quad(x[3:]),quart(x[3:]),P-3*Q,3*P-Q]
    second = first[:4]+[first[5],first[4]]
    for forms in (first,second):
        assert sum(forms[i]*forms[i+1] for i in (0,2,4)) == F
        J = poly_det([[f.diff(t) for t in x] for f in forms], R)
        assert invariant_coefficient(J,2,c) == 0
        top = invariant_coefficient(J**2,4,c)
        assert top == 96*6*(k**6-6**6)
    Hess = poly_det([[F.diff(a).diff(b) for b in x] for a in x], R)
    assert invariant_coefficient(Hess,4,c) == 30**6*(1-c**6)
    # Fermat control over Q(i); form the full binary Jacobian in each pair.
    u,v = sp.symbols("u v")
    f = u-sp.I*v
    g = sum(u**(5-j)*(sp.I*v)**j for j in range(6))
    assert sp.expand(f*g-u**6-v**6)==0
    J2 = sp.diff(f,u)*sp.diff(g,v)-sp.diff(f,v)*sp.diff(g,u)
    center = sp.Poly(J2,u,v).coeff_monomial(u**2*v**2)
    lam = sp.expand(center**3)
    assert lam == 216*sp.I
    assert sp.simplify(6**4*720*lam**2/(-6*6**6)) == 155520
    return {"k10_lambda":[0,0],"k10_primitive_norm":[96,96],
            "hessian_ok":True,"fermat_lambda":str(lam),"fermat_D":155520}

def elliptic_graph():
    s,X,U,V,W=sp.symbols("s X U V W")
    t=s**2*(1+2*s)
    a=sp.Rational(1,4)-3*s**2
    b=s**3*(1+3*s)
    source=U*(U**2+a*U+b)
    assert sp.expand((X**3+(X+t)**2/4).subs(X,U-s**2)-source)==0
    Vphi=U+a+b/U
    bnew=a**2-4*b
    codomain=lambda v:v*(v*v-2*a*v+bnew)
    assert sp.cancel(source*(1-b/U**2)**2-codomain(Vphi))==0
    V0=(s+sp.Rational(1,2))**2
    W0=-s*(2*s+1)**2/2
    slope=-(6*s+1)/2
    assert sp.cancel(Vphi.subs(U,s*s)-V0)==0
    assert sp.cancel(t/2*(1-b/s**4)-W0)==0
    A2=-(6*s+1)
    t2=-s*(2*s+1)**2
    assert sp.expand((W+W0+slope*V)**2-codomain(V+V0) -
                     (W**2+A2*V*W+t2*W-V**3))==0
    h=(6*s+1)/(s*(2*s+1))
    assert sp.cancel(t*t2*(h/A2)**3-1)==0
    branch=sp.factor((100-4*h)*(s*(2*s+1))**2)
    assert sp.expand(branch-4*s*(2*s+1)*(50*s**2+19*s-1))==0
    assert sp.degree(branch,s)==4 and sp.Poly(branch,s,domain=sp.QQ).gcd(sp.Poly(sp.diff(branch,s),s,domain=sp.QQ)).degree()==0
    # Eliminate the parameter of the isogeny while retaining the two base functions.
    A,B,T,H=sp.symbols("A B T H")
    base=B**3*T**2-(H**2-9*H+54)*T+A**3
    assert sp.cancel(base.subs({B:h/A,T:A**3*t,H:h}))==0
    assert sp.factor((H**2-9*H+54)**2-4*H**3-(H-9)**2*(H**2-4*H+36))==0
    res=sp.Poly(((H**2-4*H+36).subs(H,A*(10-A))),A,domain=sp.QQ)
    assert res.gcd(res.diff()).degree()==0
    # Inverse of the elliptic triple construction as a rational identity.
    A,t0,xx,yy=sp.symbols("A t0 xx yy")
    tx=-t0/xx; ty=-yy/xx
    assert sp.cancel(tx*ty*(A-tx-ty)-t0 -
                     (t0/xx**3)*(yy**2+A*xx*yy+t0*yy-xx**3))==0
    return {"degree_two_graph":True,"branch_quartic":str(branch),"quadratic_discriminant":561}

if __name__ == "__main__":
    print(ci_controls())
    print(elliptic_graph())
