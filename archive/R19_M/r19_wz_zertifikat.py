#!/usr/bin/env python3
"""Exact rational certificate for Guillera 2503.00570, section 4.2.

This verifies the WZ recurrence and the specialization at k=0. It does not
prove convergence, interchange of limits, a shifted AG identity, or a Hodge
class. Those are separate analytic questions.

With z=-3**6/4**6 and the paper's U,

  V(n,k) = U(n,k)*z**n
         = (-1/64)**n * ((1/2)_n/(1)_n)**3
           * Gamma(3*n+k+1)*Gamma(3*n+2*k+1/2)
           / (sqrt(pi)*4**k*Gamma(2*n+k+1)**3).

Set F=V*S and G=V*R. Their WZ orientation is
F(n+1,k)-F(n,k)=G(n,k+1)-G(n,k).
"""

import json
from pathlib import Path

import sympy as sp

n, k = sp.symbols("n k")
S = 768*n**3/(k+3*n)
P = (
    (384*n+64)*k**5
    + (4032*n**2+1920*n+208)*k**4
    + (16928*n**3+13392*n**2+3192*n+236)*k**3
    + (35472*n**4+39472*n**3+14832*n**2+2196*n+107)*k**2
    + (37056*n**5+53472*n**4+27816*n**3+6300*n**2+594*n+15)*k
    + 15440*n**6+27552*n**5+18528*n**4+5764*n**3+819*n**2+45*n
)
R = 3*P/((k+3*n)*(k+2*n+1)**3)

ratio_n = (
    -sp.Rational(1,64)*(n+sp.Rational(1,2))**3/(n+1)**3
    * sp.prod(3*n+k+j for j in (1,2,3))
    * sp.prod(3*n+2*k+sp.Rational(1,2)+j for j in (0,1,2))
    / sp.prod((2*n+k+j)**3 for j in (1,2))
)
ratio_k = (
    sp.Rational(1,4)*(3*n+k+1)
    * (3*n+2*k+sp.Rational(1,2))
    * (3*n+2*k+sp.Rational(3,2))
    / (2*n+k+1)**3
)

residual = sp.factor(
    ratio_n*S.subs(n,n+1)-S-(ratio_k*R.subs(k,k+1)-R)
)
specialization = sp.factor(R.subs(k,0))
leading_k = sp.cancel(R/k).limit(k,sp.oo)
assert residual == 0
assert specialization == 1930*n**2+549*n+45
assert sp.expand(leading_k-192*(6*n+1)) == 0

# The positivity below supplies the geometric majorant used in the audit.
j = sp.symbols("j", nonnegative=True)
delta = sp.Rational(1,16)
majorant_difference = sp.expand(
    sp.Rational(15,4)*(2*n+j+2-2*delta)*(2*n+j+3-2*delta)
    -(3*n+j+4+3*delta)*(3*n+2*j+sp.Rational(9,2)+3*delta)
)
expected_majorant = (
    7*j**2/sp.Integer(4)+6*j*n+19*j/sp.Integer(4)
    +6*n**2+9*n+sp.Rational(75,128)
)
assert sp.expand(majorant_difference-expected_majorant) == 0
q = sp.Rational(3375,4096)
assert 0 < q < 1

# Exact coefficient bookkeeping after the analytic integral identities.
AA, CC, DD, L, pi = sp.symbols("A C D L pi", real=True)
AA_expression = -8*CC/pi-32*DD/pi
Sprime = -sp.sqrt(2)*(2*CC+8*DD-3*pi*L/4+pi/2)
u2 = sp.Rational(1,2)-2+sp.Rational(2,3)
u3 = sp.simplify(6*L-4+2*AA_expression-4*sp.sqrt(2)*Sprime/pi)
assert u2 == -sp.Rational(5,6)
assert u3 == 0

# Independent contiguity certificate for the classical shifted 1/pi identity.
x = sp.symbols("x")
phi_ratio_n = (n+x+sp.Rational(1,2))**2 / (
    2*(n+x+1)*(n+sp.Rational(3,2)-x)
)
phi_shift_x = (
    (n+x+sp.Rational(1,2))**2/(x+sp.Rational(1,2))**2
    * (x+1)/(n+x+1)
    * (n+sp.Rational(1,2)-x)/(sp.Rational(1,2)-x)
)
classical_Q = (2*n-2*x+1)*(2*n+6*x+1)/(2*x-1)
classical_A = 16*x**2/(2*x-1)
classical_B = (2*x+1)**2/(4*(x+1))
classical_residual = sp.factor(
    phi_ratio_n*classical_Q.subs(n,n+1)-classical_Q
    -classical_A-classical_B*phi_shift_x
)
assert classical_residual == 0
assert sp.simplify(-classical_Q.subs(n,0)-(6*x+1)) == 0

report = {
    "source": "https://arxiv.org/pdf/2503.00570, section 4.2",
    "original_scalar_proof": "https://arxiv.org/pdf/2312.14051v4, Example VII",
    "arithmetic": "exact rational functions over Q(n,k)",
    "wz_residual": str(residual),
    "R_at_k_0": str(specialization),
    "R_over_k_limit": str(leading_k),
    "majorant_polynomial": str(majorant_difference),
    "majorant_ratio": str(q),
    "normalized_u2": str(u2),
    "normalized_u3_after_integral_identities": str(u3),
    "classical_shift_contiguity_residual": str(classical_residual),
    "scope": "Exact algebra supporting the written WZ and analytic audit; code alone does not prove analytic limits or a Hodge claim.",
    "status": "PASS",
}
if __name__ == "__main__":
    target = Path(__file__).with_name("r19_wz_zertifikat.json")
    target.write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps(report,indent=2,ensure_ascii=False))
