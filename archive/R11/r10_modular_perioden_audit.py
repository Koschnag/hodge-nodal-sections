"""Independent exact controls for the modular and four-period audits.

Requires SymPy. No numeric Gamma evaluations or finite parameter sampling.
The accompanying audit notes contain the whole-interval arguments.
"""
import json
import sympy as s

n, k, z = s.symbols("n k z")
raw = ((k+1)/(k-5)*(k-5)**4*(k-2)**2
       / s.prod(k+1-j for j in range(6)))
recurrence = (k-5)**3*(k-2)/(k*(k-1)*(k-3)*(k-4))
assert s.cancel(raw-recurrence) == 0
left = (6*z-1)*(6*z-2)*(6*z-4)*(6*z-5)/6**4
right = (6*z)**3*(6*z+3)/6**4
assert s.cancel(left-s.prod(z-s.Rational(j,6) for j in [1,2,4,5])) == 0
assert s.cancel(right-z**3*(z+s.Rational(1,2))) == 0

def R(m, x):
    a = s.Rational(m+1, 6)
    return (x+a)**5 / s.prod(x+a+s.Rational(l,6) for l in range(1,6))

u_ratio = s.cancel((n+2)/(n+1)*(6*n+4)/(6*n+10)*R(0,n+1)/R(4,n))
v_ratio = s.cancel((6*n+7)/(6*n+1)*(6*n+3)/(6*n+9)*R(1,n)/R(3,n))
assert s.cancel(u_ratio - (3*n+2)*(6*n+7)**6
                /((3*n+5)*(6*n+5)**5*(6*n+11))) == 0
assert s.cancel(v_ratio - (3*n+1)**5*(3*n+4)*(6*n+7)
                /((3*n+2)**6*(6*n+1))) == 0
positive_u = s.Poly(s.together(u_ratio-1).as_numer_denom()[0], n)
positive_v = s.Poly(s.together(1-v_ratio).as_numer_denom()[0], n)
assert all(c > 0 for c in positive_u.all_coeffs())
assert all(c > 0 for c in positive_v.all_coeffs())

# The common positive Mellin prefactor cancels in each equality.
def gamma_reduced(x):
    """Apply Gamma(x+1)=x Gamma(x) explicitly, without heuristic simplification."""
    x = s.Rational(x)
    if x < 0:
        return gamma_reduced(x+1)/x
    if x > 1:
        return (x-1)*gamma_reduced(x-1)
    return s.gamma(x)
def dm_without_common(m):
    return ((-1)**m
        *s.prod(gamma_reduced(s.Rational(j-m,6)) for j in range(5) if j != m)
        /gamma_reduced(s.Rational(5-m,6))**5)
def C(m):
    a = s.Rational(m+1,6)
    return (s.prod(gamma_reduced(a+s.Rational(l,6)) for l in range(1,6))
            /gamma_reduced(a)**5)
assert s.simplify(dm_without_common(0)*C(0)-dm_without_common(4)*C(4)) == 0
assert s.simplify(dm_without_common(1)*C(1)-dm_without_common(3)*C(3)) == 0

# Independent cyclotomic phase check for geometric rotations.
xi = s.Rational(1,2)+s.I*s.sqrt(3)/2
d = s.symbols("d0:5", positive=True)
f = s.symbols("f0:5", real=True)
p0 = f[2]
b0coeff = [-2*d[0],2*d[1],1-2*d[2],2*d[3],-2*d[4]]
def B(j):
    return s.expand(sum(b0coeff[m]*xi**(j*(2-m))*f[m] for m in range(5)))
U = d[0]*f[0]-d[4]*f[4]
V = d[1]*f[1]-d[3]*f[3]
assert s.simplify(s.im(B(1))-s.sqrt(3)*(V-U)) == 0
assert s.simplify(s.im(B(2))-s.sqrt(3)*(V+U)) == 0
vandermonde = s.Matrix([[s.expand(xi**(j*(2-m))) for j in range(3)]
                       for m in [0,1,3]])
assert s.simplify(vandermonde.det()) != 0
uu,vv,up,vp = s.symbols("U V Uprime Vprime")
Wim = s.det(s.Matrix([[s.sqrt(3)*(vv-uu), s.sqrt(3)*(vv+uu)],
                      [s.sqrt(3)*(vp-up), s.sqrt(3)*(vp+up)]]))
assert s.expand(Wim+6*(uu*vp-up*vv)) == 0

print(json.dumps({
    "rank_four_Griffiths_recurrence": str(s.factor(raw)),
    "rank_four_gauge": "exact",
    "u_ratio_minus_one_numerator": str(positive_u.as_expr()),
    "one_minus_v_ratio_numerator": str(positive_v.as_expr()),
    "asymptotic_Gamma_pair_equalities": "both exact",
    "rotated_period_phases": "both exact",
    "four_class_independence": "nonzero cyclotomic Vandermonde determinant",
    "imaginary_Wronskian": str(s.expand(Wim)),
    "status": "all exact controls passed",
    "sympy": s.__version__
}, indent=2))
