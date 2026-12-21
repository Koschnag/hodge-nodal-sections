# Supplement R. A rational Hodge line at coefficient ten

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** The proof uses a second family, the fixed part theorem and a reproducible polynomial certificate. Its conclusion concerns rational Hodge classes. Producing a surface cycle on the target is open.

## 1. Statement

Write $X=(x_0,x_1,x_2,y_0,y_1,y_2)$ for the six coordinates in two blocks. Let $M=\prod X_i$. Let $U$ be the sum of $X_i^3X_j^3$ over unordered pairs within blocks and $W$ the corresponding sum across blocks. Consider the family $\mathcal X_u$ with equation

$$
F_u=\sum_i X_i^6-aU-kM,\qquad a=1-u^2,\quad k=u^3+9u.
$$

At $u=1$ it gives the Dwork fourfold with coefficient 10, denoted here by $X_{10}$. At $u=3i$, $i^2=-1$, it splits into a sum of two ternary sextics. Both fibers are smooth. At a prime above 5 with $i\equiv2$ they reduce to the smooth Fermat hypersurface. Work over the connected open curve $B$ of smooth fibers in the affine line, shrinking it as specified below while retaining these two points.

Let $H_3$ be the product-one diagonal cube roots modulo scalars. Let $D=(S_3\times S_3)\rtimes S_2$ act by permutations within and between blocks. Use the actual sign of each permutation of the six coordinates. Write $E$ for the $H_3$-fixed, $D$-sign part of the degree-four primitive rational local system. Both projectors are rational averages of geometric automorphisms, and commute since $D$ normalizes $H_3$. The cup product $q$ is nondegenerate here by self-adjointness.

**Proposition.** The global flat sections of $E$ form a one-dimensional rational space of type $(2,2)$. At $u=1$ its projection by the product-one **sixth** root average onto the invariant primitive space $V$ of [G](frobenius-obstruction.md) is nonzero. Thus the unique complex $(2,2)$ line in $V$ before twisting is defined over $\mathbf Q$ in Betti cohomology.

There are two distinct rationality issues. A formula over $\mathbf Q(u)$ in de Rham coordinates supplies a complex flat section. The argument in §4 is needed to deduce the assertion about the rational Betti structure. [S](split-transport.md) supplies a geometric normalization and an absolute Hodge statement.

## 2. A filtered basis and its equations

Use the projective volume form $\Omega$ in the given order and set

$$
w_e=r!\operatorname{Res}\frac{X^e\Omega}{F_u^{r+1}},\qquad e\ge0,\quad |e|=6r.
$$

