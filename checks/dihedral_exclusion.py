"""Supplement AA. Weighted boundary, side systems and the joint obstruction."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

import sympy as sp

from dihedral_start import system, verify_rows
from gram_witness import need

x, y, z, h, w, t = sp.symbols("x y z h w t")
VARS = (x, y, z, h, w)
WEIGHTS = (1, 1, 1, 3, 4)
L = 30-10*t
H = 150+50*t
K = 450-50*t
G = 300-50*t
J = 300+50*t


def binary(name, tail):
    degree = 3-sum(map(int, tail))
    return sum(t**i*sp.Symbol(f"{name}_{degree-i}{i}{tail}") for i in range(degree+1))


def check_rows():
    """Identify every needed binary equation in the original orbit generator."""
    cells = defaultdict(int)
    packet = system()
    verify_rows(packet)
    for row in packet["rows"]:
        _, j, *tail = row["exponent"]
        v = sum(n*sp.Symbol(a)*sp.Symbol(b) for n, a, b in row["products"])
        cells["".join(map(str, tail))] += (v-row["rhs"])*t**j

    def verify(tail, eq):
        need(tail in cells and sp.expand(cells[tail]-eq) == 0, "row "+tail)

    a0, b0 = (binary(n, "0000") for n in "AB")
    verify("0000", a0*b0-t**6+10*t-5)
    q1, q2 = binary("C", "1000"), binary("D", "0100")
    s1, s2 = binary("D", "0003"), binary("C", "0300")
    l1, l2 = binary("D", "2000"), binary("C", "0020")
    h1, h2 = binary("C", "2001"), binary("D", "0210")
    for d, q, s, ell, r in [(1, q1, s1, l1, h1), (2, q2, s2, l2, h2)]:
        tail = "1001" if d == 1 else "0110"
        a, b = (binary(n, tail) for n in "AB")
        verify(tail, a*b0+b*a0+q*q-H)
        verify("2002" if d == 1 else "0220", a*b+ell**2+2*r*q-K)
        verify("0005" if d == 1 else "0050", s*ell-L)
        verify("3003" if d == 1 else "0330", s*s+r*r-100)
    m = binary("D", "0011")
    verify("0021", a0*binary("B", "0021")+b0*binary("A", "0021")+q1*l2+q2*m-G)
    verify("0013", q1*binary("C", "0012")+q2*s1+m*l1-J)


def cubic(rs, p):
    a, b, c = rs
    return [-a*b*c % p, (a*b+a*c+b*c) % p, (-a-b-c) % p, 1]


def side(a, b, p):
    # The first four coefficients solve uniquely for the two linear forms.
    M = sp.Matrix([b+[0], [0]+b, a+[0], [0]+a]).T
    need(M[:4, :].det() % p != 0, "binary pivot")
    q = x+y*t+z*t**2
    def co(f, n):
        a = sp.Poly(f, t)
        return sp.Matrix([a.nth(i) for i in range(n)])
    sol = M[:4, :].inv_mod(p)*co(H-q**2, 4)
    d, e = sol[0]+sol[1]*t, sol[2]+sol[3]*t
    eq = [(M*sol)[4]+z*z, *co(d*e+L**2*w+2*h*q-K, 3), (100-h*h)*w-1]
    polys = [sp.Poly(f, *VARS, modulus=p) for f in eq]
    need(int(polys[0].coeff_monomial(1)) % p != 0, "constant residual")
    return polys


def top(f, degree):
    items = [(ex, a) for ex, a in f.terms()]
    weight = lambda ex: sum(j*k for j, k in zip(ex, WEIGHTS))
    need(max(weight(ex) for ex, a in items) == degree, "weighted degree")
    return sum(a*sp.prod(v**i for v, i in zip(VARS, ex))
               for ex, a in items if weight(ex) == degree)


def solve_side(a, b, p):
    eqs = side(a, b, p)
    initial = [top(f, d) for f, d in zip(eqs, [2, 4, 4, 4, 10])]
    encode = lambda polys: ",".join(str(g).replace("**", "^") for g in polys)
    script = f"""
ring r={p},(x,y,z,w,h),dp;
option(redSB);
ideal I={encode(f.as_expr() for f in eqs)};
ideal J={encode(initial)};
print(reduce(1,std(J+ideal(x-1))));
print(reduce(1,std(J+ideal(y-1))));
print(reduce(1,std(J+ideal(z-1))));
ideal G=std(I);
print(vdim(G));
ring a=char(r),(x,y,z,w,h),lp;
short=0;
ideal T=fglm(r,G);
print(size(T));
poly f=T[1];
print(f);
print(reduce(x,T));
print(reduce(y,T));
print(reduce(z,T));
print(reduce((100-h^2)*reduce(w,T)-1,T));
setring r;
ideal checkback=imap(a,T);
print(size(reduce(checkback,G)));
quit;
"""
    output = subprocess.run(["Singular", "-q"], input=script, text=True, check=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout
    lines = output.strip().splitlines()
    need(len(lines) == 11 and lines[:5] == ["0", "0", "0", "106", "5"] and
         lines[-2:] == ["0", "0"], "boundary or lex basis "+output[:250])
    polys = lines[5:9]
    need(all(re.fullmatch(r"[h0-9+*^-]+", g) for g in polys), "univariate output")
    return [g.replace("h", "x") for g in polys]


def test(p):
    roots = [r for r in range(p) if (pow(r, 6, p)-10*r+5) % p == 0]
    need(sp.isprime(p) and len(roots) == 6, "six distinct roots")
    code = [Path(__file__).with_name("dihedral_pair.gp").read_text()]
    for pair in combinations(roots[1:], 2):
        a = cubic([roots[0], *pair], p)
        b = cubic([r for r in roots[1:] if r not in pair], p)
        f, *q = solve_side(a, b, p)
        code.append(f"iferr(verifyPair({a},{b},{f},[{','.join(q)}],{p}),"
                    "err,print(err);quit(1));")
    with TemporaryDirectory() as work:
        source = Path(work)/"pairs.gp"
        source.write_text("\n".join(code)+"\n")
        out = subprocess.run(["gp", "-q", "-f", "-s", "256M", source.name],
                             cwd=work, text=True, check=True,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout
    need(out.strip().splitlines() == [f"PAIR_OK {p} 11236"]*10, "pair test "+out[:300])
    print(f"Prime {p}, ten partitions, 106 side values each, no compatible pair.")


if __name__ == "__main__":
    check_rows()
    for prime in (839, 3329):
        test(prime)
    print("Dihedral row identities, boundary and cross determinants verified.")
