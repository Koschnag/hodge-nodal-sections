# Supplement F. Completing the mixed trace calculation by two linear equations

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** This completes the quartic case left open in [Supplement E](mixed.md) and supplies a second calculation for the cubic case. The result is a restriction on a rational-section construction. It does not exclude arbitrary surfaces on the Dwork fourfold.

## 1. Result

Use the hypotheses and notation of [Supplement E, §§1–2](mixed.md). In particular $K$ is a one-variable function field over $\mathbf C$, $d=8/(B^2Lj^2)$ is nonconstant, $jBLc\ne0$, $\gcd(P,Q)=1$ and $P(-1)\ne0$. Let $h\in K$ be the coordinate constructed there, with $\eta=h^3-3h$.

**Theorem.** In the mixed case all three rows of Supplement E are exhaustive. In particular every quartic solution lies on the displayed genus-one family

$$
c^2-(h+2)^2c+(h+1)^3=0.
$$

There are no extra solutions on the locus of singular linear systems or with constant $h$. In the triple-pole variant $Q=(t-1)^3$ all solutions of the coefficient equations have constant $d$.

| Degree of $P$ | Forced parameter curve in the mixed case | A pole order of $d$ on that curve |
| ---: | --- | ---: |
| 2 | Rational, $c=(h^2+h-1)/h^3$ | 9 |
| 3 | Rational, $c=-(h+1)^3$ | 11 |
| 4 | Double cover above | 13 |

In particular the mixed cases cannot occur when each pole of $d$ in $K$ has order 3 or 6. Section 5 below explains why the noncube case of total finite pole degree three leads to exactly this calculation, including the triple-pole variant.

## 2. A divided difference that also works for a triple root

Write $P^*=t^{3+n}P(1/t)$ and $T=t+B(1+t^2)$. In the cubic and quartic rows, $n=0,1$ respectively. Substitute the corresponding polynomial $P$ of Supplement E, §2, solve $j=2Bc$ from the constant coefficient and form

$$
Y(t)=Bc\,\frac{t^{2-n}P^3-(P^*)^3}{Q}
      -T PP^*-\frac L2t^{1+n}Q^2.
$$

This is half the trace equation after dividing by $Q$. Its coefficient of index $1+n$ solves for $L$ with pivot $-1/2$. In the quartic case the coefficient of index 1 gives $Bw=c$ with

$$
w=-b-c^4+2cg+c\eta+c.
$$

Thus $w\ne0$. In the cubic case use $Y/t^2$ after eliminating $L$. In the quartic case use $wY/t^3$ after substituting $B=c/w$ and the solved $L$. Palindromicity leaves in either case

$$
R(t)=r_0(1+t^4)+r_1(t+t^3)+r_2t^2.
$$

Every $r_i$ must vanish. Put $K_1=P(1)/(h+1)$ and set $G=a-c+\eta$ in the cubic row or $G=b+c\eta-g-\eta$ in the quartic row. The resultant of $P,Q$ is

$$
\pm(h-1)^2(h+1)^3(h+2)G^2 K_1.
$$

In particular both $G$ and $K_1$ are nonzero. Put $Z=(h-1)(h+2)G^2$. The following three expressions are polynomials, as can be checked by the exact divisions in [quartic.py](../checks/quartic.py).

$$
U=\frac{2r_0+2r_1+r_2}{K_1^2},\qquad
V=\frac{(\eta^2-2)r_0+\eta r_1+r_2}{Z},\qquad
W=\frac{V-U}{h-2}.
$$

The first two numerators are $R(1)$ and $R(q)/q^2$ at a root $q$ of $t^2-\eta t+1$. The squares cancel because at the roots of $Q$ the original cubic numerator has already vanished. Evaluation after division differentiates that cubic expression.

For $Q=(t-1)^3$ use $h=2$. Indeed divisibility of $t^mP^3-t^k(P^*)^3$ by $(t-1)^3$ forces

$$
6P'(1)+(m-k-3\deg P)P(1)=0.
$$

This follows by differentiation and $P(1)\ne0$. In degrees 2, 3, 4 it solves respectively for the linear, linear, and quadratic coefficient with values exactly those of Supplement E at $h=2$. The three coefficients are $5-7c$, $11+5a-7c$, $-13+11c-7g+5b$. We use the polynomial $W$ even at $h=2$. In fact $K_1^2-Z$ is divisible by $h-2$ and

$$
ZW=\frac{K_1^2-Z}{h-2}\,U+(h+1)^2((\eta+2)r_0+r_1).
$$

Thus the necessary equations $U=W=0$ remain valid there. No division at a zero of a specialized denominator is used.

## 3. Quartic row

Both $U$ and $W$ are affine linear in $(b,g)$. Write them as $M(b,g)^{\mathsf T}=y$, moving their constants to the right. Put

$$
D=(h+5)c^2-2(h+1)(h+2)c+(h+1)(h^2+h+1).
$$

Then $\det M=-c^2(h+1)D$. Write $N_b,N_g$ for the determinants replacing the respective columns by $y$, divided by $-c(h+1)$. Direct elimination gives

$$
\operatorname{Res}_c(D,N_g)=(h-1)^8(h+1)^3(h+2)^6 .
$$

This is nonzero at every allowed $h$, including 2. A consistent singular system would force both $D$ and $N_g$ to vanish. Consequently $b=N_b/(cD)$ and $g=N_g/(cD)$ on the entire admissible chart.

After this substitution the following factorization is the decisive step.

$$
D(h+1)^2r_0=c(c-h)^3(h+2)G^2
       \big(c^2-(h+2)^2c+(h+1)^3\big).
