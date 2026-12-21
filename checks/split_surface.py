"""An explicit surface on the Dwork sextic. Requires Singular and SymPy."""
from itertools import product
from math import comb, gcd
import subprocess

import sympy as sp

from fermat_five import A, C, check, gram_entry, group, hermitian, mu, times


# Coordinates in three consecutive pairs. Kp cuts the sign with small test
# intersection, Km the sign with large test intersection.
EQUATIONS = """
poly r=x*y; poly s=z*w; poly t=h*j;
poly a=x^3-y^3; poly b=x^3+y^3;
poly c=z^3-w^3; poly d=z^3+w^3;
poly e=h^3-j^3; poly f=h^3+j^3;
poly q=r+s+t; poly F=x^6+y^6+z^6+w^6+h^6+j^6-10*r*s*t;
poly H=r^2*t^2*d^2-s*a^2*e^2;
poly Gp=(s-t)*a*b*c*e-r*d*f*(a^2-2*r*s*t);
poly Gm=(s-t)*a*b*c*e+r*d*f*(a^2-2*r*s*t);
option(redSB);
ideal J=std(ideal(q,F,H));
ideal Kp=std(quotient(J,ideal(Gm)));
ideal Km=std(quotient(J,ideal(Gp)));
"""

PLANES = [A, (3, 5, 7, 5, 0, 12, 22, 13, 4), (2, 5, 7, 14, 0, 13, 22, 17, 1),
          (20, 20, 5, 20, 19, 14, 20, 16, 11), C]
PHASES = [(i, j, (-i-j) % 6) for i in range(2) for j in range(6)]
LENGTHS = [
    [10]*12,
    [12, 12, 12, 16, 14, 16, 8, 8, 10, 14, 14, 10],
    [14, 12, 16, 16, 16, 12, 20, 18, 14, 14, 18, 20],
    [20, 20, 20, 20, 20, 20, 20, 22, 20, 16, 20, 16],
    [18, 18, 12, 12, 12, 12, 18, 8, 12, 8, 12, 8],
]


def singular(code):
    result = subprocess.run(["Singular", "-q"], input=code+"\nquit;\n", text=True,
                            capture_output=True, check=True)
    check(not result.stderr and "?" not in result.stdout, "Singular diagnostics")
    return [tuple(map(int, row.split())) for row in result.stdout.splitlines() if row.strip()]


