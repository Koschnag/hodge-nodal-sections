"""Four quadratic character constraints and the ordinary-node checks at p=19."""
from fractions import Fraction
from itertools import product
from math import prod
import json


def verify():
    primes = (17,31,59,73)
    basis = (-1,2,3,7,19)
    expected = ((1,1,-1,-1,1),(-1,1,-1,1,1),(-1,-1,1,1,1),(1,1,1,-1,1))
    candidates = {prod(b for b, bit in zip(basis,bits) if bit) for bits in product(range(2),repeat=5)}
    table = []
    for p, row in zip(primes,expected):
        squares = {i*i%p for i in range(1,p)}
        actual = tuple(1 if b%p in squares else -1 for b in basis)
        assert actual == row
        candidates = {d for d in candidates if d%p in squares}
        table.append([p,actual,len(candidates)])
    assert candidates == {1,19}
    p = 19
    roots = [r for r in range(1,p) if pow(r,6,p)==1]
    require = 6*pow(10,-1,p)%p
    nodes = [r for r in product(roots,repeat=5) if prod(r)%p==require]
    assert len(nodes)==1296
    base = nodes[0]
    group = [r for r in product(roots,repeat=5) if prod(r)%p==1]
    assert {tuple(a*b%p for a,b in zip(g,base)) for g in group} == set(nodes)
    lifts = [r for r in range(p*p) if r%p==require and pow(r,6,p*p)==1]
    assert len(lifts)==1
    constant = (6-10*lifts[0])%(p*p)
    assert constant%p==0 and constant!=0
    delta = 10**6-6**6
    assert delta==19*224**2 and delta%(p*p)!=0
    det = (6*36**4)%p
    assert det==1
    squares5 = {i*i%5 for i in range(1,5)}
    vanishing_norm = 2*len(nodes)
    assert vanishing_norm%5 not in squares5 and 6%5 in squares5
    assert Fraction(1296,6*delta)*Fraction(2128,3)**2==114
    return {"remaining_after_four_primes":sorted(candidates),"rows_and_remaining":table,
            "nodes":len(nodes),"group_orbit":len(group),"root_product_mod_19":require,
            "teichmuller_root_product_mod_361":lifts[0],"F_at_lift_mod_361":constant,
            "hessian_det_mod_19":det,"orbit_vanishing_norm":vanishing_norm,
            "local_norm_residues_mod_5":[vanishing_norm%5,6%5]}


if __name__=="__main__":
    print(json.dumps(verify(),sort_keys=True))
