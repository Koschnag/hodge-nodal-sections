#!/usr/bin/env python3
"""Exact tests for R16 (historical r15_ prefix): Hodge curve transcendence.

No floating-point recognition and no bounded-height/norm search.
The proof of transcendence and global finite intersection uses the named
primary theorem and analytic arguments in r15_perioden_normkurve.md.
"""
import json
from pathlib import Path
import sympy as sp

x, p, kappa = sp.symbols("x p kappa")
a, b, d = sp.symbols("a b d")
A, C, z = sp.symbols("A C z")
Pi, Gamma13 = sp.symbols("Pi Gamma13", positive=True)

# Gamma relations, used only algebraically after reflection and duplication.
gam = {
    sp.Rational(1,3): Gamma13,
    sp.Rational(2,3): 2*Pi/(sp.sqrt(3)*Gamma13),
    sp.Rational(1,2): sp.sqrt(Pi),
}
gam[sp.Rational(1,6)] = (
    2**sp.Rational(2,3)*sp.sqrt(Pi)*gam[sp.Rational(1,3)]
    /gam[sp.Rational(2,3)]
)
gam[sp.Rational(5,6)] = 2*Pi/gam[sp.Rational(1,6)]
g = lambda n: gam[sp.Rational(n,6)]
const = 2*sp.sqrt(Pi)/(9*sp.sqrt(3))
dm = [
    const*g(1)*g(2)*g(3)*g(4)/g(5)**5,
    6*const*g(5)*g(1)*g(2)*g(3)/g(4)**5,
    sp.Rational(16,3),
    36*const*g(3)*g(4)*g(5)*g(1)/g(2)**5,
    54*const*g(2)*g(3)*g(4)*g(5)/g(1)**5,
]
dm = [sp.simplify(v) for v in dm]
tau = dm[1]
assert sp.simplify(tau-3*Gamma13**6/(4*Pi**3)) == 0
assert sp.simplify(dm[0]-tau**2/18) == 0
assert sp.simplify(dm[3]-8/tau) == 0
assert sp.simplify(dm[4]-4/(3*tau**2)) == 0

# Exact geometric Gram form and the rational change of projective coordinates.
G = sp.Matrix([[3,-29,-29],[-29,3,579],[-29,579,3]])/18
h = sp.Matrix([A,C,1])
q = sp.factor((h.T*G*h)[0])
assert sp.expand(54*q-(3*A-29*(C+1))**2
                 -32*(C+1)**2+864*(C-1)**2) == 0
C_of_p = -(1+p)/(1-p)
A_of_pz = (2*z-sp.Rational(58,3)*p)/(1-p)
F = z*z/6+sp.Rational(16,27)*p*p-16
assert sp.cancel(q.subs({A:A_of_pz,C:C_of_p})
                 -4*F/(1-p)**2) == 0

# Exact first hypergeometric coefficients.
c1 = [
    sp.Rational(m+1,6)**5
    /sp.prod(sp.Rational(m+1+j,6) for j in range(1,6))
    for m in range(5)
]
assert c1 == [
    sp.Rational(1,720), sp.Rational(4,315), sp.Rational(81,2240),
    sp.Rational(64,945), sp.Rational(625,6048)
]
# x=psi/d1 and kappa=d1**6. Terms omitted from H_m start in x**12.
H = [1+c*kappa*x**6 for c in c1]
u_exact = (H[0]/(18*x*x)+sp.Rational(4,3)*x*x*H[4])/H[2]
v_exact = (H[1]/x+8*x*H[3])/H[2]
p_exact = sp.cancel(sp.diff(v_exact,x)/sp.diff(u_exact,x))
z_exact = sp.cancel(2*(v_exact-p_exact*u_exact))

# Independent direct period determinant construction for the same truncated H.
P = x*x*H[2]
B = -H[0]/9+2*x*H[1]-sp.Rational(29,3)*P+16*x**3*H[3]-sp.Rational(8,3)*x**4*H[4]
N = B.subs(x,-x)
W2 = P*sp.diff(B,x)-sp.diff(P,x)*B
CC = sp.cancel((N*sp.diff(P,x)-sp.diff(N,x)*P)/W2)
AA = sp.cancel((B*sp.diff(N,x)-sp.diff(B,x)*N)/W2)
assert sp.cancel((-CC-1)/(1-CC)-p_exact) == 0
assert sp.cancel((AA-sp.Rational(29,3)*(CC+1))/(1-CC)-z_exact) == 0
assert sp.cancel(p_exact.subs(x,-x)+p_exact) == 0
assert sp.cancel(z_exact.subs(x,-x)+z_exact) == 0