For $0\le r\le4$ the terms with $e_j\le4$ form a filtered basis of primitive cohomology on the open set used here. We use the [Griffiths description and pole reduction](https://arxiv.org/pdf/1307.1250#page=8) and the [infinitesimal variation on hypersurfaces](https://publications.ias.edu/sites/default/files/infinitesimalvariations.pdf). In detail the graded pieces $\operatorname{gr}_F^{4-r}$ are the degree $6r$ pieces of the Jacobian ring. Its Hilbert series is $(1+t+\cdots+t^4)^6$ since the partials are a regular sequence. For each monomial with $e_j\ge5$ choose one such $j$ and use $X^{e-5\epsilon_j}\partial_j F_u$, where $\epsilon_j$ is a unit vector. On columns indexed by these nonbasis monomials the coefficient matrix is diagonal with entries 6 after the above reduction at 5. Invert these finitely many minors for $0\le r\le5$. This proves the claimed basis and allows a further reduction at $r=5$ where the graded piece is zero. All these minors are units throughout the residue disk $u\equiv1\bmod5$.

The $H_3$ condition is that the six entries of $e$ agree modulo three. The volume transforms by the permutation sign. Thus a functional in the dual of $E$, extended by zero on the complementary summands, takes equal values on permuted exponent vectors and vanishes on the other characters. Sorting within triples and then ordering the triples gives representatives. The numbers of basis orbits are $1,3,5,3,1$ in increasing $r$. In particular the first four orbits span the projected $F^3$ after averaging with signs.

Write $L_e$ for the value on $w_e$, and $\mathbf1=(1,\ldots,1)$. For every $e_j\ge5$ put $b=e-6\epsilon_j$. The reduction equations are

$$
6L_e-3a\sum_{\ell\sim j}L_{b+3\epsilon_j+3\epsilon_\ell}
-kL_{b+\mathbf1}=(e_j-5)L_b. \tag{1}
$$

The sum uses the two other indices of the block. When $e_j=5$ omit the right hand term entirely. Indeed reducing the numerator $X^{e-5\epsilon_j}\partial_j F_u$ differentiates its monomial multiplier. The pole denominator $r$ cancels against the normalization. For a horizontal functional the derivative on each basis vector must satisfy

$$
\frac{dL_e}{du}=-2u\sum_{\{j,\ell\}\ {\rm within}}L_{e+3\epsilon_j+3\epsilon_\ell}
+(3u^2+9)L_{e+\mathbf1}. \tag{2}
$$

This follows by differentiating the residue with the numerator fixed. Conversely (1) determines all required nonbasis evaluations by the invertible minors and induction on $r$. Consequently (2) on the basis proves horizontality. All equations on the discarded characters have zero on both sides.

## 3. Exact certificate and uniqueness

Run `python3 -B checks/horizontal.py`. [The source](../checks/horizontal.py) specifies all coefficients using rational arithmetic. In order of increasing $r$, then common residue modulo three, then lexicographic order, the initial values at $u=1$ are

$$
\left(0,0,0,0,\ \tfrac19,-\tfrac1{27},1,-\tfrac13,1,\
-\tfrac{741}{1568},-\tfrac{1469}{14112},\tfrac{1469}{42336},
\tfrac{585707}{2458624}\right).
$$

Set $s=u-1$. The common denominator used for the table is

$$
D_0=27u^9((u^2-3)(u^2+1))^4
\left((u^2-9)((u^3+9u)^2-(9u^2+9)^2)\right)^7.
$$

Remove its zeros from $B$. Its value at $1$ is a 5-adic unit, so $3i$ also remains. The construction of the numerators can be reproduced as follows.

1. For orders $n=0,\ldots,81$ fill the nonbasis values in increasing $r$ with (1), using one equation per unknown. At fixed order and degree this has the form $z_e=(5/3)z_v+c_e$ with the other inputs already known. On a loop of length $m$ divide by $1-(5/3)^m$. Then (2) gives the next basis coefficients by division by $n+1$.
2. Multiply by $D_0$ and retain coefficients through $s^{81}$. These integer polynomials $N_e$ specify the candidate $N_e/D_0$.
3. Verify the table directly. The six orbit counts including nonbasis terms are $1,4,14,39,93,196$. There are 347 polynomials and 589 distinct equations (1) after identifying repeated equations. All four initial $F^3$ numerators vanish identically, and $L_{(2,2,2,2,2,2)}(1)=1$.
4. After clearing $D_0$ in (1) the degree is at most 84. In (2) the left numerator is $N'_eD_0-N_eD'_0$ and the right numerator has degree at most $81+81+2=164$. All these identities are checked at the 165 integers $s=0,\ldots,164$, including any zeros of the denominator, by **polynomial** evaluation. This proves them identically over characteristic zero.

Only the generation step uses a truncated expansion. The degree bound in the verification applies to the submitted polynomials themselves. It requires no prediction about degrees of general solutions.

For uniqueness start with each of the 13 coordinate vectors separately and compute the Taylor coefficients of the four $F^3$ values through order three. The same recursion is necessary for every local horizontal section by (1) and (2). The stacked rational matrices at orders zero through three have ranks $4,7,10,12$. The checker also multiplies the last matrix by the displayed vector to verify the kernel. Thus even locally at $1$ the horizontal functionals in this symmetry annihilating $F^3$ throughout a neighborhood have dimension at most one.

## 4. From a flat functional to Betti rationality

Identify the functional with a vector by the flat pairing $q$. Its rational functions make it single-valued on $B$, hence give a nonzero complex monodromy invariant. The rational invariant space $E^{\rm fix}$ complexifies to the full complex invariant space, by linear algebra. By [Deligne's fixed part theorem, Théorie de Hodge II, 4.1.1](https://www.numdam.org/item/PMIHES_1971__40__5_0/), this is a constant rational Hodge substructure. Equivalently use the [global invariant cycle theorem](https://webusers.imj-prg.fr/~fouad.elzein/Hodge.pdf#page=275) on a smooth projective compactification and then apply our projectors. The restriction maps from a fixed pure Hodge structure have constant kernel under transport.

On any constant subsystem the graded Gauss–Manin map is zero. At $1$ this map on the first two graded pieces of $E$ is multiplication, up to a nonzero scalar, by $G=12M-2U$ in the Jacobian ring. It is injective on each. Indeed reduce at 5 using the same basis minors. The degree-zero input gives $G\ne0$. For degree six the inputs are $M,U,W$. In their images inspect first the monomial $M^2$, then a monomial of $MU$, then a monomial of $MW$. Only the first input contributes to $M^2$. The remaining two have independent coefficients 12 on the last two respective tests, since $U^2$ and $UW$ have exponents divisible by three. All displayed test monomials survive modulo $(X_j^5)$. This nonzero minor proves injectivity in characteristic zero.

Thus the fixed part has no $(4,0)$ or $(3,1)$, and by conjugation no $(0,4)$ or $(1,3)$. It is entirely of type $(2,2)$. Its functionals therefore annihilate $F^3$ everywhere. The rank calculation in §3 bounds its dimension by one, and our explicit solution attains that bound. Finally the test vector $w_{(2,2,2,2,2,2)}$ at $1$ is invariant under the full product-one sixth root group. It has nonzero pairing with the constructed line. The self-adjoint projection onto $V$ thus has nonzero image on that rational line. The invariant Jacobian basis there consists of the five powers $1,M,\ldots,M^4$, so its middle Hodge number is one. This proves the proposition.
