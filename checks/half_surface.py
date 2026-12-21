"""Degree-54 sign ideals, a local ruling, and the integral class. Needs Singular."""
from math import comb

import sympy as sp

from fermat_five import check
from split_surface import EQUATIONS, singular


SIGNS = EQUATIONS.split("poly H=")[0] + """
poly U=s*(s*h^2+j^4);
poly V=r*(r*h^2+j^4);
poly L=b*U-ii*d*V;
poly Pr=4*h*j^2*r^2+(7*h^2*j^3-h^5)*r+j^4*(h^3+j^3);
poly Ps=4*h*j^2*s^2+(7*h^2*j^3-h^5)*s+j^4*(h^3+j^3);
poly Ap=s*Ps*a+ii*r*Pr*c;
poly Am=s*Ps*a-ii*r*Pr*c;
option(redSB);
ideal J=std(ideal(q,F,L));
ideal Kp=std(quotient(J,ideal(Am)));
ideal Km=std(quotient(J,ideal(Ap)));
print(reduce(Ap*Am,J)==0);
print(reduce(Ap,Kp)==0);
print(reduce(Am,Km)==0);
print(string(dim(J))+" "+string(mult(J)));
print(string(dim(Kp))+" "+string(mult(Kp)));
print(string(dim(Km))+" "+string(mult(Km)));
print(dim(std(ideal(q,F,L,Ap,Am))));
"""

RESOLUTION = """
resolution freeRes=mres(Kp,0);
intmat T=betti(freeRes);
int k;
for(int i=1;i<=nrows(T);i++){
  for(k=1;k<=ncols(T);k++){
    if(T[i,k]>0){print(string(k-1)+" "+string(i+k-2)+" "+string(T[i,k]));}
  }
}
"""

PLANE = """
ideal plane=y-2*x,w-2*z,j-2*h;
print(reduce(F,std(plane))==0);
ideal Ip=std(Kp+plane);
ideal Im=std(Km+plane);
print(string(dim(Ip))+" "+string(mult(Ip)));
print(string(dim(Im))+" "+string(mult(Im)));
"""


def signs():
    prefix = "ring rr=(0,ii),(x,y,z,w,h,j),dp; minpoly=ii^2+1;\n"
    base = singular(prefix+SIGNS+RESOLUTION)
    mod5 = singular("ring rr=5,(x,y,z,w,h,j),dp; number ii=2;\n"+SIGNS+PLANE)
    check(base[:7] == mod5[:7] == [(1,), (1,), (1,), (3, 108), (3, 54), (3, 54), (2,)],
          "proper complementary signs over Q(i) and F5")
    check(mod5[7:] == [(1,), (1, 11), (1, 7)], "two proper plane intersections")
    lengths = [m for _, m in mod5[8:]]
    check(sum(lengths) == 2*9 and [54*m-9*54 for m in lengths] == [108, -108],
          "complementary lengths and detector values")
    shifts = sorted(base[7:])
    check(shifts == [(0, 0, 1), (1, 2, 1), (1, 6, 1), (1, 9, 20),
                     (2, 8, 1), (2, 10, 30), (2, 11, 38), (3, 11, 12), (3, 12, 72),
                     (4, 12, 2), (4, 13, 42), (5, 14, 8)], "minimal polynomial resolution")
    print("Both degree-54 signs verified. D_5 = 108 and -108.")
    return shifts


def square_test():
    # r+s+z=0 in the chart j=1, h=z. K is the sextic coefficient plus 6.
    r, z, C, K = sp.symbols("r z C K")
    s = -z-r
    U, V = s*(s*z**2+C), r*(r*z**2+C)
    D = K*r*s*z-(z**3+1)**2
    N = sp.Poly(-D*(r*z**2+C)**2-4*r*(U**2-V**2), r)
    check(N.degree() == 4 and sp.expand(N.nth(4)-z**2*((K-16)*z**3+16*C)) == 0,
          "leading coefficient")
    check(sp.expand(N.nth(0)-C**2*(z**3+1)**2) == 0, "constant term")
    check(sp.expand(N.nth(1).subs({K: 16, z: -1})-4*(C-1)*(3*C+1)) == 0,
          "linear coefficient at z=-1")
    alt = {K: 16, C: -sp.Rational(1, 3)}
    Y = sp.cancel(N.nth(1).subs(alt)/(-sp.Rational(2, 3)*(z**3+1)))
    check((N.nth(2).subs(alt)-Y**2).subs(z, -1) == -sp.Rational(608, 9),
          "second root excluded")
    P = 4*z*r**2+(7*z**2-z**5)*r+(z**3+1)
    check(sp.expand(N.as_expr().subs({K: 16, C: 1})-P**2) == 0,
          "square at coefficient ten")
    print("The two-parameter polynomial-square test singles out (k,C)=(10,1).")