p_series = sp.series(p_exact,x,0,8).removeO().expand()
z_series = sp.series(z_exact,x,0,7).removeO().expand()
expected_p = 9*x-72*x**3+216*x**5+(sp.Rational(963,2240)*kappa-1728)*x**7
expected_z = 1/x+24*x-48*x**3+(384-sp.Rational(151,2520)*kappa)*x**5
assert sp.expand(p_series-expected_p) == 0
assert sp.expand(z_series-expected_z) == 0

# Formal inversion through p**7, required for the Laurent coefficient at p**5.
inverse = p/9
for n in (3,5,7):
    coeff = sp.symbols("coefficient")
    residual = sp.series(p_series.subs(x,inverse+coeff*p**n),p,0,n+1).removeO().coeff(p,n)
    inverse += sp.solve(residual,coeff)[0]*p**n
assert sp.series(p_series.subs(x,inverse)-p,p,0,8).removeO().expand() == 0
zp = sp.series(z_series.subs(x,inverse),p,0,6).removeO().expand()
expected_zp = (
    9/p+sp.Rational(16,9)*p+sp.Rational(40,729)*p**3
    +(sp.Rational(640,59049)-sp.Rational(7,34012224)*kappa)*p**5
)
assert sp.expand(zp-expected_zp) == 0
transcendental_coefficient = sp.diff(zp.coeff(p,5),kappa)
assert transcendental_coefficient == -sp.Rational(7,34012224)
assert sp.cancel((zp-9/p-sp.Rational(16,9)*p-sp.Rational(40,729)*p**3)/p**5
                 -(sp.Rational(640,59049)-sp.Rational(7,34012224)*kappa)) == 0

# Direct indicial calculation for L=d^5/dpsi^5-psi*(psi*d/dpsi+1)^5.
rho = sp.symbols("rho")
fall = lambda n: sp.prod(rho-j for j in range(n))
indicial = sp.factor(-6*fall(5)-15*fall(4))
assert sp.expand(indicial+3*rho*(rho-1)*(rho-2)*(rho-3)*(2*rho-3)) == 0

# Derivative identities used for norm monotonicity/convexity.
u, up, pp, zz = sp.symbols("u u_psi p_psi z", real=True)
zp_first = -2*u
zp_second = -2*up/pp
F_first = sp.Rational(1,3)*zz*zp_first+sp.Rational(32,27)*p
F_second = sp.Rational(1,3)*(zp_first**2+zz*zp_second)+sp.Rational(32,27)
assert sp.expand(F_second-(4*u*u/3-2*zz*up/(3*pp)+sp.Rational(32,27))) == 0
assert sp.simplify(F.subs({p:1,z:sp.Rational(32,3)})) == sp.Rational(32,9)
assert sp.simplify(F_first.subs({p:1,zz:sp.Rational(32,3),u:sp.Rational(4,3)})) == -sp.Rational(224,27)
F_initial = sp.series(F.subs(z,expected_zp),p,0,3).removeO().expand()
assert sp.expand(F_initial-(sp.Rational(27,2)/p**2-sp.Rational(32,3)+sp.Rational(104,81)*p**2)) == 0

summary = {
    "round": "R16, historical r15_ filename prefix",
    "gamma_d1": str(tau),
    "gamma_relations": "d0=d1^2/18, d3=8/d1, d4=4/(3*d1^2), d2=16/3",
    "first_H_coefficients": [str(v) for v in c1],
    "p_of_x": str(p_series),
    "z_of_x": str(z_series),
    "x_of_p": str(inverse),
    "z_of_p_through_degree_5": str(zp),
    "coefficient_of_d1_power_6_in_p5": str(transcendental_coefficient),
    "same_series_from_direct_period_determinants": True,
    "norm": str(q),
    "normalized_norm_F": str(F),
    "F_first_derivative": str(F_first),
    "F_second_derivative": str(F_second),
    "F_at_p_1": "32/9",
    "F_near_p_0": str(F_initial),
    "PF_indicial_at_psi_1": str(indicial),
    "PF_exponents": ["0","1","2","3","3/2"],
    "status": "all exact tests passed",
    "limits": [
        "No rational-point or Hodge-conjecture conclusion from the transcendental coefficient alone.",
        "The source theorem, meromorphic endpoint argument and finite-intersection theorem are proved in the note.",
        "No new bounded-height or bounded-norm search was performed.",
    ],
}
if __name__ == "__main__":
    destination = Path(__file__).with_name("r15_perioden_normkurve_zertifikat.json")
    destination.write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(summary,indent=2,ensure_ascii=False))

