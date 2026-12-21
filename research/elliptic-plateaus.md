# Arbitrarily long intervals of constant rank before a new direction appears

**Research log · 21 December 2026 · AI-assisted, unrefereed.** [Differential and trace arguments](marked-motion.md) · [A rank-four example](elliptic-symbols.md) · [Reproduction](../checks/elliptic_rank.py)

## 1. Statement

Fix $p\ge2$ and let $E,F$ be complex elliptic curves with origins. Put

$$
X=E\times F\times(\mathbf P^1)^{2p-2},\qquad
H=\mathcal O_E(4[0])\boxtimes\mathcal O_F(4[0])\boxtimes\mathcal O(2,\ldots,2).
$$

For $L=H^m$, $m\ge1$, let $r_m$ denote the **complex dimension of the span of all marked evaluation rows** on the first-jet quotient. We require distinct points forming a minimal evaluation relation for $M=K_XL^p$ and a common section of $L$ whose first jet vanishes and Hessian is invertible there. No condition is imposed elsewhere. This definition uses the polynomial rows themselves. In particular it does not depend on the conjectured exhaustiveness of such rows.

Write $C_j=\binom{2j}{j}/(j+1)$ for the Catalan numbers and $q=\operatorname{rank}_{\mathbf Z}\operatorname{Hom}(E,F)$ for the rank of the group of homomorphisms of elliptic curves. We obtain the following statements.

1. For all $m\ge1$ one has $r_m\ge C_p$. Given a rational basis of $\operatorname{Hom}(E,F)\otimes\mathbf Q$ represented by homomorphisms of degrees $d_i>0$, all $m$ satisfying $2m>1+\max_i d_i$ give every primitive rational Hodge direction in the **span** under the pairing. In particular $r_m\ge C_p+q C_{p-1}$ at those degrees. For $q=0$ the product directions already suffice.
2. **For every positive integer $M_0$ there is a pair with $q=1$ such that**

$$
\boxed{r_m=C_p\quad (1\le m\le M_0),\qquad
r_m=C_p+C_{p-1}\quad\text{for all sufficiently large }m.}
$$

The first elliptic curve can be kept fixed for all $M_0$. For $p=2$ these ranks are two and three. The second assertion concerns exact ranks over all configurations at each degree, even if a practical search only visits a small subset.

All examples for fixed $p$ have the same Hodge numbers and Hilbert polynomial $16k^2(2k+1)^{2p-2}$ and occur in a single smooth polarized family. Thus a plateau of any prescribed finite length is insufficient evidence of stabilization from these data alone. This rules out a uniform degree bound of that kind for this detection method. It gives no counterexample to the Hodge conjecture, which holds throughout this family.

The proof below uses the [two Koszul computations](marked-motion.md). In particular the upper bound in the second assertion does not require the rationality argument via relative periods or a test of Betti rationality by numerical approximation.

## 2. Dimensions and the source of the extra directions

The very ample bundle $H$ satisfies the required vanishings for every $m\ge1$. Filter exterior powers of the normalized jet bundle by the exterior powers of $\Omega^1_X$. Each summand after a positive twist has positive degree on the elliptic factors and degree at least $2m-2\ge0$ on the rational factors. Apply Künneth. Also $H^1(L)=0$.

Normalize the point classes on the factors by the respective coefficients of $c_1(H)$, so the polarization is their sum. In a product of $2j$ curves the square-free classes made from $j$ point classes have dimension $\binom{2j}{j}$. Multiplication by the polarization from the preceding degree is injective by hard Lefschetz. The primitive quotient of this part therefore has dimension $\binom{2j}{j}-\binom{2j}{j-1}=C_j$. We use the primitive splitting to identify the quotient with the primitive subspace.

In degree $2p$ the remaining part on $X$ is

$$
H^1(E)\otimes H^1(F)\otimes H^{2p-2}((\mathbf P^1)^{2p-2}).
$$

