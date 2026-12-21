"""Bott localization on the smooth compact space of even plane conics."""
from fractions import Fraction
from itertools import combinations
from math import prod

def even_monomials(degree):
    return [(a, degree-c-a, c) for c in range(0,degree+1,2)
            for a in range(degree-c+1)]

def character(exponents, weights):
    return sum(i*w for i,w in zip(exponents,weights))

def integrals(plus,minus):
    result=[Fraction(0) for _ in range(4)]
    fixed_count=0
    for i,j in combinations(range(4),2):
        for k in range(2):
            weights=(-plus[i],-plus[j],-minus[k])
            base_euler=prod(plus[l]-plus[v] for l in range(4) if l not in (i,j) for v in (i,j))
            base_euler*=minus[1-k]-minus[k]
            mon2=even_monomials(2)
            for quad in mon2:
                qweight=character(quad,weights)
                fibre_euler=prod(character(mon,weights)-qweight for mon in mon2 if mon!=quad)
                assert fibre_euler
                remaining=[mon for mon in even_monomials(6) if any(x<y for x,y in zip(mon,quad))]
                assert len(remaining)==7
                top=prod(character(mon,weights) for mon in remaining)
                h=-qweight; e=weights[0]+weights[1]; z=weights[2]
                for n,D in enumerate([z,e,h+2*z,2*e+h+2*z]):
                    result[n]+=Fraction(D*top,base_euler*fibre_euler)
                fixed_count+=1
    assert fixed_count==48
    return result

for plus,minus in [((1,3,7,17),(31,47)),((-4,2,11,26),(41,75))]:
    out=integrals(plus,minus)
    assert out==[7884,24048,6768,54864],out
    print('48 fixed points, exact integrals:',[int(x) for x in out])