def ruling():
    # In the slice hj=-1, a and d are local coordinates.
    a, d, u, v, t = sp.symbols("a d u v t")
    r, s, h = 2+t*v, -1-t*v, 1+t*u
    j = -1/h
    F = (t*a)**2+(t*d)**2+(h**3-j**3)**2-4*s**3+4*r*s
    L = 4*sp.sqrt(2)*s*(s*h**2+j**4)-sp.I*t*d*r*(r*h**2+j**4)

    def P(x):
        return 4*h*j**2*x**2+(7*h**2*j**3-h**5)*x+j**4*(h**3+j**3)

    def jet(poly, degree):
        return sp.series(poly, t, 0, degree+1).removeO().expand()

    N = a**2+d**2+8*v**2+36*u**2
    lin = 4*sp.sqrt(2)*(v+6*u)-6*sp.I*d
    check(sp.expand(jet(F, 2)-t**2*N) == 0 and sp.expand(jet(L, 1)-t*lin) == 0, "tangent cone")
    # The factors multiplying b and c vanish at the origin, so their constant
    # values suffice for the linear terms in L and A.
    factors = []
    for sign in (1, -1):
        A = t*a*s*P(s)+sign*2*sp.I*r*P(r)
        factor = -12*a+sign*4*sp.I*(8*v-6*u)
        check(sp.expand(jet(A, 1)-t*factor) == 0, "ruling form")
        factors.append(factor)
    restricted = N.subs(d, sp.solve(lin, d)[0])
    check(sp.expand(144*restricted-sp.prod(factors)) == 0, "two distinct ruling lines")
    print("Real node and complementary ruling lines verified.")


def arithmetic(shifts):
    z = sp.Symbol("z")
    numerator = sum((-1)**i*n*z**j for i, j, n in shifts)
    h = sp.Poly(sp.cancel(numerator/(1-z)**3), z)
    degree, slope = h.eval(1), h.diff().eval(1)
    genus = 1+slope-degree
    square = 2*genus-2-3*degree
    primitive = square-degree**2/12
    check((degree, slope, genus, square, primitive) == (54, 213, 160, 156, -87),
          "hyperplane curve and its primitive square")
    check(4*primitive+84**2//12 == 240, "old nef curves")
    for d in range(1, 54):
        for n in range(-3, 4):
            if n and 7*d >= 174*abs(n) and (d-54*n) % 12 == 0:
                check(abs(n) == 1 and (d-54)//12+9 < 9, "residual degree")
    check(7*53 < 174*3, "all larger absolute coefficients excluded")

    def degrees(i):
        return [j for k, j, n in shifts if k == i for _ in range(n)]
    a, b = degrees(1), degrees(2)
    a.remove(6)
    b.remove(8)
    rank = len(b)-len(a)+1
    t = max(max(degrees(3)), max(a)+6)
    p = sum(a)-sum(b)
    twice = p**2+sum(d*d for d in a)-sum(d*d for d in b)
    check((rank, t, p, twice) == (48, 15, -536, 2*140661), "kernel Chern data")
    c, e = p+t*rank, twice//2+(rank-1)*t*p+comb(rank, 2)*t*t
    total = 12*e+comb(12, 2)*c*c
    twist = -3*c
    check((c, e, total, 12*c+4*twist, total+36*c*twist+6*twist**2+108)
          == (184, 16581, 2433468, 0, 605352), "determinant-zero bundle")
    check(2*54-2*12 == 84 and 12*54 == 108*6 and 144*114 == 16416,
          "ambient corrections and projected square")
    print("Minimality arithmetic and rank-four bundle c2 = A + 605352 eta^2 verified.")


if __name__ == "__main__":
    square_test()
    ruling()
    arithmetic(signs())
