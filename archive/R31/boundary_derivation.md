# R31: Independent boundary classification by scaled coordinates

This note treats exactly the original Walcher chart with `a1=0`, `a2*a3!=0`, and smooth conics. It is an exact internal derivation, not a novelty or external-verification claim. By exchanging the two coordinate pairs it also treats `a2=0`, `a1*a3!=0`.

## Result

The chart has a smooth conic exactly when `z=eta^5` is a root of

\[
P(z)=180249344z^4-88422411088z^3+3246872530979z^2-11502201690z+360855.
\]

The polynomial has four distinct nonzero roots, none equal to 1. Thus there are exactly twenty complex values of `eta` admitting these boundary conics. In particular there is no such conic over a nonconstant parameter `eta(s)`, including the project's actual base change. This is a finite-parameter exclusion, not a nonexistence claim at every fixed quintic.

## Original-coordinate normalization

Write `c=a3`, `S=cX`, `lambda=c^5`, `beta=eta*a2*c^2`, `alpha=a2^5`. The original coordinates are

\[
(z_1,z_2,z_3,z_4,z_5)=\left(\frac{c(X-Z)}2,\frac{c(X+Z)}2,\frac{T+Z}2,\frac{T-Z}2,-a_2T\right).
\]

Sixteen times the quintic is

\[
F=\lambda(X^5+10X^3Z^2+5XZ^4)+(1-16\alpha)T^5+10T^3Z^2+5TZ^4
+5\beta T(X^2-Z^2)(T^2-Z^2).
\]

Normalize the conic as `Q=Z^2+qX^2+hXT+wT^2`, with `q=c^2u`, `h=cv`. Smoothness is `4qw-h^2!=0`. Here `lambda!=0`, `alpha!=0` and

\[
\eta^5=\frac{\beta^5}{\lambda^2\alpha}.
\]

The `X^5` coefficient of the remainder of `F` modulo `Q` is `lambda*(5q^2-10q+1)`, so

\[
q^2-2q+1/5=0.
\]

Hence `q`, `q-1` and `15q-1` are units. Put `k=lambda*h` and `D=lambda^2!=0`. If `k=0`, then `h=0` and the `X^3T^2` equation forces `w=0`; this is singular. Therefore every smooth solution has `k!=0`.

## Two linear equations in D, with all exceptions retained

Set

\[
\begin{aligned}
b&=-\frac{10(q-1)k+10q-1}{15q-1},\\
B&=(2q+1)b+2q,\\
d&=-\frac{k(k+B)}{2(q-1)},\\
H&=(q+1)b-2q,\\
A&=(b+1)k^2+(2k+B)d,\\
e&=k(b-2),\\
C&=2k(b+1)d+d^2.
\end{aligned}
\]

The first two middle coefficients give `beta=b` and `Dw=d`. Since `D!=0`, substitution is valid everywhere in the permitted chart. The other two middle coefficients become

\[
HD+A=0,\qquad eD+C=0.
\]

There is no exceptional family with undetermined `D`: since `k!=0`, the equation `e=0` forces `b=2`, and then `H=2`. Thus the two coefficients of `D` never vanish simultaneously.

Modulo `q^2-2q+1/5` their exact determinant is

\[
HC-eA=-\frac{5k^2}{1024}C_3(q,k),
\]

where

\[
\begin{aligned}
C_3={}&460800k^3q-872960k^3+79600k^2q-150800k^2\\
&+120kq-184k-7q+5\\
={}&\frac{180q-341}{2}(8k-9q+1)
\left[640k^2+20(41q+1)k+19-185q\right].
\end{aligned}
\]

The prefactor `180q-341` is a unit. The linear branch `k=(9q-1)/8` has unique reconstruction

\[
D=-\frac{65q-7}{2048},\qquad w=-2(3q-1),
\]

and satisfies `4qDw-k^2=0`, so it is singular and excluded.

## Smooth quadratic component and exact eta values

It remains to consider

\[
Q_2=640k^2+20(41q+1)k+19-185q=0.
\]

For both roots `q=1±2sqrt(5)/5`, the quadratic is separable. Its quotient algebra has units `k,H,D,alpha,beta` and `4qDw-k^2`, where

\[
D=-A/H,\quad w=d/D,\quad
\alpha=\frac{5(b+1)w^2+(5b-10)w+1}{16}.
\]

The verifier proves each unit statement by exact polynomial gcd and records corresponding nonzero resultants. It substitutes these expressions into all six original remainder coefficients, with no numerical approximation.

For `q=1±2sqrt(5)/5`, the two `z=eta^5` values satisfy respectively

\[
z^2+\frac{-1985771\pm743319\sqrt5}{8096}z
+\frac{6885\pm2511\sqrt5}{89056}=0.
\]

These are the exact monic elimination resultants for `z=b^5/(D*alpha)`. Their product is `P(z)/180249344`. The verifier checks `gcd(P,P')=gcd(P,z(z-1))=1`, proving that all four `z` values are distinct, nonzero and different from 1.

Sufficiency is explicit: for any quadratic solution choose `a3` with `a3^10=D`, set `lambda=a3^5`, `h=k/lambda`; for each fifth root `eta` of `b^5/(D*alpha)` set `a2=b/(eta*a3^2)`. Then `a2^5=alpha`. Finally set `u=q/a3^2`, `v=h/a3`. The checked coefficient identities imply divisibility `F=Q*C`, and the unit determinant proves smoothness. Thus the finite list is exact, not merely a necessary candidate list.

## Verification

Run `python boundary_elimination_verify.py`. It reconstructs the original coordinates and all coefficients, checks the two linear equations and their determinant/factorization, handles the singular component, verifies both quadratic branches and their unit conditions, checks all reconstructed coefficients, and obtains the squarefree quartic. It writes `boundary_elimination_certificate.json`.

All arithmetic is exact in rational polynomial rings or `QQ(sqrt(5))`. No floating-point sample or Groebner computation is needed. A first draft's assertion applied quadratic reduction before a later substitution; it was corrected to reduce after substitution, and the complete final verifier passed. This was an assertion-normalization error, not a change to the resulting equations.
