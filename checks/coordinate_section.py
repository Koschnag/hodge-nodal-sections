"""Critical scheme on the coordinate slice F - a*(q*z_1)^2, for all a."""
from itertools import combinations

import sympy as sp

from fermat_five import check

t, u, v, a, w = sp.symbols("t u v a w")


def family(e, d):
    # t = z_2 on z_1 = 1. Inactive pairs have both entries zero.
    x, y = (u if e else 0), (v if d else 0)
    active = [r for r in (x, y) if r != 0]
    q = t+x+y
    f = 1+t**6+2*e*x**3+2*d*y**3-10*t*x*y-a*q**2
    variables = [t]+active
    equations = [f]+[f.diff(r) for r in variables]+[1-w*q*sp.prod(active)]
    basis = sp.groebner(equations, w, *variables, a, order="grevlex", domain=sp.QQ)
    check(basis.is_zero_dimensional, "finite critical family")
    lex = basis.fglm("lex")
    check(all(lex.reduce(p)[1] == 0 for p in equations), "original equations")
    # An upper bound uses just the monic triangular relations. They stay
    # monic on every fiber even where the other initial terms change.
    leading = [p.LM().exponents for p in lex.polys]
    bounds = []
    for i in range(len(variables)+1):
        bounds.append(min(row[i] for row in leading if sum(row) == row[i] > 0))
    elim = sp.Poly(lex[-1], a, domain=sp.QQ)
    check(elim.degree() > 0 and elim.eval(0) != 0, "bad parameter polynomial")
    if len(active) < 2:
        # The two inactive gradient equations have invertible linear
        # coefficient matrix exactly when this mixed entry is nonzero.
        mixed = -10*t*x-2*a*q if active else -2*a*q
        bad = sp.groebner(equations+[mixed], w, *variables, a, order="grevlex", domain=sp.QQ)
        check(list(bad) == [1], "inactive normal Hessian")
    return elim, sp.prod(bounds), len(active)


if __name__ == "__main__":
    # Exchanging the pairs accounts for reversed mixed signs and supports.
    # A sign is the common value x^6/u^3 = y^6/u^3 on a nonzero pair.
    groups = [[((0, 0), 1)], [((1, 0), 2), ((-1, 0), 2)],
              [((1, 1), 1)], [((-1, -1), 1)], [((1, -1), 2)]]
    polys, lengths = [], []
    for group in groups:
        length = 0
        base = None
        for sign, copies in group:
            polynomial, bound, n = family(*sign)
            if base is None:
                base = polynomial
            check(base == polynomial, "common parameter support")
            length += copies*6**n*bound
        polys.append(base)
        lengths.append(length)
    check([f.degree() for f in polys] == [3, 12, 21, 18, 27], "parameter degrees")
    check(all(sp.gcd(f, g).degree() == 0 for f, g in combinations(polys, 2)),
          "disjoint parameter supports")
    check(lengths == [2, 24, 72, 72, 72] and max(lengths) < 216, "length bounds")
    print("Uniform scheme length bounds by group:", lengths)
    print("Coordinate critical scheme elimination verified.")
