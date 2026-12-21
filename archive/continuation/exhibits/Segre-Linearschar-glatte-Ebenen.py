#!/usr/bin/env python3
"""A good-reduction certificate for the two-parameter Segre candidate Notiz 8265."""
import argparse
import hashlib
import json
from itertools import product

P = 109


def monomials(degree):
    return [(i, j, degree-i-j) for i in range(degree+1) for j in range(degree+1-i)]


def plus(left, right, factor=1):
    out = dict(left)
    for m, c in right.items():
        out[m] = (out.get(m, 0) + factor*c) % P
    return {m: c for m, c in out.items() if c}


def times(left, right):
    out = {}
    for (i, j, k), c in left.items():
        for (u, v, w), d in right.items():
            key = (i+u, j+v, k+w)
            out[key] = (out.get(key, 0) + c*d) % P
    return {m: c for m, c in out.items() if c}


def scale(form, factor):
    return plus({}, form, factor)


def plane(alpha, beta, h):
    # The second row of R equals h times the first. All six coordinates
    # are multiplied by the same denominator 1-6*h^3*alpha.
    u, v, w = ({(1,0,0): 1}, {(0,1,0): 1}, {(0,0,1): 1})
    delta = (1-6*h**3*alpha) % P
    if not delta:
        return None
    x0, x1, x2 = [scale(m, delta) for m in (u,v,w)]
    x3 = plus(plus(scale(u, h-2*h*h*alpha*beta), v, h*h*alpha-2),
              w, -3*h*alpha+2*h**3*alpha)
    x5 = plus(plus(scale(x2,h), x0,-beta), x3,3*h)
    x4 = plus(plus(scale(x1,h), x2,-3), x5,2*h)
    assert plus(x3,x1,2) == scale(plus(x0,x4,alpha), h)
    assert plus(x4,x2,3) == scale(plus(x1,x5,2), h)
    assert plus(x5,x0,beta) == scale(plus(x2,x3,3), h)
    return [x0,x1,x2,x3,x4,x5]


def sextic(coords):
    f = {}
    mixed = {(0,0,0): 1}
    for x in coords:
        square = times(x,x)
        cube = times(square,x)
        f = plus(f,times(cube,cube))
        mixed = times(mixed,x)
    return plus(f,mixed,-10)


def jacobian_matrix(f):
    terms = monomials(13)
    rows = {m: i for i, m in enumerate(terms)}
    matrices = [[0]*135 for _ in terms]
    column = 0
    for axis in range(3):
        derivative = {}
        for m,c in f.items():
            if m[axis]:
                mm = list(m)
                mm[axis] -= 1
                derivative[tuple(mm)] = c*m[axis] % P
        for a,b,c in monomials(8):
            for (i,j,k), d in derivative.items():
                matrices[rows[(i+a,j+b,k+c)]][column] = d
            column += 1
    assert len(terms) == 105 and column == 135
    return matrices


def rank_minor(rows):
    # Column numbers from this elimination give a square nonzero minor
    # when row rank is full. Track its determinant including row swaps.
    a = [row[:] for row in rows]
    selected = []
    determinant = 1
    for j in range(len(a[0])):
        at = len(selected)
        pivot_row = next((i for i in range(at,len(a)) if a[i][j]), None)
        if pivot_row is None:
            continue
        if at != pivot_row:
            a[at],a[pivot_row] = a[pivot_row],a[at]
            determinant = -determinant
        pivot = a[at][j]
        determinant = determinant*pivot % P
        inv = pow(pivot,-1,P)
        pivot_tail = a[at][j:]
        for i in range(at+1,len(a)):
            factor = a[i][j]*inv % P
            if factor:
                a[i][j:] = [(x-factor*y)%P for x,y in zip(a[i][j:],pivot_tail)]
        selected.append(j)
        if len(selected) == len(a):
            break
    return selected, determinant % P


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true",help="also give every witness column")
    args = parser.parse_args()
    roots = [x for x in range(P) if (949*(x**6+1)+160*x**3)%P==0]
    assert len(roots)==6 and 949%P
    assert all((6*949*r**5+480*r**2)%P for r in roots)
    assert all((1-36*a*b)%P for a,b in product(roots,repeat=2))
    certificates = []
    failures = []
    for alpha,beta in product(roots,repeat=2):
        for h in range(1,8):
            coords = plane(alpha,beta,h)
            if coords is None:
                continue
            matrix = jacobian_matrix(sextic(coords))
            cols, det = rank_minor(matrix)
            if len(cols)==105:
                repeat_cols, repeat_det = rank_minor([[row[j] for j in cols] for row in matrix])
                assert repeat_cols == list(range(105)) and repeat_det == det and det
                certificates.append({"alpha":alpha,"beta":beta,"h":h,"minor_mod109":det,"columns":cols})
                break
        else:
            failures.append([alpha,beta])
    digest = hashlib.sha256(json.dumps(certificates,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    print(json.dumps({"prime":P,"roots":roots,"smooth_plane_certificates":len(certificates),
                      "pairs_not_certified":failures,"sha256_full_certificates":digest,
                      "certificates":certificates if args.full else
                          [{k:v for k,v in c.items() if k!="columns"} for c in certificates]},
                     sort_keys=True,indent=2))


if __name__=="__main__":
    main()
