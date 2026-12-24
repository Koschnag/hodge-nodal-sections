# An explicit degree bound from the norm on a product fourfold

**24 December 2026 · AI-assisted working note.** Base revision [fc79eec](https://github.com/Koschnag/hodge-nodal-sections/commit/fc79eec008957ca6120c61a0b869f2159112f775). This is a refinement of the [elliptic plateau calculation](elliptic-plateaus.md), using its marked-circuit construction in §3. It concerns a family where algebraicity is known. The estimate below is sufficient and need not be optimal.

Let $X=E\times F\times\mathbf P^1\times\mathbf P^1$ with $H$ as in that calculation and let $\alpha$ be a nonzero integral primitive Hodge class of degree four. Put $N=\int_X\alpha^2$. For every integer $m\ge1$ with
$$
2m>1+N/4
$$
there is a marked circuit for $H^m$ with nonzero pairing against $\alpha$, using the trace formula of [marked motion](marked-motion.md). If $\alpha$ has only square-free terms, every $m\ge1$ suffices. For a rational class first take an integral multiple. The bound uses the norm of that multiple.

**Derivation.** Write $e,f,u,v$ for the four pullbacks of the integral point classes in order. The integral Künneth decomposition is torsion-free. The only part outside the span of pairwise products of point classes has one degree-one factor from each elliptic curve, and a point class from one rational curve. Multiplication by $c_1(H)=4e+4f+2u+2v$ kills the elliptic point factors on this part. Thus primitivity gives
$$
\alpha=\alpha_0+\beta(u-v),\qquad
\beta\in H^1(E,\mathbf Z)\otimes H^1(F,\mathbf Z),
$$
where $\alpha_0$ is primitive and square-free. The two summands are orthogonal. The Hodge condition makes $\beta$ a $(1,1)$ tensor. By the integral unimodular pairing on $H^1(E,\mathbf Z)$ it corresponds to an integral morphism of weight-one Hodge structures (with the polarization twist), hence to a homomorphism $g:E\to F$ via the homology lattices. Equivalently $\beta$ is the mixed component of the graph of $g$, with the sign fixed by the graph correspondence. In the nonzero case $g$ is an isogeny of degree $d$.

The graph has class $[\Gamma_g]=de+f+\beta$, as is seen by intersecting with $e$ and $f$. Its square is zero since translations give disjoint fibers of the difference map. It follows that $\int_{E\times F}\beta^2=-2d$. Also $\int_{\mathbf P^1\times\mathbf P^1}(u-v)^2=-2$. The middle primitive pairing is positive definite on real $(2,2)$ classes, so
$$
N=\int_X\alpha_0^2+4d\ \ge\ 4d.
$$
For $\beta\ne0$ the pairing with the test class $([\Gamma_g]-de-f)(u-v)$ is exactly $4d$ by orthogonality. The subtracted terms are square-free. By §3 of the plateau calculation the graph times either point class and all the subtracted terms are in the span of integration rows for $2m>1+d$. Hence some individual row is nonzero on $\alpha$. For $\beta=0$ the square-free rows already pair nontrivially by definiteness.

**Scope.** For a pure mixed input the norm is exactly $4d$. The estimate therefore makes explicit the dependence on the integral input in a family with arbitrarily long rank plateaus. This construction uses the description of weight-one Hodge morphisms by homomorphisms of elliptic curves. It leaves the general common-section problem open.
