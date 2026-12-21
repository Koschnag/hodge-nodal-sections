# Supplement E. Mixed branch poles in an auxiliary trace equation

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** This note continues the [triple-pole calculation](../archive/continuation/noncube/TRIPLE-NONCUBE.md) by treating a different denominator. It concerns a specified polynomial system. It gives no general obstruction to algebraic cycles on a fourfold.

## 1. Statement and scope

Work in a one-variable function field $K$ over $\mathbf C$. Take $j,B,L,\eta\in K$, with $jBL\ne0$ and $\eta^2\ne4$. Put

$$
Q=(t-1)(t^2-\eta t+1),\quad T=t+B(1+t^2),\quad
d=\frac{8}{B^2 L j^2}.
$$

Assume $d$ is nonconstant. For $n=-1,0,1$ let $P$ be monic of degree $3+n$, $P^*=t^{3+n}P(1/t)$, $c=P(0)\ne0$, $\gcd(P,Q)=1$, $P(-1)\ne0$. Study the identity

$$
j(t^m P^3-t^k(P^*)^3)-2T PP^*Q-Lt^{1+n}Q^3=0,
$$

where $(m,k)=(1,2),(2,0),(1,0)$ respectively. These are precisely the mixed trace identities considered here. The coefficient $B$ is the $\beta$ of the earlier notation, with $k_{\rm old}=B^2$ and $\ell_{\rm old}=Lj^2/8$. The letter $t$ here is an auxiliary coordinate.

**Claim.** For $n=-1$ and $0$ every such solution has the parameterization below in terms of a nonconstant $h\in K$. The two rational functions $d(h)$ have degrees 20 and 25, with poles of orders 9 and 11 at infinity. In particular neither case can occur if all poles of $d$ in $K$ have order 3 or 6. For $n=1$ we construct a genus-one family on which $d$ has a pole of order 13. The same obstruction applies to this family. Exhaustiveness in the last case is proved separately in [Supplement F](mixed-completion.md).

The pole test uses multiplicativity of ramification indices. A nonconstant map of smooth projective curves is surjective, so some pole above each specified pole must have order divisible by its order. It is essential to check the pole orders in the **actual** coefficient field, including any base extension. For instance, an extension can change the target pole orders 3 and 6 to 9 and 18. The family pole of order 9 always retains order divisible by 9 under pullback. The note makes no automatic descent assertion from a larger field.

## 2. A coordinate that separates the two reciprocal poles

Take a root $q$ of $t^2-\eta t+1$. The gates give $P(q)P^*(q)\ne0$. Write $R=P(q)/P^*(q)$. The trace identity gives $R^3=q^{k-m}$. Set $z=R,qR,1/R$ respectively. In all three cases $z^3=q$. Replacing $q$ by $q^{-1}$ sends $z$ to $z^{-1}$. Thus $h=z+z^{-1}$ belongs to $K$ even if the two poles are conjugate over $K$. We have $\eta=h^3-3h$ and $h\notin\{-2,-1,1,2\}$.

Let $H_0=1$, $H_1=h+1$, $H_{i+1}=hH_i-H_{i-1}$, so $H_i=\sum_{r=-i}^i z^r$. From $P(z^3)=R P^*(z^3)$, divide by the nonzero factor $z-1$ and a power of $z$. This gives the following forms in row order.

$$
\begin{aligned}
P_{-1}&=t^2+(H_2-cH_3)t+c,\\
P_0&=t^3+a t^2+(H_5-cH_3+aH_2)t+c,\\
P_1&=t^4+g t^3+(-H_6+cH_5-gH_3+bH_2)t^2+bt+c .
\end{aligned}
$$

Now $Q$ divides $t^mP^3-t^k(P^*)^3$ identically. Divide the full trace by $Q$, giving a palindromic polynomial $F$ of formal degree $8+2n$. Only its coefficients of indices $0$ through $4+n$ need be checked. All eliminations below have exact certificates in [mixed.py](../checks/mixed.py).

## 3. Quadratic numerator, $n=-1$

The constant term gives $L=-2Bc$. The three remaining coefficients are a linear system in $j,B$. Its augmented determinant is

$$
4(c-1)^4(h-1)(h+2)^2(ch^2-2c-h)^2(ch^3-h^2-h+1).
$$

The resultant $\operatorname{Res}_t(P,Q)$ is $-(c-1)^2(h-1)^2(h+1)^3(h+2)(ch^2-2c-h)$. Hence $h\ne0$ and $c=H_2/h^3$. Write $D=h^4+7h^3+7h^2-3h-2$. Then

$$
B=-1/D,\qquad j=-2h^3(h+1)^3/D,\qquad
d=\frac{D^5}{h^3(h+1)^6H_2}.
$$

