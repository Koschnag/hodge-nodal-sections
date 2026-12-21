"""All symmetric cubic obstruction coefficients over Q at the four-plane fibre.

Eliminate the fifteen independent linear period equations and their quadratic
corrections, then compute the cubic residual in the six-dimensional cokernel.
This gives no conclusion about any nearby smooth scroll or higher orders.
"""
from functools import lru_cache
from fractions import Fraction as Q
import json
import r04_counter_fermatscroll_Q as m
import r04_counter_periodcheck as c

OUT=[i for i in range(len(c.B2)) if i not in c.rows]
assert len(OUT)==6

@lru_cache(None)
def projected_monomial(e,k):
    raw=[c.iper(m.addex(e,b),k) for b in c.B2]
    rem=c.residual(raw)
    return tuple(rem[i] for i in OUT)

def projected(P,k):
    z=[Q(0)]*6
    for e,a in P.items():
        value=projected_monomial(e,k)
        for i,b in enumerate(value):
            if b: z[i]+=a*b
    return z

products={}; corrections={}
for i,G in enumerate(m.kernel):
    for j in range(i+1):
        prod=m.mul(G,m.kernel[j]); products[i,j]=prod
        b=[3*x for x in c.periods(prod,4)]
        assert not any(c.residual(b))
        corrections[i,j]=c.lift([-x for x in b])

def cubic_coefficient(i,j,k):
    assert i>=j>=k
    first=m.mul(m.kernel[i],corrections[j,k])
    second=m.mul(m.kernel[j],corrections[i,k])
    third=m.mul(m.kernel[k],corrections[i,j])
    B=projected(m.add(m.add(first,second),third),4)
    C=projected(m.mul(products[i,j],m.kernel[k]),5)
    return [2*x-4*y for x,y in zip(B,C)]

if __name__=='__main__':
    tested=0; nonzero=[]
    for i in range(len(m.kernel)):
        for j in range(i+1):
            for k in range(j+1):
                z=cubic_coefficient(i,j,k); tested+=1
                if any(z): nonzero.append([i,j,k,[str(v) for v in z]])
    print(json.dumps({'field':'Q','symmetric_triples_tested':tested,
        'nonzero_cubic_coefficients':len(nonzero),
        'first_nonzero':nonzero[:5],
        'scope':'central smooth diagonal quartic and sum of four planes only',
        'projected_monomial_cache':str(projected_monomial.cache_info())},indent=2))
    assert not nonzero
