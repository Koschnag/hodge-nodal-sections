"""Find a finite-field line and verify the original sextic at all its points.

Uses finite-field linear equations for its six weights. The exact complex
construction and the count of lifts are proved separately.
"""
import json
from math import comb, isqrt

OCTIC = [1575,-7860,2764828,-5042380,7926906,-5042380,2764828,-7860,1575]


def evaluate(coeffs, x, prime):
    value = 0
    for term in coeffs:
        value = (value*x+term) % prime
    return value


def solve(matrix, p):
    n = len(matrix)
    a = [row[:] for row in matrix]
    for j in range(n):
        pos = next((i for i in range(j,n) if a[i][j]%p), None)
        if pos is None:
            return []
        a[j],a[pos] = a[pos],a[j]
        inverse = pow(a[j][j],-1,p)
        a[j] = [c*inverse%p for c in a[j]]
        for i in range(n):
            if i != j:
                factor = a[i][j]
                a[i] = [(u-factor*v)%p for u,v in zip(a[i],a[j])]
    return [row[-1] for row in a]


def example():
    for prime in range(11,8000,2):
        if prime%3 != 2 or any(prime%i==0 for i in range(3,isqrt(prime)+1,2)):
            continue
        p = prime
        roots_t = [u for u in range(p) if evaluate(OCTIC,u,p)==0]
        if not roots_t:
            continue
        squares = {i*i%p:i for i in range(p)}
        sixths = {pow(i,6,p):i for i in range(1,p)}
        for t in roots_t:
            sb = (-(3*t*t-26*t+3)*pow(8,-1,p))%p
            if sb not in squares:
                continue
            for s in {squares[sb],-squares[sb]%p}:
                det = (s*s-4*t)%p
                if det not in squares or not det:
                    continue
                a = ((s+squares[det])*pow(2,-1,p))%p
                b = (s-a)%p
                nodes = [0,1,-1%p,a,b]
                if len(set(nodes))!=5:
                    continue
                coeff = [0,1,-s,t-1,s,-t,0]
                matrix=[]
                for j in range(5):
                    row=[comb(6,j)*pow(-r,j,p)%p for r in nodes]
                    matrix.append(row+[coeff[j]%p])
                weights = solve(matrix,p)
                if len(weights)!=5:
                    continue
                weights.append((-sum(w*pow(r,6,p) for w,r in zip(weights,nodes)))%p)
                if any(c not in sixths for c in weights):
                    continue
                lam=[sixths[c] for c in weights]
                for sign in [1,-1]:
                    scales=lam[:-1]+[lam[-1]*sign%p]
                    total=1
                    for v in scales:
                        total=total*v%p
                    if 10*total%p!=1:
                        continue
                    def residual(X,Y):
                        forms=[scale*(X-r*Y)%p for scale,r in zip(scales,nodes)]
                        forms.append(scales[-1]*Y%p)
                        product=1
                        for z in forms: product=product*z%p
                        return (sum(pow(z,6,p) for z in forms)-10*product)%p
                    assert residual(1,0)==0
                    assert all(residual(x,1)==0 for x in range(p))
                    return {"prime":p,"t":t,"s":s,"finite_nodes":nodes,"weights":weights,
                            "scales_finite_then_infinity":scales,"tested_projective_points":p+1}
    raise RuntimeError("no point in the searched range")


if __name__=="__main__":
    print(json.dumps(example(),sort_keys=True))