The elliptic point classes annihilate the first two factors. Primitivity here just means primitivity on the product of rational curves. In bidegree $(p,p)$ this adds $2 C_{p-1}$ complex dimensions. Its rational Hodge rank is $q C_{p-1}$. Indeed polarization identifies rational $(1,1)$ tensors on the two $H^1$ factors with rational Hodge morphisms, equivalently homomorphisms of elliptic curves up to rational multiples. On homology a rational map compatible with the Hodge structures commutes with the complex structures. Clearing denominators makes it a complex linear map carrying one integral lattice into the other. It descends to a holomorphic homomorphism, algebraic by projectivity. Its graph gives the corresponding mixed class up to transposition or polarization convention. The other Künneth terms of a graph are point classes. See also [Rosen and Shnidman on the Néron–Severi groups of product abelian surfaces](https://arxiv.org/abs/1402.2233).

Consequently the complex primitive $(p,p)$ dimension is $C_p+2 C_{p-1}$ and the rational primitive Hodge rank is $C_p+q C_{p-1}$. The square-free classes and graphs times coordinate classes span the rational part. Each primitive projection is algebraic here by the displayed product decomposition.

## 3. Positive construction with a degree bound

For the square-free part take $S$ obtained by fixing $p$ factors at points. Its normal bundle is trivial. On $S$ the normal derivative of a section through $S$ can be prescribed arbitrarily in $(L|_S)^{\oplus p}$. For each normal coordinate use a section with a simple zero at its fixed point, sections nonzero at the other fixed points, and arbitrary sections on the free factors. This follows from very ampleness and the product formula for sections. Take general derivatives. There is a nonempty transverse zero set by positivity of $(L|_S)^p$ and Bertini. The restriction of $B=H^0(M)$ to $S$ is onto, and Kodaira vanishing gives all higher vanishings in [the trace computation, §3](marked-motion.md). Each support thus supplies its integration row for every $m\ge1$. Together they span $C_p$ dimensions.

For a nonzero homomorphism $f:E\to F$ of degree $d$ take

$$
S=\Gamma_f\times\{\text{fixed points on }p-1\text{ factors}\}
       \times(\mathbf P^1)^{p-1}.
$$

Its normal bundle is again trivial. The graph is the fiber over zero of $(P,Q)\mapsto Q-f(P)$. On $A=E\times F$ write $D$ for the exterior product of the degree-$4m$ bundles. The line bundle $D(-k\Gamma_f)$ is ample whenever $4m>k(1+d)$. Indeed in invariant unit-area metrics on the two curves the divisor of the graph has a semipositive representative pulled back from a point class on $F$. Its Hermitian form is $|v-df(u)|^2$. The squared norm of $df$ is $d$ by integration, so the largest eigenvalue of this form is $1+d$. The form of $D$ is $4m$ times the identity in this normalization.

Assume $2m>1+d$. Kodaira vanishing on $A$ for $D(-2\Gamma_f)$ and $D(-\Gamma_f)$ gives surjections

$$
H^0(D(-\Gamma_f))\longrightarrow H^0(D|_{\Gamma_f}\otimes N_{\Gamma_f/A}^\vee),
\qquad H^0(D)\longrightarrow H^0(D|_{\Gamma_f}).
$$

The first map prescribes the graph-normal derivative. The second, with simple zeros on the fixed rational factors, supplies the other normal derivatives independently. Restriction of $B$ is onto by the same reasoning with $D^p(-\Gamma_f)$ and evaluation on the fixed factors. On $S$ the remaining vanishings follow again from Kodaira vanishing. General normal derivatives therefore give a circuit with

$$
\#Z=p!\,4m(1+d)(2m)^{p-1}
$$

marked nodes, since $L|_S$ has degrees $4m(1+d),2m,\ldots,2m$. The trace calculation recovers the integration functional of $S$. We have no need to control the rest of the singular locus. Varying the fixed factors and taking the given basis of homomorphisms gives all the mixed directions modulo the square-free ones. This proves assertion 1. The bound is sufficient. The [fourfold calculation](elliptic-symbols.md) works at equality in one case.

In this family a rational Hodge tensor can supply the needed homomorphism by the lattice argument of §2. This depends on the tensor product of **weight-one** Hodge structures and does not produce a cycle for an arbitrary higher-weight structure.

## 4. A fixed exponent on a two-dimensional parameter space

Vary both elliptic factors independently in the Legendre family over $B_0=\mathbf A^1\setminus\{0,1\}$, restricting to a nonempty open where the map to the $j$-line has nonzero derivative. Write $T=B_0\times B_0$ for the resulting open parameter surface. Its two tangent directions give independent nontrivial elliptic variations. One can see this from the derivative of the period coordinate, since the elliptic $j$-invariant is locally a function of the period.

For each fixed $m$ there is a finite collection of algebraic parameter spaces for all the marked data. Indeed the size is at most $1+\dim B$. Use the relative products of the family, the evaluation bundles, the section and a tuple of nonzero relation coefficients. Rank one less than the size, distinctness, the relation equations, first-jet vanishing and the open Hessian tests are locally closed conditions. The sections of $L$ and $M$ form bundles by the explicit product vanishings and base change. Take reduced structures for this argument.

Stratify each incidence into finitely many smooth locally closed pieces so that each piece maps submersively to an open part of the smooth locus of its irreducible image closure in $T$. To obtain these pieces, on each irreducible component use generic smoothness in characteristic zero over its image closure, shrink to smooth open sets, then repeat on the smaller-dimensional complement. This works even if the original incidence has singular or nonreduced points. It suffices to obtain some lifts of tangent directions through each underlying point.

There are only finitely many image closures for fixed $m$. Let $D_m\subsetneq T$ be the union of the proper ones. Away from $D_m$ every marked configuration can move to first order in **both** base directions. Also choose a finite set $P_m\subset T$ containing the zero-dimensional image closures, the singularities of the curve closures and all intersections of distinct curve closures. Away from $P_m$ a common nonzero tangent direction lifts through every configuration on that fiber. Indeed the pieces with dominant image allow every direction, and at most one smooth image curve passes through the base point. The statements also hold vacuously on empty incidences.

The primitive $(p+1,p-1)$ space is

$$
H^{1,0}(E)\otimes H^{1,0}(F)\otimes
H^{p-1,p-1}_{\rm prim}((\mathbf P^1)^{2p-2}).
$$

Its last factor has dimension $C_{p-1}$. Varying the first curve contracts its holomorphic differential to a nonzero class of type $(0,1)$ on that curve. Varying the second gives the other summand. Thus a nonzero tangent direction gives an image of dimension $C_{p-1}$, and the two coordinate directions together give dimension $2 C_{p-1}$. By [the first-order identity, §2](marked-motion.md) every score row annihilates each such commonly liftable image. Combined with §3 this proves

$$
r_m=C_p\quad\text{on }T\setminus D_m,\qquad
r_m\le C_p+C_{p-1}\quad\text{on }T\setminus P_m .
$$

This argument needs no inference that the kernel of an infinitesimal test equals an algebraic space. It uses only one implication from moving data to a vanishing score.

## 5. Choosing a fiber with an arbitrarily delayed increase

Fix the first parameter outside the projections of all $P_m$ to the first coordinate and outside the parameters of all vertical curve components of the $D_m$. Also exclude elliptic curves with complex multiplication. These exclusions are countable, so this is possible over $\mathbf C$. On the resulting vertical curve the upper bound $C_p+C_{p-1}$ holds for **every** $m$, and each $D_m$ intersects it in a finite set.

There are infinitely many distinct isomorphism classes of curves isogenous to this fixed non-CM curve. For example, write the latter as $\mathbf C/(\mathbf Z+\tau\mathbf Z)$ and use the lattices $\mathbf Z+N\tau\mathbf Z$ for positive integers $N$. An isomorphism between two such period points would give an integral fractional linear relation of determinant one. Since $\tau$ is not quadratic, comparing coefficients forces equal $N$. Only finitely many of the isomorphism classes lie outside the chosen Legendre open, as the Legendre $j$-map is nonconstant and misses at most finitely many values on the open.

For any $M_0$ choose one such second curve outside the finite union of the slice intersections for $1\le m\le M_0$. Then §4 gives the initial equalities. Here $q=1$, since composition with a rational inverse of an isogeny identifies the rational Hom space with the endomorphism algebra $\mathbf Q$ of the fixed non-CM curve. The construction in §3 supplies the final lower bound at every sufficiently large exponent, meeting the upper bound. This proves assertion 2. It does not assert monotonicity between the two intervals.

## 6. What this changes for a search

An arbitrarily long initial sequence of exact ranks can coincide on two fibers even though their eventual ranks differ. On the fixed vertical curve a point outside the countably many slice intersections and isogeny parameters gives $r_m=C_p$ for all $m$. A point chosen as in §5 agrees to any prescribed finite length and then reaches a larger value. This distinguishes a bound depending on the complexity of the particular rational data from a uniform bound depending only on the family. It does not rule out methods that also use the periods or other arithmetic information of an individual fiber.

For background on the algebraicity of loci for Hodge classes see [Cattani, Deligne and Kaplan](https://arxiv.org/abs/alg-geom/9402009). Our argument concerns the images of bounded-degree marked configurations. It gives no general converse from a Hodge locus to such configurations and no new case of the Hodge conjecture.
