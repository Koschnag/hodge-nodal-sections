# G79: retained double pole in the M=3 cube sector

Use U=u-v, S=u-z and the G78 polynomial K. Require q(v-w)(v-z)(w-z)(v+w) H(z) J(v) nonzero, J=(u^3-1)/H. This records nonzero c, distinct poles/branch roots, nonzero normalized center, and the pole multiplicity gates.

## h=3
The monic degree-ten polynomial (u-w)K has a unique possible monic square root determined by the upper five coefficients. Its five residual equations, with one inverse variable for the gates, have unit standard basis over Q. Evidence h3-0.sing and h3-0.out. No geometric solutions on the valid chart.

## h=2
The same recursion gives four residual equations. Exact Singular modStd(I,1), with exactness explicitly 1, gives dimension zero over Q. Computation used one CPU and took 26.76 seconds. Evidence h2-modstd-exact.sing and h2-modstd-exact.out. The library documents exactness=1 as a guaranteed standard basis rather than a probabilistic output.

Small consequences of that basis are
63q+24v-53z+11=0,
371z^2-684v-2560z-3040=0,
7vz+38v-88z-38=0,
14v^2-622v+477z-274=0.
They imply 53z^3-78z^2-3648z-2888=0, hence z,v,q are complex constants. Also w is a root of the fixed nonzero K, hence constant. Then the center mu=(v+w)/2 forces gamma=1/(3mu), ell=gamma^3, k=(v-w)^2/(16mu^2), and d=432mu^5/(v-w)^2 constant. Therefore there are no solutions over a canonical nonconstant d-field. Finite constant-parameter solutions are not being excluded.

## h=1 leading drop q=1
Put a=z-v. K has degree three with leading coefficient -3(a-1)^2. If a=1, K has degree two and leading coefficient 4, so (u-w)K has odd degree. Otherwise the discriminant condition, after removing nonzero gates, is
(9a-9)v^2+(24a^2-18a-9)v+16a^3-24a^2+9a-9=0.
Its discriminant in v is 9(4a-3)^3. Every nonconstant admissible solution has rational parameter r in its own coefficient field, with a=(r^2+3)/4 and
v=-(r^3-3r^2+6r-6)/(3(r-1)),
z=-(r^3-9r^2+15r-15)/(12(r-1)),
w=(5r^3-9r^2+15r-3)/(3(r-1)(r+1)^2).
Indeed r=[18(a-1)v+24a^2-18a-9]/[3(4a-3)]; constant exceptional a gives only constant data or the excluded a=1 chart.
The resulting d-map is
-(r^5-r^4-4r^3+12r^2-21r-3)^5/[2(r-1)^5(r+1)^6(r^2+3)^4].
It has pole order five at r=1 because the numerator base there is -16. This cannot embed in a canonical field even after adjoining gamma^3=ell: canonical pole orders 3 or 6 times a power of three are not divisible by five. Thus no nonconstant canonical-field solution occurs.

## h=1 leading drop q=1/4
Degree parity forces z=v+1. Then K is cubic with leading9v/16 and discriminant 3v^3(9v^2-33v-1)/256. The value v=0 violates H(z) nonzero. Otherwise the square condition forces 9v^2-33v-1=0, so v,z,w and d are constant. All discriminant and rational parametrization identities above are independently checked in verify-retained-drops.py.

The generic h=1 chart q notin {1,1/4} is treated separately in [the follow-up](RETAINED-GENERIC.md). Nothing here proves existence of a target cycle.

## Descent of the cube normalization

The unnormalized double cover is rational over the canonical field,
with coordinate t and sqrt(D)=t-k/t, s=1+t+k/t. In the cube sector,
every exponent of A as a rational function of t is divisible by three.
Factoring over the canonical coefficient field F therefore gives
A=c L0³ with c in F*. The norm identity shows c² is a cube in F(s),
hence in F, since F is relatively algebraically closed in F(s).
If h³=c², then (h²/c)³=c, so A is already a cube in F(t). Multiplying
its root by a constant cube root of unity adjusts LL' to -X and
keeps P=L+L' in F(s). The only scalar extension used by the displayed
polynomial charts is therefore gamma³=ell. At infinity every canonical
root or pair d-pole order is 3 or 6 from the six-cycle inertia, and this
extension can multiply it only by 1 or 3. In particular a pole order of
five in an intermediate d-map is impossible.

verify-retained-high.py generates the square coefficient equations and
gate anew and checks the exact dimensions on replay. The h=2 step uses
the library's guaranteed exact option, not one finite-field result.
