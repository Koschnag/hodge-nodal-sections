# The generic retained-double h=1 chart has a forbidden order-seven pole

In the M=3 cube sector, take S=u-z0, U=u-v0, H=u-1 and q outside
{0,1,1/4}. Put c=z0-v0, y=(u-z0)/c, Z=z0/c, B=1/c,
and e=Z-B. For the other branch root let a²=(z0-w0)/c. Distinct
poles and valid gates require a≠0, a²≠1, e≠0, and B≠0.
Put t²=1-4q. In the admitted square condition, the normalized
target is

    (y+a²)(y+1) P² - 4q³ (y+a²) y³ J,
    P=(1-3q)y²+(1+e-3qZ)y+e,
    J=(y+Z)²+B(y+Z)+B².

The normalization divides the original target by c^6. If it is a
square R², its constant and leading coefficients allow sign choices
a=R(0)/e and t=[y³]R/(1-q), so these functions already belong to the
coefficient field. The latter coefficient is nonzero in this chart.

## Exact elimination

At y=0 the difference from (y+a²)(y+1)P² vanishes through order two.
Consequently the cubic R is forced: take the three low coefficients
from P times the local square root of (y+a²)(y+1) with constant a,
and the leading coefficient (1-q)t. The additional condition
R(-a²)=0 solves e linearly with nonzero pivot proportional to
a(a²-1)². The coefficients of degrees five, four and three are the
remaining conditions, since the top and the three low coefficients
are automatic. The symbolic verifier derives them and performs
the subsequent eliminations over Q.

The residuals share the branch factor (at-1)². On at=1 the
reconstruction of e gives e=Z, so B=0 and the chart is invalid.
Otherwise the first residual gives the factor linear in Z. Its Z-coefficient vanishes only at the
excluded gates or at at²-3a+2t=0. The resultant of the two linear
coefficients shows that consistent pivot failure requires
t=0, ±1, or ±3. Values 0, ±1 are excluded by q; at t=±3
the pivot forces a=∓1, another excluded gate. Thus Z is given
by this linear equation throughout the remaining chart.

Eliminating Z from the linear factor and each of the two quadratic
conditions gives a common nonunit factor on the remaining open
chart. Write it C(a,t), where

    C=3a⁴t²+9a⁴-6a³t³-18a³t+4a²t⁴+8a²t²-12a²
      -2at³+26at-11t²-1.

In particular any nonconstant generic solution must factor
through this parameter curve, with B and Z determined rationally.

## Geometric irreducibility and the pole order

Over t=T with T²=-3, the finite equation is 32(aT+1)=0.
The sole finite point is a=T/3 and is simple. At a=infinity
use A=1/a. The quartic reversed in a is smooth there because
its t-derivative is 6T. Its branch has ramification index
three over t=T: the first nonzero coefficient at fixed t=T
is 32T A³. Thus over C(t), any proper factorization of the
quartic would have degrees one and three. The coefficients
have no common factor in C[t], so there are no vertical
components.

A rational section a(t) of degree one over the t-line could
have finite poles only at T²=-3, by the quartic leading
coefficient. The unique pole branch there has ramification
index three, so a rational section cannot have these poles.
It is a polynomial. At t=infinity the polynomial degree
cannot exceed one, since for larger degree 3a⁴t² is the
unique leading term. Both finite values a(T)=T/3 force
a=t/3, which is not a solution (evaluate at t=0). This proves
geometric irreducibility.

At the smooth finite point above t=T, use s=t-T. One has
a=T/3+(T/9)s²+O(s³). After substituting the reconstructed Z,
the numerator and denominator of B have valuations one and
two. Those of M2=2Z-1-a² have valuations zero and two.
The script checks their leading terms algebraically modulo T²+3.
The exact pole expression is

    d=(27/2) M2^5/[B³(a²-1)²],

obtained from the normalized center and discriminant of the
two branch roots. Since a²≠1 at this point, d has pole order
seven. This rules out the irreducible component over the
canonical root or pair fields after the cubic normalization:
their d-pole orders are 3 or 6 times 1 or 3. The ramification
index above the intermediate component would multiply seven.

Combining this with RETAINED-DOUBLE.md and the triple and
canceled-double exclusions proves emptiness of the entire
total-finite-pole-degree three cube sector over the stipulated
canonical fields. It does not cover noncube branches, higher
total pole degree, or other cycle constructions.