def signs_and_resolution():
    stats = """
ideal together=std(ideal(q,F,H,Gp,Gm));
print(reduce(Gp*Gm,J)==0);
print(reduce(Gp,Kp)==0);
print(reduce(Gm,Km)==0);
print(string(dim(J))+" "+string(mult(J)));
print(string(dim(Kp))+" "+string(mult(Kp)));
print(string(dim(Km))+" "+string(mult(Km)));
print(dim(together));
"""
    betti = """
resolution freeRes=mres(Km,0);
intmat T=betti(freeRes);
int k;
for(int i=1;i<=nrows(T);i++){
  for(k=1;k<=ncols(T);k++){
    if(T[i,k]>0){print(string(k-1)+" "+string(i+k-2)+" "+string(T[i,k]));}
  }
}
"""
    for p in (0, 5):
        code = f"ring rr={p},(x,y,z,w,h,j),dp;\n"+EQUATIONS+stats
        rows = singular(code+(betti if not p else ""))
        check(rows[:7] == [(1,), (1,), (1,), (3, 168), (3, 84), (3, 84), (2,)],
              f"proper split in characteristic {p}")
        if p == 0:
            resolution = sorted(rows[7:])
    check(resolution == [(0, 0, 1), (1, 2, 1), (1, 6, 1), (1, 14, 7),
                         (1, 15, 11), (1, 16, 42), (2, 8, 1), (2, 16, 28),
                         (2, 17, 209), (3, 17, 6), (3, 18, 316), (4, 18, 1),
                         (4, 19, 167), (5, 20, 16), (5, 21, 7)], "graded resolution")
    def degrees(i):
        return [d for j, d, n in resolution if j == i for _ in range(n)]
    a, b = degrees(1), degrees(2)
    a.remove(6)
    b.remove(8)
    rank = len(b)-len(a)+1
    c1 = sum(a)-sum(b)
    twice = c1**2+sum(d*d for d in a)-sum(d*d for d in b)
    check((rank, c1, twice) == (177, -3064, 2*4667565), "syzygy bundle")
    t = max(max(degrees(3)), max(a)+6)
    check((t, c1+t*rank, twice//2+(rank-1)*t*c1+comb(rank, 2)*t*t) ==
          (22, 830, 342541), "generation bound and twist")
    print("Both degree-84 signs, Betti table and bundle Chern arithmetic verified.")


def mapping(v, exponents):
    # The graph uses X,Y,Z as first coordinates of the three pairs.
    coords = []
    for i, h in enumerate("XYZ"):
        row = v[3*i:3*i+3]
        val = "+".join(f"({x%5}+{x//5}*u)*{w}" for x, w in zip(row, "XYZ"))
        g = times([13]*exponents[i])
        coords.extend((h, f"({g%5}+{g//5}*u)*({val})"))
    return ",".join(coords)


def intersection_rows():
    code = "ring rr=(5,u),(x,y,z,w,h,j),dp;\nminpoly=u^2-2;\n"+EQUATIONS
    code += """
ideal MP=minbase(Kp); ideal MM=minbase(Km);
ring rt=(5,u),(X,Y,Z),dp;
minpoly=u^2-2;
map mp;
ideal I0,I1;
"""
    for v in PLANES:
        for ex in PHASES:
            code += f"mp=rr,{mapping(v, ex)};\n"
            code += """if(mp(F)!=0){print(-1);}
I0=std(mp(MP)); I1=std(mp(MM));
print(string(dim(I0))+" "+string(mult(I0))+" "+string(dim(I1))+" "+string(mult(I1)));
"""
    data = singular(code)
    check(len(data) == 60 and all(d == e == 1 and a+b == 28 for d, a, e, b in data),
          "both proper intersections and complementary lengths")
    rows = [[a for _, a, _, _ in data[i:i+12]] for i in range(0, 60, 12)]
    check(rows == LENGTHS, "60 pairs of intersection lengths")
    return rows


def norm():
    check(len(set(group)) == 1296 and all(hermitian(v) for v in PLANES), "graphs")
    check(set(times([13]*i) for i in range(6)) == set(mu), "primitive sixth root")
    weights = {(a, b, (-a-b) % 6) for a, b in product(range(6), repeat=2)}
    check({tuple((i+j) % 6 for i in e) for e in PHASES for j in (0, 2, 4)} == weights,
          "all pair phases")
    gram = sp.Matrix([[gram_entry(v, w) for w in PLANES] for v in PLANES])
    check(gram == sp.Matrix([[216, 24, -24, -72, -24], [24, 36, 14, -33, -11],
                             [-24, 14, 36, 33, -14], [-72, -33, 33, 144, 18],
                             [-24, -11, -14, 18, 56]]) and gram.det() == 273375000,
          "independent projected graphs")
    rows = intersection_rows()
    # Use the minus sign. Its lengths are 28 minus the displayed plus lengths.
    n = sp.Matrix([sum(28-a for a in row)-12*14 for row in rows])
    check(list(n) == [48, 22, -22, -66, 18], "twelve times primitive pairings")
    check(2*27*(28-rows[0][0])-9*84 == 216, "specialization detector")
    check(list(108*gram.inv()*n) == [8, 72, -48, -24, 48], "plane coordinates")
    check(9*(n.T*gram.inv()*n)[0] == 456, "direct invariant square")
    coeff = 108*gram.inv()*n
    check(all((6*z) % 16 == 0 for z in coeff), "2-integral expansion after scaling")
    tests = [int(x) for x in n/2]
    check(tests == [24, 11, -11, -33, 9] and gcd(*(x-tests[0] for x in tests)) == 1,
          "unit ideal of plane differences")
    check(6*(36*456) % 5 != 0, "prime five excluded")
    print("D_5 = 216. Projected square 456 from both signs on 60 test planes verified.")


if __name__ == "__main__":
    signs_and_resolution()
    norm()
