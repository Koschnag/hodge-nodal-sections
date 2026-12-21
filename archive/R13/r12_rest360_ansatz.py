#!/usr/bin/env python3
"""R12: exact verification of the mixed CI(2,2,3) construction, rank 360.

The mathematical flatness, reducedness and cycle-class arguments are in
r12_rest360_ansatz.md. This program uses exact symbolic arithmetic only.
"""
from pathlib import Path
from itertools import permutations
from collections import Counter, defaultdict
import json
import sympy as sp

ROOT = Path(__file__).resolve().parent
x = sp.symbols("x0:6")
x0,x1,x2,x3,x4,x5 = x
psi,c,omega = sp.symbols("psi c omega")
U = x1**3+x2**3
T = x0*x1*x2
V = x3*x4*x5
q0 = x0**2-c*x1*x2
q1 = x3**2+x4**2+x5**2
q2 = U+sp.I*sp.sqrt(3)*(V-psi*T)
g0 = x0**4+c*x0**2*x1*x2+(c**2-3*psi**2)*x1**2*x2**2
g1 = x3**4+x4**4+x5**4-x3**2*x4**2-x3**2*x5**2-x4**2*x5**2
g2 = U-sp.I*sp.sqrt(3)*(V-psi*T)
F = sum(t**6 for t in x)-6*psi*sp.prod(x)
cubic = c**3-3*psi**2*c-2

identity_remainder = sp.expand(F-q0*g0-q1*g1-q2*g2)
assert sp.expand(identity_remainder-cubic*x1**3*x2**3)==0
assert sp.expand(sp.discriminant(cubic,c)-108*(psi**6-1))==0
product_of_quadrics = x0**6-3*psi**2*x0**2*x1**2*x2**2-2*x1**3*x2**3
assert sp.expand(F-q1*g1-q2*g2-product_of_quadrics)==0
assert q2.subs(dict(zip(x,(0,1,0,0,0,0))))==1

def jac(fs,variables):
    return sp.Matrix([[sp.diff(f,v) for v in variables] for f in fs]).det(method="domain-ge")

Delta = (x3**2-x4**2)*(x3**2-x5**2)*(x4**2-x5**2)
R = x0*(x0**2+c*x1*x2)*(x1**3-x2**3)*Delta
Jfirst = jac((q0,g0.subs(psi,0),U),x[:3])
Jsecond = jac((q1,g1,V),x[3:])
assert sp.expand(Jfirst+18*c*x0*(x0**2+c*x1*x2)*(x1**3-x2**3))==0
assert sp.expand(Jsecond+12*Delta)==0
J = sp.expand(jac(tuple(f.subs(psi,0) for f in (q0,g0,q1,g1,q2,g2)),x))
assert sp.expand(J+432*sp.I*sp.sqrt(3)*c*R)==0

# Normalize away the common nonzero residue-class scalar.
terms = dict(sp.Poly(sp.expand(c*R),*x).terms())
assert len(terms)==24
assert all(sum(e)==12 and max(e)<=4 for e in terms)
assert Counter(sp.degree(k,c) for k in terms.values())=={1:12,2:12}
assert set(terms.values())=={c,-c,c**2,-c**2}

def canonical_character(a):
    return min(tuple((v+j)%6 for v in a) for j in range(6))
def character_pattern(a):
    return min(tuple(sorted((v+j)%6 for v in a)) for j in range(6))

groups = defaultdict(list)
for e,k in terms.items():
    a = tuple(v+1 for v in e)
    assert 0 not in a and sum(a)==18
    groups[canonical_character(a)].append((e,k))
assert len(groups)==12 and {len(v) for v in groups.values()}=={2}
assert {character_pattern(a) for a in groups}=={(0,0,1,3,3,5)}

pair_data=[]
for char,pairs in sorted(groups.items()):
    pairs.sort(key=lambda t:sp.degree(t[1],c))
    (e1,k1),(e2,k2)=pairs
    assert sp.degree(k1,c)==1 and sp.degree(k2,c)==2
    assert sp.simplify(k1/c+k2/c**2)==0
    assert tuple((v-2)%6 for v in e1)==e2
    matrix = sp.Matrix([[k1,k1.subs(c,omega*c)],[k2,k2.subs(c,omega*c)]])
    determinant = sp.factor(matrix.det())
    assert sp.expand(determinant+c**3*omega*(omega-1))==0
    # In Q(omega), omega^2+omega+1=0, omega*(omega-1)=-2omega-1,
    # whose square is -3, so the determinant is nonzero.
    assert sp.rem((omega*(omega-1))**2+3,omega**2+omega+1,omega)==0
    pair_data.append({"G_character":list(char),"exponents":[list(e1),list(e2)],
                      "coefficients":[str(k1),str(k2)],
                      "two_root_determinant":str(determinant)})
    coeff_sum=sp.expand(k1+k1.subs(c,omega*c)+k1.subs(c,omega**2*c))
    assert sp.rem(coeff_sum,omega**2+omega+1,omega)==0
    coeff_sum=sp.expand(k2+k2.subs(c,omega*c)+k2.subs(c,omega**2*c))
    assert sp.rem(coeff_sum,omega**2+omega+1,omega)==0

# Count the entire target block independently of the constructed polynomial.
pattern=(0,0,1,3,3,5)
raw_permutations=set(permutations(pattern))
orbit={canonical_character(a) for a in raw_permutations}
assert len(raw_permutations)==len(orbit)==180
all_lifts=set()
for a in orbit:
    lifts={tuple((v+j)%6 for v in a) for j in range(6)
           if all((v+j)%6!=0 for v in a)}
    assert len(lifts)==2
    assert {sum(t) for t in lifts}=={18}
    all_lifts.update(lifts)
assert len(all_lifts)==360
# The support of a single geometric seed contains a member of this one orbit.
assert set(groups)<=orbit
# Every coordinate permutation acts geometrically on every Dwork fiber.
assert {character_pattern(a) for a in all_lifts}=={pattern}
assert pattern not in {(0,0,1,2,4,5),(0,0,1,3,4,4),(0,0,2,2,4,4)}

h=sp.symbols("h")
normal_chern=sp.series((1+2*h)**2*(1+3*h)/(1+6*h),h,0,3).removeO()
assert sp.expand(normal_chern)==1+h+10*h**2
assert 10*12-sp.Rational(12**2,6)==96

certificate={
    "all_exact_assertions_passed":True,
    "parameter_equation":str(cubic),
    "parameter_discriminant":"108*(psi^6-1)",
    "identity_remainder":"(c^3-3*psi^2*c-2)*x1^3*x2^3",
    "Fermat_Jacobian_factor":"-432*i*sqrt(3)*c*R_c",
    "Fermat_monomial_count":24,
    "seed_G_character_count":12,
    "seed_lifts_per_character":2,
    "two_root_determinant":"-c^3*omega*(omega-1)",
    "target_G_character_count":180,
    "target_full_Fermat_lifts":360,
    "generated_primitive_rank":360,
    "target_pattern":list(pattern),
    "disjoint_from_previous_720_and_90":True,
    "degree":12,
    "primitive_hyperplane_correction":2,
    "primitive_self_intersection":96,
    "pair_data":pair_data,
    "scope":"Exact algebraic verification; geometric flatness and class transport proved in the accompanying note."
}
output=ROOT/"r12_rest360_zertifikat.json"
output.write_text(json.dumps(certificate,indent=2)+"\n")
print(json.dumps({k:v for k,v in certificate.items() if k!="pair_data"},indent=2))

