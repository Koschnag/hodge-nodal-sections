"""Exact audit of the mirror-sextic Yifan--Yang operator.

No numerical period or rational-point claim is made.  The identity checked is
L5((1-z)^(3/2) * (y*theta(v)-theta(y)*v)) = 0 for any L4-solutions y,v.
Only the logarithmic derivative of the algebraic prefactor is needed.
"""
import json
from itertools import combinations
from pathlib import Path
import sympy as s

z, T = s.symbols("z T")
Q = s.Rational
P1 = 2*T**4 + 4*T**3 + Q(337, 72)*T**2 + Q(193, 72)*T + Q(755,1296)
P2 = (T+Q(3,4))*(T+Q(5,4))*(T+Q(11,12))*(T+Q(13,12))
L4 = s.expand(T**4 - z*P1 + z**2*P2)
L5 = s.expand(T**5 - z*s.prod(T+Q(j,6) for j in range(1,6)))

# Independent specialization of Bogner--Reiter, Theorem 6.2.
a, b = -Q(1,6), -Q(1,12)
BR = (64*T**4 + z*(-128*T**4-256*T**3
      +(128*(a*a+b*b)-304)*T**2 +(128*(a*a+b*b)-176)*T
      +48*(a*a+b*b)+256*a*a*b*b-39)
      +64*z**2*(a+1+T-b)*(a+1+T+b)*(a-1-T-b)*(-1+a-T+b)) / 64
assert s.expand(L4-BR) == 0

def comp_theta(op, order):
    c = [s.expand(op).coeff(T,j) for j in range(order+1)]
    m = s.zeros(order)
    for j in range(order-1):
        m[j,j+1] = 1
    for j in range(order):
        m[order-1,j] = s.cancel(-c[j]/c[order])
    return m

def wedge_square(m):
    pairs = list(combinations(range(m.rows), 2))
    pos = {p:i for i,p in enumerate(pairs)}
    out = s.zeros(len(pairs))
    def add(row, i, j, val):
        if i < j:
            out[row,pos[(i,j)]] += val
        elif i > j:
            out[row,pos[(j,i)]] -= val
    for row,(i,j) in enumerate(pairs):
        for k in range(m.rows):
            add(row,k,j,m[i,k])
            add(row,i,k,m[j,k])
    return out

M2 = wedge_square(comp_theta(L4,4))
rows = [s.Matrix([[1,0,0,0,0,0]])]
log_g = -3*z/(2*(1-z))
for _ in range(5):
    r = z*rows[-1].diff(z) + rows[-1]*M2 + log_g*rows[-1]
    rows.append(r.applyfunc(s.cancel))
residual = s.zeros(1,6)
for j in range(6):
    residual += L5.coeff(T,j)*rows[j]
residual = residual.applyfunc(s.cancel)
assert residual == s.zeros(1,6)

# The image is rank five, not merely a map whose image might be too small.
rank_at_two = s.Matrix.vstack(*rows[:5]).subs(z,2).rank()
assert rank_at_two == 5

# Check the disputed constant against the first normalized Frobenius Wronskian.
hypergeometric_first = s.prod(Q(j,6) for j in range(1,6))
expected_wronskian_first = Q(3,2) + hypergeometric_first
frobenius_c1 = P1.subs(T,0)
frobenius_log_c1 = s.diff(P1,T).subs(T,0)-4*frobenius_c1
actual_wronskian_first = 2*frobenius_c1 + frobenius_log_c1
assert actual_wronskian_first == expected_wronskian_first == Q(491,324)
dm_printed_c1 = Q(757,1296)
dm_printed_wronskian_first = s.diff(P1,T).subs(T,0)-2*dm_printed_c1
assert dm_printed_wronskian_first == Q(490,324)
assert dm_printed_wronskian_first != expected_wronskian_first

out = {
    "all_exact_checks_passed": True,
    "operator_theta4": str(L4),
    "operator_theta5": str(L5),
    "bogner_reiter_specialization_matches": True,
    "exterior_square_identity_residual": [str(x) for x in residual],
    "exterior_square_image_rank_at_z2": rank_at_two,
    "correct_frobenius_y0_z1": str(frobenius_c1),
    "correct_frobenius_log_regular_z1": str(frobenius_log_c1),
    "correct_wronskian_z1": str(actual_wronskian_first),
    "dm_as_printed_frobenius_y0_z1": str(dm_printed_c1),
    "dm_as_printed_wronskian_z1": str(dm_printed_wronskian_first),
    "scope": "Exact rational differential-module identity only; no new Hodge point or algebraic correspondence."
}
Path(__file__).with_name("r18_yy_operator_zertifikat.json").write_text(
    json.dumps(out, indent=2, ensure_ascii=False)+"\n")
print(json.dumps(out, indent=2, ensure_ascii=False))
