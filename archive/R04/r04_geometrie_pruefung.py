"""Exact polynomial and smoothness-margin checks for R04.

The proof of the analytic gradient bound and the cycle-limit identity is in
hodge_r04_pluecker_beweis.md. This program checks their explicit algebraic data.
Python standard library only.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
import json
import r04_counter_fermatscroll_Q as m

tau=Q(1,100)
epsilon=Q(1,1000)
unit=[tuple(int(i==j) for i in range(6)) for j in range(6)]
def mon(i,j,c=1):return {m.addex(unit[i],unit[j]):Q(c)}
def scale(p,c):return m.clean({e:a*c for e,a in p.items()})

a=m.add(mon(0,2),mon(1,1),scale=-tau**2)
b=m.add(mon(0,4),mon(1,3),scale=-tau)
c=m.add(mon(0,5),mon(1,4),scale=-tau**3)
d=m.add(scale(mon(1,4),tau),mon(2,3),scale=-1)
e=m.add(mon(1,5),mon(2,4),scale=-tau)
f=m.add(mon(3,5),mon(4,4),scale=-tau**2)
B=m.add(mon(0,0),mon(4,4))
D=m.add(mon(2,2),mon(3,3))
E=m.add(mon(1,1),mon(5,5))
F=m.add(m.add(m.mul(b,B),m.mul(d,D),scale=-1),m.mul(e,E))
BE=m.mul(B,E)
assert not m.add(m.add(m.mul(a,f),m.mul(b,e),scale=-tau),m.mul(c,d))

def pf_at(u):
    p=m.mul(a,f)
    p=m.add(p,m.mul(m.add(b,E,scale=-u),m.add(e,B,scale=-u)),scale=-tau)
    return m.add(p,m.mul(m.add(c,D,scale=-tau*u),d))

# Both sides have degree at most two in u, so three exact values suffice.
for u in (Q(0),Q(1),Q(-1)):
    rhs=scale(m.add(F,BE,scale=-u),tau*u)
    assert pf_at(u)==rhs

w=[0,0,2,0,1,4]
def restrict_weighted(poly):
    out={}
    for ex,coef in poly.items():
        s1=sum(ex[3:])
        t1=ex[1]+2*ex[2]+ex[4]+2*ex[5]
        key=(s1,t1)
        out[key]=out.get(key,Q(0))+coef*tau**sum(i*j for i,j in zip(w,ex))
    return {k:v for k,v in out.items() if v}
assert not restrict_weighted(F)

# The initial Stanley-Reisner complex is checked in all 64 possible supports.
forbidden=[{0,2},{0,4},{0,5},{2,3},{1,5},{3,5}]
counts=[sum(all(not bad.issubset(set(face)) for bad in forbidden)
            for face in combinations(range(6),i)) for i in range(7)]
assert counts==[1,6,9,4,0,0,0]
# Hilbert numerator: sum f_(i-1) z^i (1-z)^(3-i).
numerator=[0]*4
for i in range(4):
    for j in range(4-i):
        numerator[i+j]+=counts[i]*comb(3-i,j)*(-1)**j
assert numerator==[1,3,0,0]

margin=Q(1,3)-24*abs(tau)-16*abs(epsilon)
assert margin>0
if __name__=="__main__":
    print(json.dumps({
        "field":"Q","tau":str(tau),"u":str(epsilon),
        "weighted_Pluecker_identity":True,
        "perturbed_Pluecker_identity":True,
        "F_contains_weighted_scroll":True,
        "initial_complex_face_counts":counts,
        "Hilbert_series_numerator":numerator,
        "Hilbert_series_denominator":"(1-z)^3",
        "certified_gradient_lower_bound":str(margin),
        "gradient_bound_justification":"See the analytic proof in the R04 report.",
        "cycle_limit_and_local_Hodge_germ":"Proved geometrically in the report, not by this program."
    },indent=2))
