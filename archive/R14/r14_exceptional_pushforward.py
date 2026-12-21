#!/usr/bin/env python3
"""Exact algebra for the exceptional R14 quadratic slice.

Geometric hypotheses of the intersection calculation are proved in the note.
The final mixed-block projection is deliberately not inferred from these checks.
"""

from collections import Counter, defaultdict
from itertools import product, permutations
import json
import sympy as sp


def compositions(n,k):
    if k==1:
        yield (n,)
    else:
        for j in range(n+1):
            for tail in compositions(n-j,k-1):
                yield (j,)+tail


def signature(a):
    return ((a[0]-a[1])%6,
            (a[1]+a[2]-2*a[4])%6,
            (a[1]+a[3]-2*a[4])%6)


def main():
    a,w,u,v,r,s,z,P,Q = sp.symbols("a w u v r s z P Q")
    A,B,C = a**6+1,a**6-1,w**6+1
    dp,dm = A*w**3+sp.I*B, B*w**3-sp.I*A
    assert sp.expand(dp*dm-(A*B*C-4*sp.I*a**6*w**3)) == 0
    # Coefficient identities p^3=B/A, q^3=C/A on each discriminant.
    assert sp.expand(sp.I*A*w**3-B-sp.I*dp) == 0
    assert sp.expand(4*a**6-A**2*C+dp*(A*w**3-sp.I*B)) == 0
    assert sp.expand(sp.I*A-B*w**3+dm) == 0
    assert sp.expand(4*a**6*w**6-A**2*C+dm*(B*w**3+sp.I*A)) == 0
    omega = -sp.Rational(1,2)+sp.I*sp.sqrt(3)/2
    factored = sp.prod(r**2+omega**j*P*s**2+omega**(2*j)*Q*z**2 for j in range(3))
    expected = r**6+P**3*s**6+Q**3*z**6-3*P*Q*r**2*s**2*z**2
    assert sp.expand(factored-expected) == 0

    dpu=u*v+sp.I*u+v-sp.I
    dmu=u*v-sp.I*u-v-sp.I
    jac=sp.Matrix([dpu,dmu]).jacobian([u,v]).det().expand()
    base_points=[]
    for sign in (-1,1):
        point={u:sign*sp.I,v:sign}
        assert sp.expand(dpu.subs(point)) == 0
        assert sp.expand(dmu.subs(point)) == 0
        det=sp.simplify(jac.subs(point))
        assert det != 0
        base_points.append({"u":str(sign*sp.I),"v":sign,"jacobian":str(det)})
    number_base_points=2*6*3
    nodes_per_pair=number_base_points*4
    number_nodes=3*nodes_per_pair
    assert (number_base_points,nodes_per_pair,number_nodes)==(36,144,432)

    # Repeat the exact adjoint-evaluation character deficiency calculation.
    phases=defaultdict(set)
    for m in compositions(8,6):
        E=(m[0]-m[1],m[1]+m[2]-2*m[4],m[1]+m[3]-2*m[4])
        rr=tuple(e%6 for e in E)
        qq=tuple((e-t)//6 for e,t in zip(E,rr))
        phases[rr].add((qq[0]-qq[1]-qq[2])%4)
    raw=sorted(rr for rr,phase in phases.items() if len(phase)==1)
    shifted={(x,(y-1)%6,(z-1)%6) for x,y,z in raw}
    # Derive the component shifts from the actual monomial phase weights.
    # Coordinates have weights r=(0,1,0), s=(-1,1,1),
    # a=(1,-1,0), w=(0,-2,-2), z=(0,0,0).
    add=lambda x,y:tuple(a+b for a,b in zip(x,y))
    sub=lambda x,y:tuple(a-b for a,b in zip(x,y))
    mul=lambda n,x:tuple(n*a for a in x)
    mod=lambda x:tuple(a%6 for a in x)
    rw,sw,aw,ww=(0,1,0),(-1,1,1),(1,-1,0),(0,-2,-2)
    r2w=mul(2,rw)
    plus_shift=mod(sub(add(ww,mul(2,sw)),r2w))
    plus_q=mod(sub(mul(2,aw),r2w))
    minus_shift=mod(sub(add(mul(-1,ww),mul(2,sw)),r2w))
    minus_q=mod(sub(add(mul(2,aw),mul(2,ww)),r2w))
    assert plus_q==mod(mul(2,plus_shift))
    assert minus_q==mod(mul(2,minus_shift))
    plus={plus_shift,mod(mul(-1,plus_shift))}
    minus={minus_shift,mod(mul(-1,minus_shift))}
    assert plus=={(2,2,0),(4,4,0)}
    assert minus=={(4,2,4),(2,4,2)}
    transpose=lambda S:{(x,z,y) for x,y,z in S}
    systems=[plus,minus,transpose(plus),transpose(minus)]
    assert set.union(*systems)==shifted
    assert sum(map(len,systems))==len(shifted)==8
    assert shifted=={tuple(-x%6 for x in rr) for rr in shifted}
    assert (0,0,0) not in shifted
    assert not any(signature(p) in shifted or signature(p)==(0,0,0)
                   for p in set(permutations((0,0,1,3,3,5))))

    # Every character pair is nontrivial under tau0, which fixes the six
    # vertex exception curves. This is the exact representation check used
    # to show zero degree on those curves for component differences.
    assert all(rr[0] in (2,4) for rr in shifted)

    # Arithmetic of the geometrically derived pairing, with the separate
    # terms printed to make any change in hypotheses visible.
    C_square=2*6*3
    bundle_degree=2*3+6
    pair_curve_degree=4*bundle_degree
    single_h_self=2*C_square-2*pair_curve_degree
    difference_h_square=2*single_h_self-2*pair_curve_degree
    node_square_sum=nodes_per_pair*(4+1+1)
    vertex_square_sum=0
    pushforward_square=2*difference_h_square+node_square_sum+vertex_square_sum
    assert (C_square,bundle_degree,pair_curve_degree)==(36,12,48)
    assert (single_h_self,difference_h_square)==(-24,-144)
    assert node_square_sum==864 and pushforward_square==576
    gram=sp.Matrix([[576,-288],[-288,576]])
    assert gram.det()==248832
    all_eight_determinant=int(gram.det())**4
    assert all_eight_determinant==2**40*3**20

    result={
        "Hesse_discriminant_factorization":True,
        "both_three_conic_factorizations":True,
        "base_intersections_in_u_v":base_points,
        "actual_base_intersections":number_base_points,
        "nodes_per_component_pair":nodes_per_pair,
        "total_torus_nodes":number_nodes,
        "raw_defect_characters":raw,
        "canonical_twist":[0,-1,-1],
        "adjoint_defect_characters":sorted(shifted),
        "four_component_difference_systems":[sorted(S) for S in systems],
        "C_square":C_square,
        "degree_of_E_dual_on_C":bundle_degree,
        "degree_of_pairwise_component_curve":pair_curve_degree,
        "h_times_D_squared":difference_h_square,
        "sum_torus_node_local_charge_squares":node_square_sum,
        "sum_vertex_local_charge_squares":vertex_square_sum,
        "pushforward_square":pushforward_square,
        "component_difference_gram_determinant":int(gram.det()),
        "all_eight_block_gram_determinant":all_eight_determinant,
        "mixed_000222_projection":"OPEN; not implied by the nonzero norm or K-character support",
        "scope":"Exact algebra and pairing arithmetic; the geometric comparison proof is in the companion note."
    }
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__=="__main__":
    main()
