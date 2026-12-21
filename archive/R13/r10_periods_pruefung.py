"""Exact finite checks for the R11 four-direction exclusion.

The global analytic proof is r10_periods_viererausschluss.md.
No numerical period samples or gamma approximations enter these checks.
Python 3 + SymPy. This is not a formal proof-assistant verification.
"""
import json
import sympy as sp

n = sp.symbols("n", nonnegative=True)
def ratio(m, z):
    a = sp.Rational(m+1, 6)
    return (z+a)**5 / sp.prod(z+a+sp.Rational(k,6) for k in range(1,6))

u_ratio = sp.factor((n+2)/(n+1)*(6*n+4)/(6*n+10)
                   *ratio(0,n+1)/ratio(4,n))
u_target = (3*n+2)*(6*n+7)**6/((3*n+5)*(6*n+5)**5*(6*n+11))
assert sp.cancel(u_ratio-u_target) == 0
v_ratio = sp.factor((6*n+7)/(6*n+1)*(6*n+3)/(6*n+9)
                   *ratio(1,n)/ratio(3,n))
v_target = (3*n+1)**5*(3*n+4)*(6*n+7)/((3*n+2)**6*(6*n+1))
assert sp.cancel(v_ratio-v_target) == 0

u_num, u_den = sp.fraction(sp.factor(u_ratio-1))
v_num, v_den = sp.fraction(sp.factor(1-v_ratio))
for pol in [u_num,u_den,v_num,v_den]:
    assert all(c > 0 for c in sp.Poly(pol,n).all_coeffs())

# Gamma(k/6), k=1,...,5, are positive formal variables.
# All arguments outside (0,1] in the proof have been reduced by recurrence.
g1,g2,g3,g4,g5,C = sp.symbols("g1 g2 g3 g4 g5 C", positive=True)
d = {
    0:C*g1*g2*g3*g4/g5**5,
    1:6*C*g5*g1*g2*g3/g4**5,
    3:36*C*g3*g4*g5*g1/g2**5,
    4:54*C*g2*g3*g4*g5/g1**5,
}
asymptotic = {
    0:g2*g3*g4*g5/g1**5,
    1:g3*g4*g5*g1/(6*g2**5),
    3:g5*g1*g2*g3/(36*g4**5),
    4:g1*g2*g3*g4/(54*g5**5),
}
assert sp.cancel(d[0]*asymptotic[0]-d[4]*asymptotic[4]) == 0
assert sp.cancel(d[1]*asymptotic[1]-d[3]*asymptotic[3]) == 0

d0,d1,d3,d4 = sp.symbols("d0 d1 d3 d4", positive=True)
f = sp.symbols("f0:5", real=True)
b2 = sp.symbols("b2", real=True)
b = [-2*d0, 2*d1, b2, 2*d3, -2*d4]
zeta = (1+sp.sqrt(3)*sp.I)/2
periods = [sp.simplify(sp.expand(sum(b[m]*f[m]*zeta**((2-m)*j)
                                  for m in range(5))))
           for j in range(6)]
U = d0*f[0]-d4*f[4]
V = d1*f[1]-d3*f[3]
assert sp.simplify(sp.im(periods[1])-sp.sqrt(3)*(V-U)) == 0
assert sp.simplify(sp.im(periods[2])-sp.sqrt(3)*(V+U)) == 0
assert sp.simplify(periods[5]-sp.conjugate(periods[1])) == 0
assert sp.simplify(periods[4]-sp.conjugate(periods[2])) == 0
assert sp.simplify(periods[3]-sum(b[m]*f[m]*(-1)**m for m in range(5))) == 0

U0,V0,Ud,Vd = sp.symbols("U V Uprime Vprime", real=True)
imaginary_jet = sp.sqrt(3)*sp.Matrix([[V0-U0,V0+U0],
                                   [Vd-Ud,Vd+Ud]])
assert sp.expand(imaginary_jet.det()+6*(U0*Vd-Ud*V0)) == 0

phases = [zeta**2,zeta,zeta**-1,zeta**-2]
vandermonde = sp.Matrix([[r**j for j in range(4)] for r in phases])
vandermonde_det = sp.simplify(sp.expand_complex(vandermonde.det()))
assert vandermonde_det != 0
assert sp.simplify(vandermonde_det
                  -sp.prod(phases[j]-phases[i]
                           for i in range(4) for j in range(i+1,4))) == 0

# The explicit remaining Hodge generator is the cross product of
# the two real period rows, normalized by the R09 nonzero Wronskian.
P,B0,B3,Pd,B0d,B3d = sp.symbols("P B0 B3 Pprime B0prime B3prime")
W=P*B0d-Pd*B0
A=(B0*B3d-B0d*B3)/W
Ccoef=(B3*Pd-B3d*P)/W
assert sp.cancel(A*P+Ccoef*B0+B3) == 0
assert sp.cancel(A*Pd+Ccoef*B0d+B3d) == 0

if __name__ == "__main__":
    print(json.dumps({
        "u_next_over_u":str(u_ratio),
        "v_next_over_v":str(v_ratio),
        "positive_numerator_u_ratio_minus_one":str(sp.expand(u_num)),
        "positive_numerator_one_minus_v_ratio":str(sp.expand(v_num)),
        "gamma_asymptotic_pair_identities":"both exact",
        "imaginary_period_phases":"both exact; conjugate partners checked",
        "imaginary_jet_determinant":str(sp.factor(imaginary_jet.det())),
        "four_by_four_vandermonde_determinant":str(vandermonde_det),
        "remaining_hodge_generator":"both real period equations identically zero",
        "sympy_version":sp.__version__,
        "status":"all exact checks passed",
        "scope":"analytic inequalities and asymptotic limits are proved in the accompanying note"
    },indent=2))