$$

Also $c-h$ divides the numerator of $P(-1)$ after multiplying by $cD$. Hence $c=h$ is excluded. The quadratic factor is forced. Reducing the two Cramer numerators modulo it gives

$$
\begin{aligned}
b&=(h+1)^3(h^2-2h+2)-(h^4+h^3-h+3)c,\\
g&=h^4+h^3+5h+3-(h^3+h^2+h+3)c .
\end{aligned}
$$

The other parameters are determined by the nonzero pivots above. If $h$ were constant, so would be $c,b,g,B,j,L$ and $d$. For nonconstant $h$, [Supplement E, §5](mixed.md) checks all equations and gates in the quadratic function field. The discriminant quartic is square-free, so the cover is irreducible. At the point over infinity with $c\sim h^2$ the pole order of $d$ is 13. Any inclusion of this function field in $K$ multiplies that order by a positive ramification index at each point above it.

## 4. Cubic and quadratic rows

In the cubic row $U=Bu-(h+1)^2$ and $W$ is also linear in $B$. Here $u\ne0$ on solutions. Eliminate $B$ using $uW|_{B=0}-[B]W\cdot U|_{B=0}$. This expression is linear in $a$ with coefficient $-c(h+1)^2(h+2)\ne0$. Substitute the resulting $a$ and $B=(h+1)^2/u$. The remaining identity is

$$
(h+1)^3r_0=B(c-H_2)(c+(h+1)^3)G^2,
\qquad H_2=h^2+h-1.
$$

At $c=H_2$ the numerator $uL$ vanishes by substitution, which is forbidden. Thus $c=-(h+1)^3$, giving exactly the branch in Supplement E, §4. Again constant $h$ forces constant $d$. In the quadratic row the determinant and minor argument of Supplement E, §3 applies verbatim at $h=2$ because $h-2$ was never inverted. This proves the theorem, including the triple-pole variant.

## 5. Scope on the auxiliary twist

Let $k_0,\ell\in K^\times$ with $k_0\ell=1/d$. Consider rational functions $X,W_0\in K(s)$ satisfying

$$
((s-1)^2-4k_0)W_0^2=X^3+(sX+4\ell)^2.
$$

Suppose the total finite pole degree of $X$ on the geometric $s$-line is three. At a pole of order $r$ the right side has order $-3r$. Hence poles at the two branch points have odd order and all others have even order. The only possible patterns are one triple branch pole or one simple branch pole and one ordinary double pole. The unique odd pole is rational over $K$. Write it as $1+2B$, so $B^2=k_0$ with $B\in K$. The double pole, if present, is also rational over $K$.

Make the substitution $s=1+B(t+t^{-1})$. Put

$$
A=sX+4\ell+B(t-t^{-1})W_0 .
$$

A prime denotes the involution $t\mapsto1/t$. Thus $AA'=-X^3$ and $A+A'=2sX+8\ell$. Call this the noncube case when $A$ is not a cube in $\overline K(t)$. The following reasoning does not adjoin a cube root to $K$.

Away from zero and infinity, a finite pole of $X$ on the cover has even order $2r$. The sum $A+A'$ has pole order at most $2r$ and the product has pole order $6r$, so both factors have pole order $3r$. Other finite nonzero zeros of $A$ have order divisible by three, since at a zero of $X$ the sum is $8\ell\ne0$. This gives denominator $Q^3$, with $Q=(t-1)^3$ or $Q=(t-1)(t^2-\eta t+1)$ respectively. In the mixed case the ordinary pole is $1+B\eta$ and $\eta^2\ne4$. At the unused branch point $X$ cannot be zero by the parity of the valuation of the twist equation.

Let $n$ denote the growth exponent of $X$ at infinity, so its order at both ends of the cover is $-n$. The two orders of $A$ at the ends sum to $-3n$. If $n\ge2$ they must be equal, since unequal orders would give the sum a pole of order greater than $n+1$. Both orders are then multiples of three. If $n<-1$ the sum tends to $8\ell$, giving orders $0,-3n$. This would again make $A$ a geometric cube. For $n=-1$ only cancellation in $2sX+8\ell$ can avoid that conclusion. In the three remaining cases $n=-1,0,1$ the pairs of orders are respectively $(1,2),(1,-1),(-1,-2)$ up to interchange. Exchange $A$ and $A'$ if necessary.

It follows by unique factorization over $K$ that $A=Ct^eP^3/Q^3$ with $P$ monic, $P(0)\ne0$, $\deg P=3+n$ and $e=1,1,-1$ respectively. Here $C\in K^\times$. As $t^3Q(1/t)=-Q(t)$, the norm identity gives $X=Jt^{-n}PP^*/Q^2$ for a constant in the variable $t$, with $J\in K^\times$ and $J^3=C^2$. Taking $j=C/J$ gives $j^2=J$ and $j^3=C$. The sum identity with $L=8\ell/j^2$ is now exactly the trace equation of Supplement E. Every step has taken place over the given coefficient field.

**Consequence.** If the poles of $d$ in $K$ all have order 3 or 6, no such noncube solution of total finite pole degree three exists. This conclusion does not concern higher pole degrees, geometric cubes, or other cycle constructions.

## Verification

Run the following from the repository root.

```sh
python3 -B checks/quartic.py
python3 -B checks/mixed.py
```

The first checker builds the coefficients from the original polynomial and verifies the linearization, exceptional resultant, cleared identities and reductions. The second verifies membership, gate conditions and valuations independently of the linear elimination. The two checkers share the definitions of the original equations. The valuation argument and descent in §5 are proofs in prose.
