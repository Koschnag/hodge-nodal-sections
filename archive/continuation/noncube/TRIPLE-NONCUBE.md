# G80: no noncube section with one triple finite branch pole over nonconstant d

Scope: fixed-pair-product anti-invariant twist D W²=X³+(sX+4ell)², D=(s−1)²−4k, k ell=1/d. This note handles X with exactly one finite pole, of order three. It excludes that pole pattern over every canonical field carrying nonconstant d. It also identifies actual sections at isolated constant specializations. Mixed simple-plus-double poles remain open here.

## Complete normalization and gates

Choose beta²=k and tau=t/beta in s=1+beta(tau+tau⁻¹). Choose beta's sign so the pole lifts to tau=1. The pole of X has order six on the tau-line. For A=sX+4ell+(t−k/t)W, the pole has order nine; all other finite zeros of A have multiplicity divisible by three, by AA'=-X³ and A+A'=8ell at an X-zero. Thus Q=(tau−1)^3 is its cubic denominator.

The infinity valuation argument leaves only n=-1,0,1 for noncube A. Here n denotes X's growth at infinity. In the first case sX+4ell must tend to zero; otherwise A is cubic. After possibly swapping A and A', put A=j³ tau^e P³/Q³, where P is monic of degree 3+n, P(0) nonzero, and e=1,1,-1 respectively. Q(1/tau)=-tau⁻³ Q, so with P*=tau^(3+n)P(1/tau), the norm reconstructs X=j² tau⁻ⁿ PP*/Q². Choose the cube-root phase of j to match X. Let L=8ell/j² and T=tau+beta(tau²+1).

The complete coefficient equations are:
n=-1: j(tau P³-tau² P*³)-2T PP*Q-LQ³=0;
n=0: j(tau²P³-P*³)-2T PP*Q-L tau Q³=0;
n=1: j(tau P³-P*³)-2T PP*Q-L tau² Q³=0.

These polynomials are anti-palindromic of degrees 9,11,13. Therefore the first 5,6,7 coefficients are all the equations, including leading coefficients. The exact generator checks the anti-palindromicity identically.

Saturate by j beta L P(0)P(1)P(-1). P(1) nonzero keeps the genuine triple pole. P(-1) nonzero is necessary: X=0 at the unused branch root would make D W² have the nonzero value 16ell², incompatible with valuation parity for rational W. All other factors express nonzero parameters or the specified infinity orders.

## Exact results

For n=-1, the saturated ideal over Q has a linear standard basis. Its unique solution is
P=tau²+(5/8)tau+5/8, beta=-1/92, j=-108/23, L=5/368.
Then d=823851904/3645.

For n=0, exact modStd(I,1) over Q also gives a linear standard basis:
P=tau³-41tau²-5tau-27, beta=-1/686, j=27/343, L=16384/343.
Then d=4747561509943/373248.

For n=1, write P=tau⁴+r tau³+c tau²+b tau+a. The constant coefficient gives j=2 beta a. The next gives
beta=-a/E, E=a⁴-2ar-3a+b.
E cannot vanish on a valid solution since a is nonzero. The next coefficient uniquely determines
L=-2(a⁵r-3a⁵-2a⁴b+2a²c+a²r²+6a²r+5a²-2abr-3ab-ac+b²)/E.
Substitution leaves four polynomials of total degree six in a,b,c,r. Saturate by a P(1)P(-1) E times the numerator of L. This is equivalent to the original gates after the forced elimination.

Exact modStd(I,1) gives dimension zero and
a=(37-r)/17, b=(25r-7)/17, c=(151-5r)/17,
r²+198r-892=0.
In this quadratic constant algebra,
beta=(261r+52801)/86377,
j=(1004r+202450)/86377,
L=(6920042-1570252r)/86377,
d=(64184169569-16342457314r)/12393.

Every shape and parameter is constant in all three sectors, contrary to nonconstant d. This proves the claimed obstruction. Together with the previously proved cube-sector exclusion it removes the whole single triple branch-pole pattern, not the mixed-pole pattern.

## Exact and independent checks

generate-triple.py re-derives all equations and regenerates byte-identical copies of the three exact Singular inputs in regenerated/. generator-receipt.json records equality, SHA256, and coefficient counts.

Exact inputs and their saved outputs:
- triple-n-1-0.sing / triple-n-1-0.out: direct Q standard basis, dimension zero;
- triple-n0-exact.sing / triple-n0-exact.out: modStd(I,1), dimension zero;
- triple-n1-reduced-exact.sing / triple-n1-reduced-exact.out: modStd(I,1), dimension zero.

The modular routine uses explicit exactness=1; this invokes its guaranteed verification, not the probabilistic option. Runs used Singular --cpus=1. Successful computation times were approximately 0.06, 2.24, and 11.87 seconds. Earlier timed-out larger formulations are not evidence.

verify-triple-all.py independently substitutes every candidate into the FULL trace polynomial, not just half its coefficients; for n=1 it works in Q[r]/(r²+198r-892). It verifies all pole gates and the eliminated denominator are nonzero, and recomputes d. candidate-receipt.json records PASS results. verify-triple-minus1.py additionally checks the full norm, twist equation and involution descent for the first explicit section.

Replay generation/checks:
python3 generate-triple.py
python3 verify-triple-all.py
python3 verify-triple-minus1.py
For exact ideal recomputation, run each of the three .sing inputs using Singular --cpus=1 -q with a bounded timeout. No external provider is involved.

The mixed pole pattern has Q=(tau−1)(tau²−eta tau+1), eta²!=4, and the same three trace identities. Generated mixed-n*-system.sing inputs retain all coefficients and gates; they were not solved here. mixed-minus1-reduction.txt records an ordinary Cramer chart with two degree-nine equations in b,c,eta and the determinant, without discarding its zero locus.
