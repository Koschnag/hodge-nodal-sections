"""Fano curves with distinct marked zeros: exact slice at the moving cross ratio nu=3."""
from math import comb
import sympy as sp

def slice_data(nu):
    z,s,t = sp.symbols("z s t")
    d=sp.Poly(z*(z-1)*(z-nu)*(z*z-s*z+t),z)
    moments=[(-1)**j*d.nth(6-j)/comb(6,j) for j in range(6)]
    E=sp.factor(moments[5]+sum(d.nth(i)*moments[i] for i in range(5)))
    cinf=sp.factor(d.nth(0)+sum(d.nth(i)*moments[i+1] for i in range(5)))
    N=sum(moments[i]*sum(d.nth(l)*z**(l-i-1) for l in range(i+1,6)) for i in range(5))
    # Clear all constant denominators before polynomial resultants.
    E=sp.Poly(E,s,t,domain=sp.QQ).clear_denoms()[1].as_expr()
    num=sp.factor(60*N); ci=sp.factor(60*cinf)
    Ddisc=sp.factor(sp.discriminant(d.as_expr(),z))
    res=sp.resultant(z*z-s*z+t,num,z)
    K=ci*num.subs(z,0)*num.subs(z,1)*num.subs(z,nu)*res - 6**6*Ddisc
    norm=sp.factor_list(sp.resultant(E,K,s))[1]
    forbidden=sp.factor(sp.resultant(E,Ddisc*ci,s))
    print("nu",nu,"subresultant factors (t, multiplicity)",[(sp.degree(f,t),m) for f,m in norm])
    good=[]
    for f,m in norm:
        if sp.degree(sp.gcd(f,forbidden),t)>0:
            print("excluded",sp.factor(f))
            continue
        assert sp.gcd(f,sp.diff(f,t))==1
        good.append((f,m))
        print("good",sp.degree(f,t),m,sp.Poly(f,t).all_coeffs())
    return good

if __name__=="__main__":
    slice_data(3)
