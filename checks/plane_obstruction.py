"""Two exact row identities obstructing invariant third-order lifts on 729 planes."""
from math import prod

from sympy.polys.matrices import DomainMatrix

from extension_bounds import action
from fermat_five import check
from plane_motion import K, X, forms, local, mu, normal, omega, packets, system, target
from split_minimum import MU
from split_transfer import lines


def average_a(f):
    return sum(f.coeff(a**6) for a in X)/3


def incidence(data, cols, rhs, setup):
    # Columns for subcycle coefficients, nine radial corrections, and base speed.
    _, _, seeds, who = setup
    m = len(data)
    mat = [list(row)+[K.zero]*9+[-b] for row, b in zip(zip(*cols), rhs)]
    for i, t in enumerate(seeds):
        r = [K.zero]*(m+10)
        r[m+i] = -K.one
        r[-1] = -average_a(target(t))
        mat.append(r)
    for j, (block, line, e) in enumerate(data):
        factor, scales, _ = local(block, line)
        f = factor*prod(t**k for t, k in zip(X, e))
        for t, scale in zip(block, scales):
            i, _ = who[t]
            mat[27+i][j] += scale*average_a(f)
    return mat


def line_test(data, setup):
    group, graphs, seeds, who = setup
    block, label = list(packets(group, graphs, seeds))[2]
    x, y, z = X
    check(forms(block[0]) == [z, y, x] and
          forms(block[1]) == [omega*y, omega**2*z, x], "chosen graphs")
    check(lines(block[0], graphs, True)[label] == list(block), "double cluster")
    orbit = {tuple(sorted(action(t, g) for t in block)) for g in group}
    check(len(orbit) == 729, "contact orbit")
    ell, _ = normal(label)
    check(ell == [K.zero, K.one, -omega**2], "contact line")
    ncols = len(data)+10
    smooth = [[K.zero]*ncols for _ in range(3)]
    transverse = [[K.zero]*ncols for _ in range(5)]
    for q, sign in zip(block, (1, -1)):
        transverse[0][len(data)+who[q][0]] += sign*K.one
    for b, line in packets(group, graphs, seeds):
        l, n = normal(line)
        d = len(b)-1
        cols = [(j, k) for j, (bb, _, k) in enumerate(data) if bb == b]
        for t, scale in zip(b, local(b, line)[1]):
            for g in group:
                q = action(t, g)
                if q not in block:
                    continue
                phase = [mu[MU.index(h)] for h in g[3][:3]]
                a = g[0]
                form = [l[h]/u for h, u in zip(a, phase)]
                col = [n[h]*u for h, u in zip(a, phase)]
                same = all(u == v*form[1] for u, v in zip(form, ell))
                if same:
                    check(d == 1 and not col[0] and col[1], "simple pole along the normal")
                for j, e in cols:
                    # On the line x=(r, omega^2, 1) the numerator is w*r^k[0].
                    k = tuple(e[h] for h in a)
                    w = -scale*omega**(2*k[1])/prod(c**i for c, i in zip(phase, k))/9
                    if same and q == block[0]:
                        smooth[k[0]][j] += w*col[1]/form[1]
                    if not col[0]:
                        continue
                    check(form[0], "nonzero leading term")
                    v = (1 if q == block[0] else -1)*w*col[0]/form[0]**d
                    u = -(form[1]*omega**2+form[2])/form[0]
                    # Expand v*r^(k[0]-d)*(1-u/r)^(-d) at infinity.
                    for h in range(5):
                        i = h+k[0]-d-1
                        if i >= 0:
                            transverse[h][j] += v*u**i*(1 if d == 1 else i+1)
    return smooth, transverse


def rref(rows):
    a = DomainMatrix(rows, (len(rows), len(rows[0])), K)
    rr, piv = a.to_sparse().rref()
    return rr.to_list(), piv


def identity(mat, extra):
    rows = mat+extra
    n = len(rows)
    rr, piv = rref([row+[K.one if j == k else K.zero for j in range(n)]
                    for k, row in enumerate(rows)])
    last = len(rows[0])-1
    u = rr[piv.index(last)][last+1:]
    # Multiply the certificate back out on every column of the original system.
    check([sum(a*b for a, b in zip(u, col)) for col in zip(*rows)] ==
          [K.zero]*last+[K.one], "dual identity")
    return u[-len(extra):]


def main():
    data, cols, rhs, setup = system()
    mat = incidence(data, cols, rhs, setup)
    check((len(mat), len(mat[0]), len(rref(mat)[1])) == (36, 202, 32), "incidence rank")
    s, t = line_test(data, setup)
    a = K.unit
    check(identity(mat, [s[1], s[2]]) == [-9+3*a, -9-3*a], "smoothing identity")
    check(identity(mat, [t[0], t[4]]) == [(-27+9*a)/20, K.one/10], "transverse identity")
    print("Both exact identities for the invariant third-order obstruction verified.")


if __name__ == "__main__":
    main()
