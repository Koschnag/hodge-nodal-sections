# Supplement AE. Multiplication of three coordinates by a cube root

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** This argument concerns the target itself. It is independent of the plane enumeration.

**Proposition.** Let $f(x)=x_0^6+x_1^6+x_2^6$, $p(x)=x_0x_1x_2$ and let $k\ne0$ give a smooth fourfold
$$
F=f(x)+f(y)-k p(x)p(y)=0
$$
over $\mathbf C$. No expression of $F$ as a quadratic form in six cubics has its cubic span stable under $(x,y)\mapsto(\omega x,y)$ for a primitive cube root $\omega$. This applies to every choice of three coordinates at $k=10$. The other block need not have any permutation symmetry.

## 1. A ternary observation

If $f$ is a quadratic form in three cubics, their span cannot contain $p$. Indeed choose $p$ as one coordinate of the span, padding by another cubic if necessary. Modulo $p$ the quadratic form then factors into a product of two cubics $L N$ over $\mathbf C$. Consequently on each coordinate line $L$ divides the binary Fermat sextic. Its pure-cube coefficients $c_j$ are all nonzero since the product takes value one at each coordinate point.

On the line with coordinates $x_j,x_{j+1}$, the ratio $c_{j+1}/c_j$ is minus the product of three roots of $z^6+1$. Thus
$$
(c_{j+1}/c_j)^6=-1 .
$$
Multiplying for the three cyclic indices gives $1=-1$. We will also use that fewer than three cubics cannot suffice. Two ternary cubics have a common projective zero, which would be singular for the smooth curve $f=0$.

## 2. The two possible representations of the group

By [M, §1](four-symmetry.md) the six cubics are independent, the output form is nondegenerate, and the cubic map is finite and onto in projective space. Stability therefore makes the output quadratic form invariant. The weight-zero cubics are sums of an $x$-cubic and a $y$-cubic. The other weights have bidegrees $(1,2)$ and $(2,1)$. Their multiplicities agree by nondegeneracy. The fixed space has dimension at least three by restriction to $y=0$. Hence its dimension $r$ is six or four.

On that space write the form as a nondegenerate pairing $\langle\, ,\,\rangle$. Let $A(x)+B(y)$ be the fixed output vector and put
$$
U=\operatorname{span}\{A(x)\},\qquad V=\operatorname{span}\{B(y)\},\qquad u=\dim U,\quad v=\dim V.
$$
Since $f(x)=\langle A(x),A(x)\rangle$ and similarly for $B$, we have $u,v\ge3$. Both maps from the respective projective planes are finite by the ample pullback argument in M. The bidegree $(3,3)$ coefficient matrix of $2\langle A,B\rangle$ has rank that of the pairing $U\times V$, at least $u+v-r$.

If $r=6$, the mixed coefficient matrix is $-k p(x)p(y)$ of rank one. Thus $u+v\le7$, so at least one of $u,v$ is three. The corresponding span of coordinate cubics contains $p$, contradicting §1.

Suppose $r=4$. Rescale the two remaining outputs to put the mixed equation in the form
$$
2\langle A(x),B(y)\rangle+C(x,y)D(x,y)=-k p(x)p(y). \tag{1}
$$
Neither $C$ nor $D$ vanishes identically in $y$ for every $x$ on a line. Otherwise the map from the fixed output space to the cubics in $y$ given by $z\mapsto\langle z,B(y)\rangle$ sends all $A(x)$ on that line into $\mathbf C p(y)$. If $v=4$ the map is injective. If $v=3$ its image omits $p(y)$ by §1 and its kernel has dimension one. In either case all those $A(x)$ lie in a space of dimension at most one, impossible by finiteness. The same holds with the blocks reversed.

## 3. Ranks of the product of the two mixed cubics

Use minimal tensor decompositions
$$
C=\sum_{i=1}^{c}\ell_i(x)q_i(y),\qquad D=\sum_{j=1}^{d}r_j(x)m_j(y),
$$
with independent linear forms and independent quadrics on each side. The line observation shows $c,d\in\{2,3\}$. Each system of quadrics has no common factor. A common linear factor would give the forbidden line and a common quadratic would contradict independence.

Let $X$ and $Y$ have columns the coefficients of $\ell_i r_j$ and $q_i m_j$ respectively in the ternary cubic bases, ordered by the same pairs. The matrix of $CD$ is $T=XY^t$. We use three bounds.

1. For a pair of coprime quadrics there is no nonzero linear syzygy, by unique factorization. Their products with $l$ independent linear forms have rank $2l$.
2. For three independent quadrics the products with two independent linear forms have rank at least four. Otherwise the two multiples of the three-space would coincide. Coprimality of the two linear forms would force every quadric in the space to be divisible by the other linear form, contrary to the common-factor condition.
3. For three independent quadrics with no common factor their products with all three variables have rank at least seven. Pick two coprime combinations by choosing the second to avoid all factors of the first. They contribute six by part 1. If all multiples of the third were in their ideal, the third would belong to its saturation. The ideal is saturated since it is a homogeneous complete intersection of two forms in three variables, so its quotient has depth one at the irrelevant ideal. In degree two this contradicts independence. If the three quadrics have no common projective point the rank is nine, since they form a regular sequence and the first Koszul syzygies have quadratic coefficients.

For $c=d=2$ both matrices have rank four. For $\{c,d\}=\{2,3\}$ one has rank six and the other at least four. For $c=d=3$ both have rank at least seven, giving $\operatorname{rank}T\ge7+7-9=5$. In all cases $\operatorname{rank}T\ge4$, while (1) gives at most five.

## 4. Both remaining ranks are impossible

The column space of $T$ consists of $x$-cubics inside $\operatorname{span}\{\ell_i r_j\}$, and its row space lies in $\operatorname{span}\{q_i m_j\}$. Vanishing at a point of either larger system forces vanishing of the corresponding smaller one.

* **Rank five.** By (1) adjoining the line of $p(x)$ to the span of the coordinate cubics of $A$ gives the entire column space of $T$. Likewise for $B$ and the rows. Both systems are therefore base-point-free. This forces $c=d=3$ since two linear forms always have a common point, and both triples of quadrics must be base-point-free. Part 3 then gives rank nine on both sides, a contradiction.
* **Rank four.** Now $c=d=3$ is excluded. Both the column and the row systems of $T$ have a base point. Indeed on each side either there are just two linear forms or there are just two quadrics. Put $J=T+k p(x)p(y)$ in coefficient notation. It has rank three or four. If its rank is three, a rank-one update has lowered rank, so its column and row spaces lie in the respective spaces of $T$. If its rank is four, at least one of the updating vectors belongs to the corresponding space of $T$, since otherwise the rank would increase. In that case the corresponding space of $J$ is contained in the one for $T$. These rank facts follow by taking bases in which $T$ is an identity block with zeros elsewhere.

For the rank-three alternative at least one of $u,v$ is three, since two full four-spaces pair in rank four. If $u=3$ then the column space of $J=-2\langle A,B\rangle$ equals the three-dimensional span of the coordinates of $A$ and is base-point-free. The case $v=3$ uses the rows. For the rank-four alternative both $u,v$ are four and both spaces of $J$ are base-point-free. Each alternative contradicts the containment just proved.

This proves the proposition. In particular a search with only pure block cubics fails, and allowing one mixed pair of opposite weights cannot repair it. The argument requires stability of the span. It imposes no general prohibition on degree-27 cycles.
