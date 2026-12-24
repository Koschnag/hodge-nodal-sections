# Changing the degree of a marked circuit and a cubic fourfold obstruction

**24 December 2026 · AI-assisted working note.** Base revision [fc79eec](https://github.com/Koschnag/hodge-nodal-sections/commit/fc79eec008957ca6120c61a0b869f2159112f775). This records a proof attempt with Claude Opus 5.5 and a subsequent check of the argument against the repository and the cited papers. The two results below have different hypotheses. In the family argument we use the proposed rationality and pairing results in [marked circuits](marked-circuits.md), which still require independent review.

**Model provenance.** The web session requested Opus 5.6 at extra-high effort and visibly switched to Opus 5.5. The mathematical answer used here came from Opus 5.5. Earlier Claude Code requests to Opus 5.6 and Sonnet 5.6 returned a cybersecurity warning on the algebraic geometry prompt. This appears to be a false positive. The web interface did not disclose the reason for the switch. [Anthropic's explanation](https://support.claude.com/en/articles/16049681-why-claude-switched-models-in-your-conversation-with-opus-models) describes possible misclassification of algebraic geometry.

## A point set cannot carry the same dependence at a higher degree

Let $X$ be smooth projective of dimension $2p$, $H$ very ample, $B_m=H^0(X,K_X\otimes H^{pm})$. Suppose $B_m$ is base-point free and the evaluations on a finite set $Z$ of distinct points form a minimal dependence. Then for **every** $m'>m$ the evaluations of $B_{m'}$ on $Z$ are independent.

Indeed $|Z|\ge2$ by base-point freeness, and the space of relations for $B_m$ is one-dimensional with generator $\ell$ having all entries nonzero. For any relation $\ell'$ at $m'$ and $b\in H^0(X,H^{p(m'-m)})$, the relation evaluated on products $ab$ for $a\in B_m$ gives
$$
(\ell'_x\circ b(x))_{x\in Z}=c(b)\ell .
$$
Here $b(x)$ acts by multiplication between the two fiber lines. For any $x\in Z$, choose $y\in Z\setminus\{x\}$ and $b$ vanishing at $y$ but nonzero at $x$. The $y$ entry forces $c(b)=0$, then the $x$ entry forces $\ell'_x=0$. This proves the assertion. It gives no monotonicity conclusion for the span of rows from *different* circuits.

## A fixed degree cannot cover all special cubic fourfolds

Use the smooth locus $T$ in the projective space of cubic equations in six variables. It carries the universal smooth cubic fourfold with $H=\mathcal O(1)$. For any $m$ in the uniform vanishing range of [first jets §1](jet-interpolation.md) and [marked circuits §1](marked-circuits.md), let $T_m$ consist of fibers with at least one nonzero marked score row at that degree. The row is a functional on the first-jet quotient, and the marked Hessians must be invertible. This condition permits arbitrary additional singularities.

The required uniform range exists by relative Serre vanishing, applied to the finitely many bundles in those sections (filter the exterior powers by relative differential forms). The adjoint space and the space of sections of $H^m$ are bundles by cohomology and base change. The relative symbol quotient can also be formed locally on a finite stratification by base change and constant rank for the map defining its denominator. On each stratum the ordered incidence of point sets of size at most $1+\dim B_m$, a nonzero relation, and a common section is locally closed. Minimal dependence is a rank condition with every coefficient nonzero. The nonzero row condition is open there, since evaluation on the quotient is algebraic. Chevalley's theorem gives constructibility of $T_m$.

By [marked circuits §§2–4](marked-circuits.md), a nonzero row would yield a nonzero rational primitive Hodge class. A very general cubic has none, by the description of the special locus in [Hassett, §§3–4](https://www.math.brown.edu/bhassett/papers/cubics/cubiclong.pdf) and the [rational Hodge theorem of Zucker](https://www.numdam.org/item/CM_1977__34_2_199_0.pdf). Thus $\overline{T_m}$ is proper, since a dense constructible subset contains a dense open. For any finite upper bound $M$, the union of these closures for eligible $m\le M$ is still proper.

The condition is invariant under projective coordinate changes. Its image in the coarse moduli space is constructible and has proper closure there as well. Indeed if it contained a dense open, the inverse image of that open under the surjective moduli map would be a nonempty open in $T$ contained in the original condition, by invariance. This contradicts properness. This argument uses a family of equations and avoids requiring a universal family on the coarse moduli space.

By [Hassett, Theorem 1.0.1](https://www.math.brown.edu/bhassett/papers/cubics/cubiclong.pdf#page=2), the special divisors $C_d$ for $d>6$, $d\equiv0,2\bmod 6$, form an infinite collection of distinct irreducible divisors. Only finitely many can be contained in a proper closed subset, since any such divisor would be an irreducible component. For all but finitely many admissible $d$, on a dense open in $C_d$ **every marked row in the eligible range up through $M$ vanishes**. There is nevertheless a nonzero primitive rational algebraic class on these cubics. By the construction through a support in [marked circuits §5](marked-circuits.md), subject to its hypotheses, the least eligible detecting degree is finite on each such fiber. Hence this minimum is unbounded even within the family of cubic fourfolds. The argument gives no effective lower bound in terms of $d$.

## Checks and limitations

The normalization in the Claude response was inverted. In [marked circuits §4](marked-circuits.md) the relation is $\langle\alpha,\gamma\rangle=(2\pi^2/\lambda) f_{\alpha,Z}(s)$ in dimension four, with $\lambda\ne0$. The kernel and rank arguments use only nonzero proportionality. Granting the cited marked results and the construction from supports, the common annihilator over all sufficiently large degrees is the orthogonal of the span of primitive algebraic classes. The exact unresolved step is that its intersection with the rational Hodge classes should be zero. In dimension four this is equivalent to the Hodge conjecture in middle degree.

A count of the possible Hodge conditions alone does not determine the dimensions or density of actual Hodge loci. No claim about uniform degrees for sextics is made here. The cubic obstruction concerns the marked test, and the degree change lemma only concerns a fixed set of points.
