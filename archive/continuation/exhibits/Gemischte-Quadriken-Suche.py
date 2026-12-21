"""Search for splitting of mixed-quadric sections at k=10. Deterministic F_p certificates."""
from math import comb
from sympy import ZZ
from sympy.polys.galoistools import gf_irreducible_p

PARAMETERS = [(1,1,1),(1,2,1),(2,1,1),(1,1,2),(2,3,1),(3,2,1)]
PRIMES = [11,13,17,23,29,31,37,41,43]
def polynomial(a,b,d,s,t,p):
    # Coefficients in ascending powers of u; multiply F by s^6 b^6.
    f = [0]*13
    f[0] = b**6*(s**12+a**6*t**6+s**6*t**6+s**6)
    f[6] += b**6*s**6
    for j in range(7):
        f[2*j] += s**6*comb(6,j)*(s*t)**(6-j)*(-d)**j
    f[1] -= 10*a*b**5*s**6*t**2*(s*t)
    f[3] += 10*a*b**5*s**6*t**2*d
    return [v%p for v in f]

def certificate(a,b,d):
    for p in PRIMES:
        if (a*b*d)%p==0:
            continue
        inert = smooth = None
        for s in range(1,p):
            for t in range(1,p):
                f = polynomial(a,b,d,s,t,p)
                if inert is None and gf_irreducible_p(list(reversed(f)),p,ZZ):
                    inert = (s,t)
                if smooth is None:
                    for u in range(1,p):
                        if (s*t-d*u*u)%p==0:
                            continue
                        value=sum(v*pow(u,j,p) for j,v in enumerate(f))%p
                        derivative=sum(j*f[j]*pow(u,j-1,p) for j in range(1,13))%p
                        if value==0 and derivative!=0:
                            coords=(s,a*t*pow(s,-1,p),t,1,(s*t-d*u*u)*pow(b,-1,p),u)
                            prod=1
                            for q in coords:
                                prod=prod*q%p
                            assert (sum(pow(q,6,p) for q in coords)-10*prod)%p==0
                            smooth=(s,t,u,derivative)
                            break
                if inert and smooth:
                    return [p,inert,smooth]
    return None

if __name__=="__main__":
    for parameters in PARAMETERS:
        print(parameters,certificate(*parameters),flush=True)
