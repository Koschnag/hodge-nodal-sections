# A family test for the missing existence step

**Research roadmap · 21 December 2026 · AI-assisted, unrefereed.** [Moving-class calculation](moving-class.md) · [Earlier equivalence](../papers/simultaneous-equivalence.md) · [Marked points](marked-circuits.md) · [Fixed-degree limitations](elliptic-plateaus.md)

## 1. What would suffice

Let $X$ be smooth complex projective of dimension $2p$, $p\ge2$, with a very ample line bundle $H$. A divisor $D$ **detects** a class $\alpha$ if its restriction to $H^{2p}(D_{\rm red},\mathbf Q)$ is nonzero. We allow all effective divisors in $|H^m|$, including reducible and singular ones.

The following existence statement, with the indicated quantifiers, has the full force of the rational Hodge conjecture.

> For every such polarized variety and every nonzero primitive rational Hodge class $\alpha$ in middle degree, some positive $m$ and some $D\in |H^m|$ detect $\alpha$.

This form asks for one nonzero pairing. [Thomas, Theorem 1.1](https://arxiv.org/pdf/math/0212216#page=1) gives a related equivalence using homological realization on a nodal section. See also [Saito on generalized Thomas sections](https://arxiv.org/abs/0806.1461). The argument below states why nonzero detection suffices when required for **every** rational primitive class.

Assume the Hodge conjecture in smaller codimension. The image of $\alpha$ in the cohomology of a proper divisor is pure of weight $2p$. Pullback to the disjoint union of smooth projective resolutions of its components cannot kill that nonzero image. Indeed the kernel of this pullback has weights below $2p$ by proper cohomological descent and the weight filtration, as in [the marked argument, §5](marked-circuits.md#5-what-remains-of-the-general-existence-problem). Compare the [remark of Totaro recorded by Thomas](https://arxiv.org/pdf/math/0212216#page=5).

On a component resolution $Z$ of dimension $2p-1$ write the nonzero restriction as $L\beta$ by hard Lefschetz for an ample class $L$. Here $\beta$ is a rational Hodge class of degree $2p-2$. There is a rational Hodge class of that degree pairing nontrivially with $L\beta$. For example, decompose $\beta$ by Lefschetz and choose the sign on each summand so that the resulting pairing is definite by the Hodge–Riemann relations. The smaller-codimension hypothesis makes the chosen class algebraic. Its pushforward pairs nontrivially with $\alpha$. The removed ambient Lefschetz term of its primitive projection is algebraic by the same induction.

A proper rational subspace of primitive algebraic classes would have a nonzero rational Hodge orthogonal complement by definiteness, contradicting detection. This proves the middle step conditionally. To pass to all dimensions use hard Lefschetz below dimension $2p$ and the pencil induction above it, including the base-locus correction in [the first-jet argument, §6](jet-interpolation.md#6-the-open-existence-problem-in-finite-dimensional-terms) and [Thomas, Proposition 2.1](https://arxiv.org/pdf/math/0212216#page=3). Conversely, if $\alpha$ is algebraic, a sufficiently high degree divisor can contain its cycle components. Nonzero self-pairing forces detection on that divisor.

Two boundaries matter. Detection for a single $\alpha$ may only produce a different class pairing with it. A result for hypersurfaces in projective space alone does not establish this statement for arbitrary $X$.

## 2. A closed locus at fixed degree

Let $f:\mathcal X\to B$ be a smooth projective family over a complex algebraic variety with a relatively very ample $H$ and a global flat section $\alpha$ of $R^{2p}f_*\mathbf Q$. Take $m$ large enough that sections of $H^m$ on the fibers form a vector bundle commuting with base change. Let $P_m\to B$ be its projective bundle of lines and $g:\mathcal D\to P_m$ the proper universal divisor. Define
$$
 E_m=\{(b,D)\in P_m:\alpha_b|_{D_{\mathrm{red}}}\ne0\},\qquad
 B_m=\operatorname{im}(E_m\to B).
$$

**Lemma.** Both $E_m$ and $B_m$ are Zariski closed, as sets. Once the projective bundles exist in successive degrees, $B_m\subseteq B_{m+1}$.

**Proof.** The pullback of $\alpha$ to $P_m$ restricts to a section of $R^{2p}g_*\mathbf Q$. Proper base change identifies its stalk at $(b,D)$ with the indicated restriction. Its zero-stalk locus is open in the classical topology by the sheaf axiom. The higher direct image is constructible with respect to a finite algebraic stratification. The section is locally constant on each stratum, so its nonzero locus is algebraically constructible after separating connected components. See [Maxim and Schürmann, §2](https://people.math.wisc.edu/~lmaxim/handbook.pdf) for the constructible sheaf formalism. A constructible subset closed in the classical topology is Zariski closed, by taking the closure of each locally closed stratum. Proper projection gives closedness of $B_m$. Adding a hyperplane divisor preserves nonvanishing because the restriction to the old divisor factors through the union.

This proof deliberately includes every divisor in the projective system. Requiring only ordinary double points defines an open condition and loses the proper projection argument. A nodal family may be used on a dense set even when the limiting detecting divisors are worse. The lemma gives no explicit equations for $E_m$.

## 3. Uniformity for marked classes of bounded norm

Start with a smooth quasi-projective parameter space for a polarized family and the primitive integral variation modulo torsion, twisted to weight zero. Fix a positive bound $K$ on the polarization norm of an integral Hodge class. By [Cattani, Deligne and Kaplan, Theorem 1.1](https://arxiv.org/pdf/alg-geom/9402009#page=2), the space of such marked classes is algebraic and finite over the base. The tautological section is flat there. Discard the zero section. Work with reduced irreducible components of this marked space. Rational input is handled by first clearing denominators.

For each component $B$, it suffices to find one $m$ and an algebraic family of detecting divisors whose image is Zariski dense in $B$. The lemma gives $B_m=B$. Conversely if detection holds pointwise on $B$, the countably many closed sets $B_m$ cover it, so some $B_m=B$ by irreducibility over the uncountable field $\mathbf C$. One can equivalently use the Baire theorem on a small ball in its smooth locus. Taking the maximum over finitely many components gives a common degree for that family and that norm bound, provided detection holds there. **No effective bound is obtained.** The chain of closed sets need not stabilize by Noetherianity alone. The [elliptic examples](elliptic-plateaus.md) warn against dropping dependence on the marked class.

The universal goal is therefore to prove dominance for each marked component, allowing a different degree for each. Points that are themselves components still require a construction. For positive-dimensional components, it is enough to find a smooth point of a genuine family inside $E_m$ where the differential to the smooth marked base is onto. A surjective map on ambient tangent spaces at a singular source does not certify dominance. A single isolated algebraic fiber does not suffice.

## 4. A concrete experiment and its stopping rule

On the coefficient-ten fourfold the [new calculation](moving-class.md) singles out the transported class $c$ inside a 136-dimensional space of algebraic classes at the central fiber. The three-parameter germ is a place to try constructing a family. The successful arithmetic test isolates the class to be realized. It does not construct its representative away from the center.

1. Use the [endpoint combination](jet-tests.md#5-recovering-a-previously-transported-class-at-the-endpoint) and the [degree-54 ideals](half-surface.md) to specify the required primitive character. Build a single candidate bundle or a moving support whose components can change. Keeping the individual orbit classes flat fails the computed first-order test.
2. For the bundle route compute the equivariant second endomorphism cohomology and the Chern character independently. Seven invariant dimensions with the specified character suffice by [the conditional criterion](moving-class.md#5-a-positive-construction-target-with-seven-obstruction-dimensions). More dimensions leave the test inconclusive. A nonzero ambient deformation obstruction along a required tangent rejects that candidate.
3. For the divisor route verify the actual restriction and the dimension of the image of the family in the marked base. Check smoothness before using tangent surjectivity. If the image is proper, identify the lost directions and change the construction.
4. Only a construction that still works when the known central cycle and special diagonal group are removed can address the universal existence step. A separate control should start with the polarized family and marked class alone. An argument that assumes a cycle, an algebraic bundle with the desired Chern character, or a dominant detecting component has already assumed the hard input.
