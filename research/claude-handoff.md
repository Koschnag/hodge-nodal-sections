# Can one section detect a prescribed rational Hodge class?

**Research handoff · 24 December 2026 · Open problem.** Baseline [d200f86](https://github.com/Koschnag/hodge-nodal-sections/commit/d200f86c3543f82462bea79a8e5737f74cf43c70). The arguments in this repository are AI-assisted, unrefereed drafts. Independently check any lemma you use.

## Goal and logical dependencies

The [Clay problem](https://www.claymath.org/millennium/hodge-conjecture/) asks for algebraicity over the rationals in every codimension on every smooth complex projective variety. The proposed route is

1. Produce a common section with a nonzero marked pairing for each nonzero primitive rational middle Hodge class in every even dimension at least four.
2. Prove that this pairing forces nonzero restriction to the reduced divisor, allowing worse singularities off the marked points.
3. Pass to resolutions and use induction on codimension, orthogonality and the reduction to middle degree. Check the pencil base locus correction. Detecting one class can yield a different algebraic class pairing with it. The universal quantifier is essential.

Step 1 is open. Audit steps 2 and 3 against [marked circuits §§2–5](marked-circuits.md), [detection §1](detection-in-families.md), [Thomas, Theorem 1.1 and Proposition 2.1](https://arxiv.org/abs/math/0212216) and [Saito](https://arxiv.org/abs/0806.1461). Thomas uses nodal sections. Justify any extension to worse singularities separately.

## First proof attempt on arbitrary fourfolds

Take a smooth connected projective complex fourfold $X$, a very ample line bundle $H$ and $0\ne\alpha\in H^4(X,\mathbf Q)_{\rm prim}\cap H^{2,2}(X)$. Seek **some** $m$ satisfying the vanishing hypotheses of both [first jets §1](jet-interpolation.md) and [marked circuits §1](marked-circuits.md). Let $L=H^{\otimes m}$, $M=K_X\otimes L^{\otimes 2}$ and $B=H^0(X,M)$.

Find a finite set $Z$ of distinct points whose evaluations on $B$ are minimally dependent. Write $\ell_x\in M_x^\vee$ for the coefficients of their relation. Set

$$
W_Z=\{s\in H^0(X,L):j_x^1s=0\text{ for every }x\in Z\},
\qquad f_{\alpha,Z}(s)=\sum_{x\in Z}\ell_x P_\alpha(x,s).
$$

Use the symbol from [first jets §§2–3](jet-interpolation.md). The target is a **single** $s\in W_Z$ with every marked quadratic term nonsingular and $f_{\alpha,Z}(s)\ne0$. Proving each of these polynomials separately nonzero on the same $W_Z$ suffices by irreducibility. The marked criterion gives a sufficient test. Failure at one degree or on one configuration leaves other divisors available.

## Work in this order

1. Reconstruct the weaker witness in [first jets §7](jet-interpolation.md). Show exactly why its independent $s_i$ cannot simply be identified. Derive which functionals on the symbol quotient arise from common sections, including the Hessian condition. Compare with the global versus fiberwise issue in Green–Griffiths cited in [marked circuits §1](marked-circuits.md).
2. Try to prove that the common-section functionals, over all eligible degrees, separate the rational primitive Hodge classes. Equivalently, try to exclude a nonzero rational class annihilated by all of them. Identify the precise inference that uses the Betti rational structure. Test it on the very general sextic of [first jets §7](jet-interpolation.md), where the complex primitive $(2,2)$ space is large and the rational primitive Hodge space vanishes.
3. If the argument fails, isolate its earliest missing implication. Test a weaker lemma, find a counterexample to that implication, or prove a necessary condition that eliminates a specific construction. Compare with [long plateaus](elliptic-plateaus.md) before inferring anything from fixed-degree ranks. If step 1 of the overall route succeeds in dimension four, check the passage from $p=2$ to every $p$ separately.

## Controls and exclusions

* [Positive control](marked-search.md) on $(\mathbf P^1)^4$ has 20 marked points, rank 19 and a singular line. Reconstruct the pairing and explain the role of the unmarked locus.
* [Dwork control](collision-model.md) has 11,178 nodes and zero primitive image. Matching a local matrix can miss the class. The [Dwork search](next-run.md) is a separate special case.
* [Supplement B §1](../papers/simultaneous-equivalence.md) starts with algebraic cycles. A construction using a bundle with the desired Chern character, a known support or a dominant detecting family must first derive that input independently.

A useful result can be a checked lemma or an explicit obstruction. Record the hypotheses, proof, first unresolved inference and scope. Even a complete fourfold argument would leave higher dimensions open.
