# A curvature criterion for carrying a bundle along a Hodge locus

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** [The seven-direction test](moving-class.md#5-a-positive-construction-target-with-seven-obstruction-dimensions) · [A concrete bundle and its obstruction](marked-bundle.md) · [What the universal problem still requires](detection-in-families.md)

## 1. Statement

Consider a smooth projective family of complex $n$-folds $X_t$ over a small smooth base about $0$. Let a finite group $K$ act fiberwise and let $E$ be a $K$-equivariant holomorphic vector bundle on $X_0$. The group may be trivial. Choose a set $J\subseteq\{1,\ldots,n\}$ of Chern character indices. Mark the topological bundle in a differentiable local trivialization. Write $H_J$ for the **set** of nearby parameters where each transported $\operatorname{ch}_j(E)$ for $j\in J$ has type $(j,j)$.

Choose an invariant Hermitian metric on $E$ and write $R$ for the curvature of its Chern connection, of type $(1,1)$. Put $O=H^{0,2}(X_0,\operatorname{End}E)^K$. For $\beta\in O$, $j\in J$ and $1\le r\le\min(j,n-j)$ consider
$$
 P_{j,r}(\beta)=
 \big[\, [z^r]\operatorname{tr}((R+z\beta)^j)\,\big]
 \ \in H^{j-r,j+r}(X_0).
$$
Use any Dolbeault representative of $\beta$ and the wedge product with endomorphism composition. All words with $r$ insertions occur, in their original order. The Bianchi identity gives $\bar\partial_E R=0$. Changing representatives changes these traces by Dolbeault boundaries, so they are cohomological expressions in $\beta$ and the Atiyah class up to the conventional constant. Nonzero normalization constants have no effect on the common zero set.

**Proposed sufficient condition.** Suppose the common zero set of these homogeneous maps in $O$ is $\{0\}$. Then on every sufficiently near fiber with parameter in $H_J$ the fixed smooth bundle admits a compatible $K$-equivariant holomorphic structure. In particular the specified Chern characters are algebraic on those fibers. This is a pointwise conclusion on the Hodge locus. We do not assert a holomorphic bundle over a possibly nonreduced parameter scheme.

For $j=2$ on a fourfold these are the two conditions
$$
 [\operatorname{tr}(R\wedge\beta)]=0,\qquad
 [\operatorname{tr}(\beta\wedge\beta)]=0 .
$$
The linear semiregularity principle has substantial prior art, including [Buchweitz and Flenner, Theorem 5.1](https://arxiv.org/pdf/math/9912245#page=36). For the quadratic constraint compare [Cao and Leung, Theorem 10.8 and Corollary 10.10](https://arxiv.org/pdf/1407.7659#page=43), in the fixed Calabi–Yau fourfold setting. The argument here uses an actual family of smooth connections and an estimate on the normalized curvature. It is independent of the existence of a relative derived Darboux chart. We make no priority claim.

## 2. Solving the exact part of the curvature equation

Choose a differentiable local trivialization of the family by an invariant horizontal distribution. In it the group action is fixed. Use the same smooth equivariant bundle on each fiber, and identify the bundles of $(0,k)$-forms from the central complex structure with the nearby ones by type projection $I_t^k$. For small $t$ these are equivariant isomorphisms, smoothly varying and equal to the identity at zero.

Use central invariant metrics and put $d=\bar\partial_{\operatorname{End}E}$ at the center. Work in Sobolev spaces with integer $s>n+3$, where the real dimension is $2n$. Let $D_0$ be the central Chern connection. For an invariant central $(0,1)$-form $a$ of regularity $H^s$ in the coexact summand $\operatorname{im}d^*$ use the complex connection
$$
 D(t,a)=D_0+I_t^1 a,\qquad
 B(t,a)=(I_t^2)^{-1}F_{D(t,a)}^{0,2}.
$$
The connections need not be unitary. Let $\Pi$ be central Hodge projection **onto the exact summand** $\operatorname{im}d$ of $(0,2)$-forms. Here both images are the closed Hodge summands at the indicated regularities. The derivative in $a$ of $\Pi B$ at $(0,0)$ is
$$
 d:\ (\operatorname{im}d^*)_{H^s}\ \longrightarrow\
       (\operatorname{im}d)_{H^{s-1}} .
$$
This is an isomorphism by elliptic Hodge decomposition, with inverse $d^*G$ on exact forms for the Green operator $G$. It remains an isomorphism on invariants because the operators commute with $K$. The real Banach implicit function theorem produces small $a(t)$, with $a(0)=0$, for which $\Pi B_t=0$, writing $B_t=B(t,a(t))$.

In particular $d^*B_t=0$ and $d^*a(t)=0$. These equations give smoothness in the fiber variables. Indeed add $d d^*a(t)=0$ to the first equation. The second-order linear part in $a$ is a small smooth perturbation of the central Dolbeault Laplacian. The nonlinear terms contain at most one derivative of $a$. Elliptic regularity and Sobolev multiplication bootstrap $a$ to all orders.

The Bianchi identity on $X_t$ implies $\bar\partial_{D(t,a(t))} F_{D(t,a(t))}^{0,2}=0$, whether or not the bundle is holomorphic there. After identifying forms the differential operator converges to $d$ in operator norm $H^{s-1}\to H^{s-2}$, by smooth variation of the type projections and $a(t)\to0$ in $H^s$. Central Hodge theory, with $\mathcal H$ projection onto the harmonic summand, gives
$$
 \|B_t-\mathcal H B_t\|_{s-1}\le
 C\big(\|d B_t\|_{s-2}+\|d^* B_t\|_{s-2}\big)
 \le o(1)\,\|B_t\|_{s-1}.
$$
Consequently if $t_\nu\to0$ and $B_{t_\nu}\ne0$, a subsequence of $B_{t_\nu}/\|B_{t_\nu}\|_{s-1}$ converges strongly in $H^{s-1}$ to an invariant harmonic form $\beta$ of norm one. The compactness here is just compactness on a finite-dimensional harmonic space plus the estimate.

## 3. Testing the limit by Chern–Weil

Suppose such a sequence lies in $H_J$. Set $\epsilon_\nu=\|B_{t_\nu}\|_{s-1}$. For each $j,r$ above take any harmonic test form on $X_0$ of type $(n-j+r,n-j-r)$ and extend it smoothly as closed forms $\psi_t$ of that type. Smoothly varying Kähler metrics and local constancy of Hodge numbers give such extensions by harmonic projection.

Write $F_\nu$ for the curvature on $X_{t_\nu}$. By the Hodge assumption and Chern–Weil theory for complex connections,
$$
 0=\int_{X_{t_\nu}}\operatorname{tr}(F_\nu^j)\wedge\psi_{t_\nu}.
$$
Only terms of bidegree $(j-r,j+r)$ survive. A word with $b$ factors of type $(2,0)$ has $r+b$ factors of type $(0,2)$. Divide the integral by $\epsilon_\nu^r$. The words with $b>0$ tend to zero because all curvature components stay bounded and every $(0,2)$ factor is $O(\epsilon_\nu)$. The others converge to the test integral for $P_{j,r}(\beta)$, since the $(1,1)$ part tends to $R$ and the normalized $(0,2)$ part tends to $\beta$. Sobolev embedding justifies the products and limits. Nondegeneracy of the pairing with all such harmonic tests gives $P_{j,r}(\beta)=0$.

This contradicts the hypothesis. Thus $F^{0,2}=0$ at every sufficiently near point of $H_J$ for the chosen connections. Integrability of the $(0,1)$ operator gives the holomorphic bundle by Koszul–Malgrange. Equivariance holds by construction and GAGA gives algebraicity on each projective fiber. In particular the quadratic test was taken on actual curvature forms before passage to a limit. Squaring an obstruction in a square-zero ideal would give no information.

## 4. Eight invariant dimensions suffice on the sextic

Keep the notation $X,c,K,\eta$ of [the moving-class calculation](moving-class.md). Here $K$ has order 486 and preserves the holomorphic volume form $\Omega$. Let $E$ be a $K$-equivariant bundle on $X$ with
$$
 \operatorname{ch}_2(E)=a\eta^2+\lambda c,\qquad \lambda\in\mathbf Q^\times,\quad a\in\mathbf Q .
$$
We propose the following improvement to the earlier sufficient dimension seven.
$$
 \boxed{\dim H^2(X,\operatorname{End}E)^K\le8
 \quad\Longrightarrow\quad
 c\text{ is algebraic on every nearby fiber of the marked germ.}}
$$
The topological character stays Hodge on the germ by [Supplement W](../papers/three-parameters.md). Apply §§1–3 with $J=\{2\}$ there, using the ambient smooth invariant slice as base.

Here are the linear algebra details. On $O$ the trace pairing $Q(v,w)=\int_X\operatorname{tr}(v\wedge w)\wedge\Omega$ is nondegenerate by Serre duality and averaging. For a Kodaira–Spencer class $\xi$ let $o(\xi)$ be contraction with the Atiyah class of $E$. Up to a common nonzero normalization,
$$
 Q(o(\xi),v)=\langle \xi,[\operatorname{tr}(R\wedge v)]\rangle,\qquad
 Q(o(\xi),o(\tau))=\lambda B_c(\xi,\tau) .
$$
The first equality follows by contraction against $\Omega$. For the second, contraction of $\operatorname{tr}(R^2)/2$ is the trace of the contracted curvature times $R$. The ambient class remains of Hodge type in every sextic deformation, and $B_c$ is the derivative period form of $c$ under the Calabi–Yau identification of tangent vectors with $(3,1)$ classes. Compare [Buchweitz–Flenner, Corollary 4.3](https://arxiv.org/pdf/math/9912245#page=29) and [Bae–Kool–Park, Proposition 4.9](https://arxiv.org/pdf/2208.09474#page=65). The latter is stated with a determinant hypothesis. The trace argument here uses the whole endomorphism bundle, and $H^2(X,\mathcal O_X)=0$ anyway.

On the ten-dimensional fixed slice the period form has rank seven. The image of any nondegenerate seven-dimensional complement under $o$ is a nondegenerate seven-space $W$. The linear test forces $\beta\in W^\perp$. When $\dim O\le8$ this complement has dimension at most one and is nondegenerate. In it $Q(\beta,\beta)=0$ implies $\beta=0$. This is precisely the common-zero hypothesis. In dimension nine a residual hyperbolic plane would have isotropic vectors, so this dimension count alone would no longer suffice. This does not exclude other proofs for bundles with more obstructions.

Without equivariance the same argument uses the full period rank 423 on the 426-dimensional slice, so the corresponding sufficient bound for $\dim\operatorname{Ext}^2(E,E)$ is **424**. The [arithmetic check](../checks/marked_bundle.py) verifies the finite-dimensional inputs, not the analytic proof.

## 5. Limitation for a universal proof

The argument applies in arbitrary dimension with a starting holomorphic bundle satisfying the stated tests. For example, on a marked component a bundle realizing a nonzero multiple of the marked class up to known ambient terms, with the common-zero property, gives algebraicity on a local open set. For the [family criterion](detection-in-families.md), a single detector degree then works on a dense subset of that component by the countable closed-locus argument. A marked family with a group action needs that action on the neighborhood under consideration.

No construction of the initial bundle from arbitrary rational Hodge data is supplied. In particular at an isolated marked point, the hypothesis that one already has the desired Chern character of a holomorphic bundle contains the missing algebraicity. The [explicit bundle test](marked-bundle.md) illustrates the independent problem of getting a small enough obstruction space even when a representative on the central fiber is known.

## 6. Testing a nonsplit extension before applying the criterion

On a Calabi–Yau fourfold consider a holomorphic bundle extension
$$
 0\longrightarrow P\longrightarrow E_e\longrightarrow Q\longrightarrow0,
 \qquad e\in\operatorname{Ext}^1(Q,P).
$$
All groups in this section can instead be taken on invariants if the extension is equivariant and the finite group preserves the volume form. Put
$$
 D=\operatorname{Ext}^2(P,P)\oplus\operatorname{Ext}^2(Q,Q),
 \qquad \mu_e:\operatorname{Ext}^1(P,Q)\to D,\quad
 \eta\mapsto(e\eta,\eta e).
$$
Products use the order of composition of endomorphism-valued Dolbeault forms. Suppose $\operatorname{Ext}^2(P,Q)=0$, hence also $\operatorname{Ext}^2(Q,P)=0$ by Serre duality. There are two useful tests.

* In a first-order base direction $\xi$, the middle term lifts precisely when $(o_P(\xi),o_Q(\xi))\in\operatorname{im}\mu_e$, where $o$ denotes the obstruction from §4. The lift need not retain the subbundle.
* With the direct-sum Serre pairing on $D$, the obstruction space is isomorphic to $(\operatorname{im}\mu_e)^\perp/\operatorname{im}\mu_e$. Its dimension is $\dim D-2\operatorname{rank}\mu_e$.

For the first test use a smooth splitting and represent the holomorphic structure by a block upper triangular Dolbeault operator with upper entry a closed representative of $e$. Extend the smooth structures to the varied fiber to first order, retaining the triangular form at first. The curvature error has the two endpoint obstructions on the diagonal and zero lower entry. In a correction by an arbitrary matrix of $(0,1)$-forms, the lower-left equation asks that the lower-left entry $\eta$ be closed. The change to the diagonal errors modulo exact forms is $(e\eta,\eta e)$ by the graded commutator. Its overall sign can be absorbed in $\eta$. After solving these equations, the remaining upper-right error is closed by Bianchi and can be canceled since $\operatorname{Ext}^2(Q,P)=0$.

For the second test, filter the Dolbeault complex of $\operatorname{End}E_e$ by matrix position, from the lower-left to the diagonal to the upper-right, using the decreasing filtration by position at least the given one. Its [filtered-complex spectral sequence](https://stacks.math.columbia.edu/tag/012K) has ordinary block cohomology on the first page with differential $[e,-]$. On the middle column in total degree two the incoming differential is $\mu_e$ and the outgoing differential is its Serre adjoint up to sign by graded trace cyclicity. Their composite is zero. There are no higher differentials touching this middle column, and the two outer columns are zero in degree two by hypothesis. This proves the quotient assertion.

More generally put $h=\dim\operatorname{Ext}^2(P,Q)$, $r=\operatorname{rank}\mu_e$, and let $s$ be the rank of the differential from the degree-one diagonal groups to $\operatorname{Ext}^2(Q,P)$. Duality pairs this differential with the outgoing one from the degree-two lower-left group. Counting the three columns of the second page gives
$$
 \dim\operatorname{Ext}^2(E_e,E_e)\le\dim D+2h-2r-2s .
$$
Later differentials can only lower this bound. This provides a product-rank test for the sufficient bounds in §4. No extension attaining those bounds for the marked class is exhibited here.
