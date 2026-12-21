"""Exact controls for Supplement C. These model tensors do not give a new cycle."""
from itertools import permutations
import sympy as sp


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def trace_test():
    x, y = sp.symbols("x y", real=True)
    s = sp.diag(sp.Matrix([[0, x], [-x, 0]]), sp.Matrix([[0, y], [-y, 0]]), 0)
    d = ((s**2).trace()**2 - 2*(s**4).trace()).expand()
    check(d == 8*x**2*y**2, "trace identity")
    # Full alternating contraction with two matrix copies.
    vector = sp.zeros(5, 1)
    for p in permutations(range(5)):
        sign = (-1)**sum(a > b for k, a in enumerate(p) for b in p[k+1:])
        i, j, k, l, m = p
        vector[m] += sign*s[i, j]*s[k, l]
    check(vector == sp.Matrix([0, 0, 0, 0, 8*x*y]), "volume contraction")
    check(s*vector == sp.zeros(5, 1), "kernel")
    check(d.subs({x: 2, y: 0}) == 0, "rank two is insufficient")
    z = sp.Symbol("z")
    traces = [sp.rem(sum((z**j-z**(6-j))**k for j in range(1, 6)),
                     sp.cyclotomic_poly(6, z), z) for k in (2, 4)]
    check(traces == [-12, 36] and traces[0]**2-2*traces[1] == 72, "Fermat")
    print("Trace identity, volume contraction, rank-two control and Fermat D=72 passed.")


def symmetry_test():
    xs = sp.symbols("x0:6")
    t = sp.Symbol("t")
    f = sum(x**6 for x in xs)-6*t*sp.prod(xs)
    for i, a in enumerate(xs):
        check(f.diff(a, 3) == 120*a**3, "diagonal")
        for j, b in enumerate(xs):
            if i != j:
                check(f.diff(a, 2, b) == 0, "repeated mixed")
                for k, c in enumerate(xs):
                    if k not in (i, j):
                        check(f.diff(a, b, c) == -6*t*sp.prod(
                              u for u in xs if u not in (a, b, c)), "third mixed")
    # Even sign changes fix the projector, metric and volume. No common vector.
    eye = sp.eye(5)
    proj = sp.diag(1, 0, 0, 0, 0)
    constraints = []
    for i in range(1, 5):
        h = eye.copy()
        h[0, 0] = h[i, i] = -1
        check(h*proj*h.T == proj and h.T*h == eye and h.det() == 1, "stabilizer")
        constraints.append(h-eye)
    check(sp.Matrix.vstack(*constraints).rank() == 5, "no fixed vector")
    print("Third polar and common fixed-vector obstruction passed.")


if __name__ == "__main__":
    trace_test()
    symmetry_test()
