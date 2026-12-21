# Supplement B. Simultaneous nodal realization and the rational Hodge conjecture

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** This is a reformulation and a construction for algebraic input. Its universal existence condition is open.

Let $(X,h)$ be a smooth connected complex projective variety of dimension $2p$, $p\ge2$, with a very ample class. Use rational coefficients, with $P$, $\pi_P$, $W(D)$ and $\delta(D)$ as in [Supplement A](residual.md). Put

$$
A_P=\pi_P\,\mathrm{cl}(\mathrm{CH}^p(X)_{\mathbf Q}),\qquad
T_P=P\cap H^{p,p}(X).
$$

Here $P$ denotes a rational vector space, embedded in its complexification. The projection preserves Hodge type by hard Lefschetz. In defining $A_P$ we do not assume that projecting an algebraic class preserves algebraicity.

The construction in §1 also appears in [Note IV, p. 3](relations.tex). The focus here is the equivalence in §2 and the quantifiers on the subspace and degree.

## 1. Starting with an arbitrary algebraic cycle

**Proposition.** For each rational subspace $W\subset A_P$ of dimension $r$, and every sufficiently large integer $m$, a divisor $D\in |mh|$ with at worst ordinary double points satisfies $W(D)=W$ and $\delta(D)=r$.

**Proof.** Choose lifts of a basis to rational algebraic cycles. Clear denominators independently for each basis vector. For one lift write $\alpha=\sum n_j[Z_j]$ with integral coefficients and integral subvarieties of codimension $p$. In the Grothendieck group of $X$ set $\xi=\sum n_j[\mathcal O_{Z_j}]$. The leading term formula for the Chern character gives

$$
\mathrm{ch}_i(\xi)=0\quad(i<p),\qquad
\mathrm{ch}_p(\xi)=\mathrm{cl}(\alpha).
$$

This formula applies to singular subvarieties as well. See Fulton, *Intersection Theory*, 2nd edition, §18.3, or use a resolution of each subvariety and Grothendieck–Riemann–Roch. For the latter argument the higher direct images and the difference of the degree-zero direct image from the structure sheaf are supported in smaller dimension. Induct on support dimension, using the filtration by classes of structure sheaves in the coherent Grothendieck group.

Since $X$ is smooth projective, finite locally free resolutions write $\xi=[A]-[F]$ for algebraic vector bundles. For $N$ large take a surjection $\mathcal O_X(-Nh)^M\to F$ with kernel $K$. Thus

$$
[A\oplus K]=\xi+M[\mathcal O_X(-Nh)].
$$

Increase the rank to at least $p$ with trivial summands if necessary. Twist the resulting bundle by a sufficiently high power of $h$ to obtain an ample, globally generated bundle $E$ whose twist down by $h$ is globally generated. All lower Chern characters of $E$ are polynomials in $h$ and $\mathrm{ch}_p(E)$ differs from $\mathrm{cl}(\alpha)$ by a multiple of $h^p$. Newton's identities give

$$
\pi_P c_p(E)=(-1)^{p-1}(p-1)!\,\pi_P\mathrm{cl}(\alpha).
$$

In particular the new classes span the original rational subspace. This use of an actual bundle, with arbitrary rank, is what allows negative coefficients in the input cycle.

For clarity, the remaining geometric steps are as follows. For each bundle of rank $b$ choose $b-p+1$ general sections. Their first dependence locus has class $c_p(E)$ and is nonempty because this class has nonzero primitive projection. Surjective evaluation gives transversality to the rank strata. The second drop has expected codimension $2(p+1)>2p$. Applying this argument to the product of the systems gives smooth supports of dimension $p$, transverse in pairs, with empty triple intersections.

The incidence of relations in $M'=X\times\mathbf P^{b-p}$ is isomorphic to the support because the kernel at each point is a line. It is the zero set of a section of the ample rank $b$ bundle $E\boxtimes\mathcal O(1)$. It is connected by the ample bundle argument of [Note III, p. 4](simultaneous.tex). In detail, the complement of the induced hyperplane in the projective bundle of line quotients is affine, of dimension $\dim M'+b-1$. Over the complement of the zero set it is an affine space bundle. The affine cohomological dimension bound and duality give vanishing of relative cohomology in degrees at most $\dim M'-b=p$, hence connectedness.

The maximal minors generate the support ideal locally. Wedging the chosen sections with $p-1$ further generating sections gives its generators with twist $\det E$. For each support choose $a_i$ so that $\mathcal O_X(a_i h)\otimes(\det E_i)^{-1}$ is globally generated. The [support lemma of Note III, p. 2](simultaneous.tex) applies for every $m\ge1+\sum a_i$. It bounds the defect above by $r$ using the graph blowup and weak Lefschetz, and below by the dimension of the independent primitive classes. This proves both equalities. If $r=0$, a smooth section suffices. $\square$

## 2. A universal existence condition

**Corollary.** The following statements are equivalent.

1. The rational Hodge conjecture holds for smooth complex projective varieties.
2. For every $(X,h)$ as above and every rational $W\subset T_P$, all sufficiently large $m$ admit a divisor as in the proposition, with $W(D)=W$ and $\delta(D)=\dim W$.
3. For every such $(X,h)$ there is some $m>0$ and a divisor with at worst ordinary double points for which $T_P\subset W(D)$.

**Proof.** Under 1, every vector of $T_P$ is algebraic, so the proposition gives 2. Take $W=T_P$ for 3.

For the converse, let $A$ be any rational middle Hodge class. Under 3, some $f_*u$ projects to $\pi_P A$. Thus $A-f_*u=h\,v$ for a rational class $v$. The projection formula gives $f_*f^*v=mh\,v$, so $A=f_*(u+f^*v/m)$. By Poincaré duality on the resolution, the homology class dual to $A$ comes from $D$. This is precisely the condition of [Thomas, Theorem 1.1](https://arxiv.org/pdf/math/0212216) in dimensions at least four. In dimension two the condition follows from the Lefschetz $(1,1)$ theorem. Represent the integral multiple of the divisor class as a difference of two very ample divisors by twisting, and take general smooth transverse members with sum in a multiple of $h$ by using the pair $Nh+A'$ and $Nh-A'$ for an integral multiple $A'$ of $A$. Their difference represents $2A'$ and their sum is nodal. Thomas's theorem now gives 1 in every dimension and codimension. $\square$

## 3. Where a proof must add information

The converse uses a condition on **all** smooth even-dimensional varieties. One successful construction on a fourfold cannot be substituted for that quantifier. In the forward construction the first line already assumes algebraic lifts. Starting with a rational Hodge class, the missing step is to produce the nodal image in 3 without assuming an algebraic lift, or to construct such a lift independently. A topological K-class gives no algebraic sections. The exact degree calculation in [Supplement A](residual.md) addresses a later step.
