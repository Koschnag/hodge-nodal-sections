"""Conic splitting identities and the ten-node cubic control, in characteristic zero."""
from itertools import combinations
from math import prod

import sympy as sp

from fermat_five import check
from nodal_quadric import exponents


def conic():
    # r+s+t=0 on the slice s=1. T=4/(k-6) for the Dwork coefficient k.
    r, T, u = sp.symbols("r T u")
    t = -1-r
    M = r*t
    a, b, c = [-T*x**3/M for x in (r, 1, t)]
    e = -1/(4*b)
    v = -(u-sp.Rational(1, 2))**2/(u+e)
    w = 1-u-v

    def zero(exp, name):
        check(sp.cancel(exp) == 0, name)

    zero(v-b+4*b*u*w, "conic")
    zero(w+e*(u+b-1)/(u+e), "third coordinate")
    zero(e*(a+b+c-1)+a*c-M*(T-1)*(2*T+1)**2/(4*T), "root condition")
    numerator = sp.cancel((u+e)*(w-c))
    zero(numerator.subs(u, a)+e*(a+b+c-1)+a*c, "collision")
    split = sp.cancel(4*M*(e+c)/T)
    zero(split.subs(T, 1)-t**2*(1-t)**2, "square at ten")
    zero(split.subs(T, -sp.Rational(1, 2))-4*t**2*(r**2+r+1), "other root")
    check(sp.discriminant(r**2+r+1, r) == -3, "simple roots")
    a, b, c, e, v, w = [sp.cancel(x.subs(T, 1)) for x in (a, b, c, e, v, w)]
    zero(w-c+(e+c)*(u-a)/(u+e), "fourth branch")
    aa, bb, cc, dd, ee, ff = [4*M*x for x in (u, u-a, v, v-b, w, w-c)]
    zero(M**2*dd-aa*ee, "H on the normalized slice")
    zero(t**2*(1-t)**2*cc*bb-(aa-2*M)**2*ff, "sign identity")
    zero((aa+cc+ee+bb+dd+ff)/2-10*M, "sextic")
    for x, y, z in ((aa, bb, r), (cc, dd, 1), (ee, ff, t)):
        zero(y-x-4*z**3, "nonzero pair product")
    branch = [sp.Integer(0), a, 1-b, -e, sp.Rational(1, 2)]
    check(all(sp.cancel(i-j) != 0 for i, j in combinations(branch, 2)), "distinct generic places")
    print("Conic and two sign equations on the pair-product slice verified.")


def segre():
    nodes = [tuple(1 if i in positive else -1 for i in range(6))
             for positive in combinations(range(6), 3) if 0 in positive]
    check(len(nodes) == 10 and all(sum(v) == sum(x**3 for x in v) == 0 for v in nodes),
          "ten nodes")
    tangent = sp.eye(6)[:, :5]-sp.Matrix([[0]*5]*5+[[1]*5])
    for v in nodes:
        mat = tangent.T*sp.diag(*v)*tangent
        check(mat.rank() == 4 and mat*sp.Matrix(v[:5]) == sp.zeros(5, 1), "tangent Hessian")

    def rank(d):
        return sp.Matrix([[prod(x**i for x, i in zip(v, m)) for m in exponents(6, d)]
                          for v in nodes]).rank()

    pairs = list(combinations(range(6), 2))
    triples = list(combinations(range(6), 3))
    mult = sp.Matrix([[int(set(p).issubset(q)) for q in triples] for p in pairs])
    check((rank(1), rank(3), mult.rank(), len(triples)-mult.rank()) == (5, 10, 15, 5),
          "node ranks and hyperplane moment kernel")
    print("Segre cubic control and five-dimensional inverse criterion arithmetic verified.")


if __name__ == "__main__":
    conic()
    segre()