To justify the divisions, let $\Delta_i$ be the three two-row minors of the coefficient matrix and $N_i$ those obtained by replacing the $B$ column by the right side. After substitution, $\Delta_i=-D N_i$. The monic gcd of the reduced numerators of $N_i$ is $(h-1)^3(h+1)$, and denominators are powers of $h$ up to constants. Thus some $N_i$ is nonzero. A solution requires $N_i=B\Delta_i$, so $D\ne0$ and the system has rank two. Direct substitution verifies all coefficients. This also excludes constant $h$ when $d$ varies.

## 4. Cubic numerator, $n=0$

For both remaining cases the constant term gives $j=2Bc$. In $F/2$ solve coefficient $1+n$ for $L$ with pivot $-1/2$. For $n=0$ the three remaining equations $E_0,E_1,E_2$ in increasing coefficient order are linear in $B$. Write $[i,j]$ for the determinant of their rows of linear and constant coefficients. Set

$$
G=a-c+\eta,\quad V=[0,1]/G,\quad W=[0,2]/G,\quad U=[1,2].
$$

The first two divisions are polynomial. The resultant of $P,Q$ is $-(h-1)^2(h+1)^2(h+2)G^2P(1)$, so $G$ is a unit at any solution.

**Constant $h$.** The leading coefficient in $c$ of $\operatorname{Res}_a(V,W)$ is a nonzero constant times $(h-2)^2(h-1)^5(h+2)^6$. Therefore $c$ is constant. The leading coefficient of $V$ in $a$ is $(c-H_2)^2$. If $c=H_2$, the gcd in $h$ of all coefficients of $V,W,U$ in $a$ is, up to scale, $h^2(h-1)(h+2)^2$. The extra possibility $h=0,c=-1$ forces $P(1)=0$. Thus $a$ is also constant. For fixed $P,Q$ at most one $B$ can work. Otherwise linearity would give a solution at $B=0$ with $j=0$ and $2PP^*=-LQ^2$, contradicting coprimality. Consequently $d$ would be constant.

**Nonconstant $h$.** Work over $\mathbf Q(h)$. The monic gcd in $c$ of the two resultants of $V$ with $W$ and $U$ is the product of the following six factors with multiplicities $1,1,1,6,2,2$.

| Factor | Consequence of the coefficient equations |
| --- | --- |
| $c-H_2$ | The unique possible $a$ gives $L=0$. |
| $c+h^2-h-1$ | $G=0$. |
| $c+(h+1)^3$ | Survives. |
| $c+1$ | $G^2=0$. |
| $c^2+c(h^4-2h^2+2)-(h^2-1)^3$ | $P(1)=0$. |
| $c^2+(3h+4)c-(h+1)^3$ | $G=0$. |

The certificate takes the gcd in $a$ after each linear substitution. For the quadratic factors it reduces the stated obstruction modulo a Gröbner basis of the factor and the three minors after division. Only necessary conditions are extracted from resultants. Full substitution checks sufficiency on the remaining branch.

Putting $D=h^5+11h^4+35h^3+41h^2+16h+2$, that branch is

$$
\begin{aligned}
c&=-(h+1)^3,\quad a=-h^4-3h^3+h-3,\\
B&=-1/D,\quad L=2h^2(h+2)^6/D,\\
d&=\frac{D^5}{h^2(h+1)^6(h+2)^6}.
\end{aligned}
$$

This proves the second classification. The fractions for $d$ in both classifications are reduced.

## 5. Quartic numerator, $n=1$

Here is an explicit family, with $h$ transcendental. Work on the normalization of

$$
c^2-(h+2)^2c+(h+1)^3=0.
$$

The discriminant in $c$ is a quartic in $h$ with discriminant 9472, giving a double cover of genus one. Put

$$
\begin{aligned}
b&=(h+1)^3(h^2-2h+2)-(h^4+h^3-h+3)c,\\
g&=h^4+h^3+5h+3-(h^3+h^2+h+3)c .
\end{aligned}
$$

With $j=2Bc$, the coefficient of index 1 in $F/2$ is $Bw-c$. Set $B=c/w$ and solve coefficient 2 for $L$ as above. Write $l=wL$. The certificate reduces all coefficients modulo the curve equation and checks that every required gate is generically nonzero. At the point over infinity with $c\sim h^2$, the reduced polynomials have $w\sim-h^8$ and $l\sim-2h^{15}$. It follows that $d=2w^5/(c^6 l)$ has pole order 13. These exponents use the unramified branch with parameter $1/h$.

The original attempts to compute a full saturated basis exceeded the allotted time. This substitution alone certifies one family. [Supplement F](mixed-completion.md) subsequently excludes other components on the admissible nonconstant chart by linearization at the poles. Finding a cycle with nonzero projected trace remains open.
