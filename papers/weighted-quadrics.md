# AK · A family of sextics and the limit of weighted quadrics

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** The first result varies the ambient fourfold while retaining a fixed nodal threefold. The second keeps the Dwork pencil and allows all nonzero weights in one family of quadrics. The two variations answer different questions.

[Original construction](nodal-quadric.pdf) · [Image formula](nodal-rank.md) · [Checks](../checks/nodal_rank.py)

## 1. Varying the fourfold

In $\mathbf P^5$ put $p_i=x_i y_i$, $M=p_1p_2p_3$, $q=\sum p_i$, $s_2=\sum_{i<j}p_ip_j$ and

$$
F_k=\sum_{i=1}^3(x_i^6+y_i^6)-kM .
$$

Write $Y=V(q,F_{10})$ and let $A$ run through all homogeneous quartics in six variables. Consider

$$
X_A=V(F_{10}+qA).
$$

**Claim.** For every smooth $X_A$, the primitive image of $Y$ has dimension one and is algebraic. One and the same irreducible surface in $Y$ can be used for all these fourfolds. The parameter space of smooth members is a nonempty open subset of affine $126$-space.

Indeed the intersection with $V(q)$ is scheme-theoretically constant. The [original calculation, §§2–4](nodal-quadric.pdf#page=2) gives $432$ nodes and $h(8)=431$ for their evaluation ranks. Strict growth gives $h(9)=h(12)=432$. [AJ, §5](nodal-rank.md) therefore gives rank $432-431=1$ throughout. Alternatively the pushforward of a fixed cycle in $Y$ is locally constant in the homology local system of this smooth proper family. Over a small contractible base a differentiable trivialization makes the inclusions of $Y$ homotopic. The primitive projection is flat since the hyperplane class is global. The smooth locus is connected and contains $A=0$, so the irreducible surface of [the original draft, §6](nodal-quadric.pdf#page=6) works everywhere if the original construction holds. This second argument is independent of the general rank formula.

The $126=\binom{9}{5}$ parameters are coefficients in the space of equations. No two give proportional equations, by restriction to the quadric. Projective orbits have dimension at most $35$. Thus even allowing coordinate changes there are at least $91$ dimensions of variation. An abstract isomorphism also preserves the hyperplane bundle by Lefschetz and extends to a projective transformation via the complete linear system. The original diagonal symmetry need not extend, and we assert no invariant-line statement for arbitrary $A$.

**An explicit period along a curve.** Put $A=a s_2$. With the same representatives and orientations as in the original calculation, the multipliers become $14-3a$, $6-a$ and $-6-a$. They are all nonzero on smooth members. The relation $c$ and the volume factors $J_s$ on the fixed quadric are unchanged. Only the torus stratum contributes to the numerator $M^2$. The period sum, before the common tube constant, is

$$
\sum_s c_s J_s\frac{M(s)^2}{\lambda_s+a s_2(s)}
=\frac{324\cdot4}{864(14-3a)}
=\frac{3}{2(14-3a)} .
$$

It gives $3/28$ at $a=0$. This curve already moves transversely to the projective orbit at zero. The monomial $p_1^2p_2$ occurs in $q s_2$ and in none of the infinitesimal coordinate changes $z_i\partial_{z_j}F_{10}$ for the six coordinates $z_i$.

### How much of the Hodge conjecture follows in this family?

For a **very general** $A$ the entire space of rational $(2,2)$ classes on $X_A$ is spanned by the hyperplane square and the surface above. In particular its primitive part has dimension one. Here very general allows a countable union of proper closed exceptional subsets.

This is an application of an existing theorem. Our $Y$ is a threefold with isolated singularities cut out by a smooth quadric and a sextic in $\mathbf P^5$. The full linear system of sextics through it consists of $c F_{10}+qA$ by the complete intersection ideal. The locus $c=0$ has no smooth members. In [Di Gennaro and Franco, Theorem 1.2](https://arxiv.org/pdf/math/0605341#page=3) we have $m=2$, $n=6$ and $k=2$, so $n>\max(k,2m+1)=5$. Their theorem gives surjectivity on the spaces spanned by algebraic surface classes for a general member. Their [Corollary 1.6](https://arxiv.org/pdf/math/0605341#page=6) gives the Hodge conjecture there. Applying these statements with the very general quantifier gives the upper bound two since $b_4(Y)=2$. The lower bound follows from the nonzero primitive image, also proved by the [blowup comparison](nodal-blowup.md) without period calculations. The equality of dimensions over $\mathbf Q$ follows by complexifying the rational cycle spans.

The existence of a nonzero supported primitive class holds on **every smooth member**. The upper bound on all rational Hodge classes holds here only for **very general members**. In particular it cannot be applied to $A=0$, which already has many additional algebraic classes.

## 2. A classification inside the Dwork pencil

Let $X_k=V(F_k)$ with $k^6\ne6^6$. For $b_i\in\mathbf C^\times$, set $q_b=\sum b_i p_i$ and suppose $Y_b=X_k\cap V(q_b)$ is a threefold with at most ordinary double points. Let $G$ denote the product-one diagonal sixth roots modulo scalars acting on $X_k$. For this section consider projection of its homology image onto the primitive $G$-invariants by averaging on $X_k$.

**Claim.** This projection is nonzero exactly when

$$
b_1^6=b_2^6=b_3^6,\qquad
\frac{k}{\zeta_1\zeta_2\zeta_3}\in\{10,-10\},
\qquad \zeta_i=b_i/b_1 .
$$

Thus every positive case in this family is carried to the coefficient-ten example by rescaling coordinates. Permuting the six coordinates gives the same conclusion for any pairing of them. The claim does not rule out general quadrics, other types of section or other Hodge directions.

To test this projection it suffices to use the numerator $M^2$. The invariant primitive $(2,2)$ space has dimension one by the Fermat character computation and deformation along the smooth pencil. The residue of $M^2$ generates its middle quotient at every smooth parameter. In fact the Hessian identity in [the original draft, §7](nodal-quadric.pdf#page=7) is polynomial in $\tau=k/6$ and reads

$$
\det\operatorname{Hess}(F_k)=30^6(1-\tau^6)M^4
\quad\text{in the Jacobian ring}.
$$

The Hessian generates the socle for a smooth hypersurface, so $M^2\ne0$ there. The residue is invariant and the middle pairing is nondegenerate on the invariant summand by averaging. By [AJ, §§3–4](nodal-rank.md) it is enough for vanishing to interpolate $M(s)^2/\lambda_s$ on the nodes by a degree-eight form. Here $dF_k=\lambda_s\,dq_b$ at $s$. This vanishing implication uses only the first evaluation block and the period formula for supported classes.

## 3. Product ratios at singular points

Write $z_i=b_i p_i$, $c_i=b_i^{-3}$, $h=k/(b_1b_2b_3)$ and $s_2(z)=\sum_{i<j}z_i z_j$. Then $\sum z_i=0$. The gradient equations give

$$
6x_i^6-h z_1z_2z_3=6y_i^6-h z_1z_2z_3=\lambda_s z_i .
$$

A zero pair product forces both coordinates in the pair to vanish. For $z_i\ne0$ set $x_i^6=y_i^6=\epsilon_i c_i z_i^3$ with $\epsilon_i=\pm1$. Using the cubic with roots $z_i$ we obtain

$$
\lambda_s=(6\epsilon_i c_i-h)z_i^2-hs_2(z).
$$

On the boundary there is just one zero pair. The two other products are opposite and require $c_j^2=c_l^2$ for the remaining indices $j,l$. Each allowed zero position gives one projective product ratio on the line $\sum z_i=0$.

On the torus all $D_i z_i^2$ are equal, where $D_i=6\epsilon_i c_i-h$. None can vanish, since simultaneous vanishing would force $k^6=6^6$. For a fixed sign triple, after a common rescaling the three squares are $1/D_i$. There is at most one projective ratio with sum zero. Indeed two signings of three nonzero square roots giving sum zero must differ by global sign. Different points over the same ratio and the same sign triple have the same normalized $\lambda_s$ and $M(s)$.

## 4. Bounding the number of torus ratios

Suppose first that the three $c_i^2$ are not all equal. We count possible sign triples before identifying projective ratios. If any one of the six choices for a $D_i$ vanishes there are at most four triples. Otherwise each index supplies a two-element set

$$
T_i=\{1/(6c_i-h),\ 1/(-6c_i-h)\}.
$$

The sum of the reciprocals of the two entries is always $-2h$. Two sets either coincide or are disjoint, with equality equivalent to $c_i^2=c_j^2$. A choice of $a\in T_1,b\in T_2$ allows only the two distinct third entries $(\sqrt a\pm\sqrt b)^2$. If both occur their sum is $2(a+b)$ and their squared difference is $16ab$.

**Three distinct sets.** No square face of the cube of choices can consist entirely of allowed triples. Fixing $a$ and allowing both third entries for both choices of $b$ would force the same $2(a+b)$ for distinct $b$. The same argument applies after permutations. Six allowed vertices would therefore leave two opposite vertices missing, since each face must contain a missing vertex. Seven or eight are impossible. Label the opposite missing vertices $000,111$. Both third entries must occur for each of the pairs $01,10$ in the first two coordinates. Equality of the sums and squared differences forces

$$
\{a_0,b_1\}=\{a_1,b_0\}.
$$

This contradicts disjointness and $a_0\ne a_1$. There are at most five triples and no boundary ratios.

**Exactly two equal sets.** Say $T_1=T_2=\{a,b\}$. Each equal pair allows at most one nonzero third entry, $4a$ or $4b$. The two ordered mixed pairs have identical options. Five or more triples would require both mixed options and at least one equal-pair option. Interchanging $a,b$ if necessary, this gives $(\sqrt a\pm\sqrt b)^2=4a$ and $b\ne a$, so $b=9a$. The third set would then be $\{4a,16a\}$. Its reciprocal sum $5/(16a)$ differs from $10/(9a)$ for the first set, a contradiction. There are at most four torus triples and one boundary ratio.

## 5. Interpolation and the equal-weight exception

When $h\ne0$, distinct torus triples give distinct ratios. Indeed coincident ratios imply $D_i'=rD_i$ for a common nonzero $r$. An unchanged sign forces $r=1$ and equality of all signs. Flipping all three would give $(r+1)D_i=-2h$ for every $i$, forcing equal $D_i$ and hence equal $c_i^2$. We are still assuming unequal squares. The value of $M^2/\lambda$ at a chosen product representative is therefore single-valued on each torus ratio. At the boundary it is zero. There are at most five ratios in total. A binary quartic on the product line interpolates the prescribed values, with the correct homogeneity four in $z$ and eight in the original coordinates.

When $h=0$, opposite triples occur together over the same ratio, so there are at most two torus ratios and at most one boundary ratio. The value of $M^2/\lambda^2$ is single-valued at each normalized ratio, since $\lambda^2=36c_i^2z_i^4$ at any nonzero pair. Interpolate these values by a binary quadratic $B_2(z)$, zero at the boundary when present. Then $\lambda B_2(z)$ agrees with $M^2/\lambda$ at the nodes. This is a degree-eight evaluation because $B_2(z)$ has degree four in the original coordinates, the partials of $q_b$ span all linear forms and $\lambda\partial_i q_b=\partial_i F_k$ there. This finishes the vanishing for unequal squares.

Finally suppose all $c_i^2$ are equal. The change $y_i'=\zeta_i y_i$ reduces to the unweighted quadric and coefficient $k'=k/\prod\zeta_i$. This change commutes with $G$. On the torus three equal signs would give equal squares and no nonzero zero-sum triple. With a singleton sign $\epsilon$ and two opposite signs the repeated products must be equal, so the singleton is minus twice either. Consequently

$$
4(6\epsilon-k')=-6\epsilon-k',\qquad k'=10\epsilon .
$$

At every other smooth parameter the only nodes are the 108 boundary points of the original calculation. Their degree-eight rows are independent, since the original 432 rows have a unique relation with full support. Equivalently [the check](../checks/nodal_rank.py) gives rank 108 directly. The local boundary quadratic form of the original draft has mixed coefficient $k'-6\epsilon$ and is nonsingular here. The primitive image is zero. At $10$ the original period sum is nonzero. Simultaneously negating the three $y_i$ interchanges $10$ and $-10$ and preserves the quadric. This proves the classification subject to the geometric argument in the linked drafts.

## Reproducibility and limitations

Run `python3 -B checks/nodal_quadric.py` and `python3 -B checks/nodal_rank.py`. The latter computes the character ranks at degrees eight, nine and twelve, the rational period along the curve, the face count and the two elementary sign identities. The combinatorial proof over $\mathbf C$ and its geometric application require independent reading. No equation for an individual irreducible surface is extracted here. The next search within the Dwork pencil must go beyond weighted pairings to obtain a genuinely different positive parameter by this method.
