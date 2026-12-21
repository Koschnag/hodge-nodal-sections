"""Exact finite checks for R12's period convexity and coefficient bounds.

The global geometric and analytic arguments are in r12_perioden_rationalitaet.md.
No floating-point period search or numerical rationality recognition is used.
Python 3 + SymPy. This is not a formal proof-assistant verification.
"""
import json
import sympy as sp

# Wronskian under division by a nonzero common function.
P,P1,P2,r,r1,r2,s,s1,s2 = sp.symbols("P P1 P2 r r1 r2 s s1 s2")
jet = sp.Matrix([
    [P, P*r, P*s],
    [P1, P1*r+P*r1, P1*s+P*s1],
    [P2, P2*r+2*P1*r1+P*r2, P2*s+2*P1*s1+P*s2],
])
wronskian = sp.factor(jet.det())
assert sp.expand(wronskian-P**3*(r1*s2-r2*s1)) == 0

# Tangent coefficients, with formal differentiation on the jet variables.
C = -s1/r1
A = r*s1/r1-s
def deriv(expr):
    return sp.diff(expr,r)*r1+sp.diff(expr,r1)*r2+sp.diff(expr,s)*s1+sp.diff(expr,s1)*s2
Cp = sp.factor(deriv(C))
Ap = sp.factor(deriv(A))
assert sp.cancel(Cp+(r1*s2-r2*s1)/r1**2) == 0
assert sp.cancel(Ap+r*Cp) == 0
assert sp.cancel(deriv(A+C)-(1-r)*Cp) == 0
assert sp.cancel(Ap/Cp+r) == 0
assert sp.cancel(A+C*r+s) == 0
assert sp.cancel(C*r1+s1) == 0

# The exact initial jets. Higher f_m terms start six powers later.
x = sp.symbols("x",positive=True)
d0,d1,d2,d3,d4 = sp.symbols("d0 d1 d2 d3 d4",positive=True)
p=x**2
b=-2*d0+2*d1*x+(1-2*d2)*x**2+2*d3*x**3-2*d4*x**4
nn=b.subs(x,-x)
w3=sp.det(sp.Matrix([[sp.diff(f,x,k) for f in [p,b,nn]] for k in range(3)]))
assert sp.factor(w3.subs(x,0)) == 16*d0*d1
w2=p*sp.diff(b,x)-sp.diff(p,x)*b
CC=sp.factor((nn*sp.diff(p,x)-sp.diff(nn,x)*p)/w2)
AA=sp.factor((b*sp.diff(nn,x)-sp.diff(b,x)*nn)/w2)
assert sp.limit(CC,x,0,dir="+") == -1
assert sp.simplify(sp.limit((CC+1)/x,x,0,dir="+")+d1/d0) == 0
assert sp.simplify(sp.limit(x*AA,x,0,dir="+")-2*d1) == 0

# The exact coefficient majorant for H_3.
n=sp.symbols("n",nonnegative=True)
a=sp.Rational(2,3)
R3=(n+a)**5/sp.prod(n+a+sp.Rational(k,6) for k in range(1,6))
h_ratio=(2*n+1)*(n+1)/(2*(n+2)**2)
difference=sp.factor(h_ratio-R3)
numerator,denominator=sp.fraction(difference)
assert all(c>0 for c in sp.Poly(numerator,n).all_coeffs())
assert all(c>0 for c in sp.Poly(denominator,n).all_coeffs())
expected_numerator=3672*n**5+17280*n**4+30747*n**3+26266*n**2+10843*n+1732
expected_denominator=18*(n+1)*(n+2)**2*(2*n+3)*(3*n+4)*(6*n+5)*(6*n+7)
assert sp.cancel(difference-expected_numerator/expected_denominator) == 0
c31=sp.factor(R3.subs(n,0))
assert c31 == sp.Rational(64,945)
eta=8*c31
assert eta == sp.Rational(512,945)
majorant=1+6*eta
assert majorant == sp.Rational(1339,315)
assert 6-majorant == sp.Rational(551,315)>0

# Sum (n+1)h_n = 2, by the positive binomial series and its integral.
t=sp.symbols("t",real=True)
integral=sp.integrate((1-t)**sp.Rational(-1,2),(t,0,1))
assert integral == 2

# Jensen and gamma recurrence reduce the d1/d3 lower bound to this rational number.
jensen_lower_bound=sp.Rational(1,6)*2**6*sp.Rational(3,4)**2
assert jensen_lower_bound == 6

# D(1)=0 gives K=4E/P-1, and E/P > d2=16/3.
K_lower_bound=4*sp.Rational(16,3)-1
assert K_lower_bound == sp.Rational(61,3)

# Integer consequence after d>=1, b<=-d-1.
def minimum_a(d):
    return (61*d)//3+d+2
assert minimum_a(1) == 23
integer_examples={d:minimum_a(d) for d in range(1,7)}

if __name__=="__main__":
    print(json.dumps({
        "third_wronskian_identity":str(wronskian),
        "third_wronskian_at_fermat":"16*d0*d1 > 0",
        "C_derivative":str(Cp),
        "A_derivative_identity":"A' = -r*C'",
        "sum_derivative_identity":"(A+C)' = (1-r)*C'",
        "C_at_fermat":"-1",
        "C_linear_fermat_coefficient":"-d1/d0",
        "A_leading_fermat_term":"2*d1/psi",
        "positive_coefficient_majorant_numerator":str(numerator),
        "H3_plus_6tH3prime_upper_bound":str(majorant),
        "d1_over_d3_strict_lower_bound":str(jensen_lower_bound),
        "endpoint_derivative_gap":str(6-majorant),
        "K_strict_lower_bound":str(K_lower_bound),
        "integer_lower_bounds_for_a":integer_examples,
        "global_coefficient_height_exclusion":22,
        "sympy_version":sp.__version__,
        "status":"all exact checks passed",
        "scope":"geometric nonvanishing, Rolle argument and endpoint inequalities are proved in the accompanying note"
    },indent=2))

