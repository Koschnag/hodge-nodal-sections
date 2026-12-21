# Construction log and next search on the coefficient-ten sextic

**21 December 2026 · AI-assisted, unrefereed.** The earlier run started from [a0adf34](https://github.com/Koschnag/hodge-nodal-sections/commit/a0adf34eeaaef7d01799825be327b9cccb685448). The original allocation and the coefficient formulas are retained below for reproducibility.

## Current priority — supply the other node relations

[Nine-node construction](collision-model.md) · [Conditions at other intersections](collision-bounds.md) · [Target form](sextic-primitive.md) · [Nodal pole criterion](nodal-pole-bound.md) · [Universal problem](detection-in-families.md)

1. Start on the intersections of the 18 quadrics away from the 486 shared points. Separate the open transverse double loci, higher intersections and nontransverse strata. For each, determine which degree-36 first variations give positive-dimensional critical loci on the stratum. A motion with just the nine prescribed branches over every shared point would still need 37,614 further active nodes if all nine contribute. The flat-limit bounds also apply without these particular coefficients.
2. On the candidate critical loci test the degree-56 base condition for the nine-branch model and the rank-1,944 first-derivative condition for the two plane vectors. The latter requires Hessian determinant order at least four in the parameter with $s=t^4$. At a transverse double crossing with variation of order two, a Morse critical point on the intersection can reach that order. Compute its signed contribution with one common global variation. Retain the kernel of the jet conditions when choosing the variation.
3. For an alternative with all additional branches limiting to the shared points, compute a flat limit and its local maximal-ideal powers first. Some fourteenth power must survive. Also check the cubic order bounds. Large numbers of nodes alone do not suffice.
4. Require the full degree-72 relation and a nonzero primitive image. For non-nodal candidates use a rational primitive on the complement or another independent cycle argument. These tests are specific to a marked family. The universal problem still requires a construction from arbitrary rational Hodge data.

## Earlier priority — find the missing node relations

[Specialization and node count](coupled-nodes.md) · [Seventh-order lift and obstruction](coupled-lift.md) · [Target form](sextic-primitive.md) · [Nodal pole criterion](nodal-pole-bound.md) · [Universal problem](detection-in-families.md)

1. Retain the 6,804 exclusive nodes of the degree-36 product on the mixed curve. Moving the old sites alone has a zero-image control. For a nodal nearby section the additional sites must number at least 26,847. Test their degree-57 base locus before solving for the full polynomial primitive.
2. Start at the 486 shared torus nodes and the loci where the components fail to meet transversely. In local coordinates expand the product of the two nodal branches and the moving sextic. Seek simultaneous smoothings whose weighted evaluation matrices can reproduce the missing blocks of ranks at least 19 and 20. Require the total contribution to have rank at least 231. Ordinary transverse double crossings with Morse first variation alone fail this test.
3. Allow the degree-36 coefficients to vary and keep the kernel of choices. The fixed-line obstruction concerns a narrower ansatz. Require an exact generic-fiber calculation of the image, for example by the nodal evaluation formula or the [degree-104 test](nodal-pole-bound.md#3-one-homogeneous-linear-system-on-a-hypersurface). If the nearby divisor is non-nodal, these node counts do not apply. A rational primitive verified directly is still sufficient.
4. A success here would concern the full marked line on one curve. The task for a general proof is to produce a suitable support from rational Hodge data on arbitrary smooth projective varieties.

## Independent route — break the symmetry on the double contacts

[Separate and joint tests](contact-orbits.md) · [Exact velocities and obstruction](plane-motion.md) · [First-order construction](plane-transfers.md) · [Local lifts and global linear system](line-jets.md) · [Fermat generalization](fermat-transfers.md) · [Independent bundle approach](curvature-test.md#6-testing-a-nonsplit-extension-before-applying-the-criterion)

1. With the specified first velocities and nonzero speed, the two 729-contact orbits admit separate local lifts. A common solution cannot be invariant under any index-three subgroup or normal index-nine subgroup of $\Gamma$. Try the commutator subgroup of order 27. The 27 character images are already available from the exact checker. Seek two simultaneous assignments of $S=0$ or $T=0$ to their 27 cosets, pruning by speed and using translation on the first orbit only. A second option is to test nonnormal subgroups of index nine. Reconsider the span of first velocities if these searches fail.
2. On surviving solutions check the other double contacts and the triple interpolation condition where the leading smoothing is nonzero. Keep the kernel of the first-order system. With $H=6iU+18M$ and $G=U-9iM$ in $F_{3i+s}=F_*+sH+s^2G-s^3M$ in the notation of the original curve, solve the simultaneous second-order equations for the projection to the first triple. Local second-order solutions need not glue.
3. Success would still require other cuts, a Chow form and higher orders at fixed degree. Keep ramified arcs with zero initial base speed separate. A genuine arc with nonconstant base map and the specified central class would give the family witness in [Supplement U](../papers/total-space.md).
4. Independently, seek an extension with the required second Chern character and enough rank in the two Yoneda product maps of the bundle test. The general existence problem for arbitrary rational Hodge data still requires a source of algebraic representatives beyond these special fibers.

## Earlier priority — find a multisection with nonzero pairing

[Genus-two reduction, §7](genus-two-pencil.md#7-a-remaining-test-on-the-generic-product) · [Explicit bundle and failed deformations](marked-bundle.md) · [Curvature criterion](curvature-test.md) · [Universal problem](detection-in-families.md)

1. On the original curve of sextics work over $K=\mathbf C(u)(T,\rho)$ with $T'=(k\rho-T)/\rho^2$. Seek a closed point of the product of the two affine genus-two curves. First require both projections to be nonrational. For the abscissae $z,w$, test the three-sign square condition over the field generated by $T,T',z,w$ over the extended constants. Begin with degree two and ramification over $k^2=4TT'$. Keep conjugate contributions together when taking traces.
2. For a surviving point compute the closure of the complete multisection. Use the specialization in [Supplement U](../papers/total-space.md) and the pairing with the 405-plane cycle. Include multiplicities and all branches. A nonzero value would give algebraicity on this one-parameter family. A zero value eliminates only the particular candidate. The split scalar graphs illustrate cancellation.
3. On the three-parameter germ try extensions that allow mixing. For $0\to P\to E\to Q\to0$, first check both $\operatorname{Ext}^1(Q,P)$ for the extension and $\operatorname{Ext}^1(P,Q)$ for the quotient obstruction. When both are nonzero, compute the obstruction map on the three marked directions. A candidate with the required character and at most eight invariant obstruction dimensions would suffice by the proposed curvature argument. The explicit rank-four candidate fails, as does its induced equivariant sum.
4. For the general rational Hodge conjecture, seek a construction from the rational class itself. Test it on a second marked component with no prescribed support. A variational test starting from a holomorphic bundle cannot supply one at an isolated marked point. The existence statement for divisors on arbitrary polarized varieties remains the central unresolved step.

## Earlier priority — realize the moving combination

[Family criterion and scope](detection-in-families.md) · [Orbit calculation and bundle criterion](moving-class.md) · [Reproduction](../checks/moving_class.py)

1. Work with the transported class on the three-parameter germ. Equation changes along $(1+t,t,0)$ eliminate every other line in the known 136-dimensional orbit span as a possible flat Hodge line. Keep the distinction between the transported class and its invariant projection.
2. Seek a single object representing the combination, for example through extensions of the explicit ideal presentations. Verify its Chern character before computing the invariant obstruction space. Test the seven-dimensional sufficient condition and, if it fails, compute actual obstructions before excluding the object. A direct sum retaining any independently obstructed summand cannot work.
3. For an independent route seek a family of divisors on which restriction of the marked class stays nonzero. Verify that its image is dense in the marked component. A smooth source with surjective differential at a smooth base point would suffice. Use the same test on a different family with the central algebraic cycle withheld.
4. The universal problem requires a proof of existence for arbitrary marked components, including isolated ones. Neither a fixed degree cutoff independent of the class nor a proof restricted to smooth sextics suffices.

## Earlier priority — find cycles beyond finite pullbacks

[Degree-54 construction](half-surface.md) · [Transfer formulas](cover-defect.md) · [Period criterion](surface-bundle.md)

The half-class problem on the original support now has an explicit answer. The degree-42 half is ineffective, its first hyperplane twist has equations and twelve translates recover the primitive invariant generator. On an admissible finite pullback of a nodal section every divisor class modulo the hyperplane comes from downstairs. Changing the covering forms preserves this limitation even for initial defect greater than one.

1. For a proposed nodal complete intersection, reject weighted point data if the two evaluation blocks shifted by one do not have full joint rank. As a second test, require a positive increment in the additional period columns at the original degree for the desired direction.
2. Seek supports outside the pullback construction. Start with a pair of different auxiliary sections of the same fourfold. Test independence of their projected period vectors, then seek a deformation preserving one target linear combination. A divisor on a support may still have zero primitive image.
3. For an inverse test, hide the known support and use only the ambient equation and the rational period vector. Require the procedure to recover a support and certify its image on a second example. The existence of such supports for arbitrary rational Hodge data remains open.

## Earlier priority — extend the explicit surface construction

[Sign ideals](split-surface.md) · [Direct projection](surface-pairings.md) · [Bundle and period criterion](surface-bundle.md)

1. The degree-84 sign surfaces give opposite primitive classes. The direct plane calculation gives square 456 without the earlier residue formula. The twelve translates of one sign give an explicit integral cycle with primitive part twice the invariant generator. Seek a direct ideal or integral combination with primitive part the generator itself. The integral link lift gives existence by a different argument.
2. On the resolved threefold compare the two sign surfaces at the exceptional quadrics. Test which divisorial sheaves admit a square root after adding ambient and exceptional terms. A solution must track the integral classes in the Picard group and their actual sections.
3. For other hypersurfaces try the projected nodal criterion before attempting bundle resolutions. Search for auxiliary sections whose node evaluations survive the Jacobian relations. For six-line double covers, derive further splitting curves by pairing branch factors and test their fields of definition.
4. The rank-four bundle here is obtained from a specific ideal. Producing the ideal or bundle from general Hodge data remains the central open problem. The twenty-five three-term complete intersection patterns remain a separate restricted search.

## Earlier search for an initial algebraic cycle from Hodge data

[Invariant integral classes](invariant-lattice.md) · [High-degree smoothing](high-degree-smoothing.md) · [Remaining triples](averaged-triples.md)

1. Audit the full-circle factor and the square 456 independently of the finite plane search. A concrete target is an integral divisor on the blowup with ruling difference one at a torus node. The argument supplies existence and leaves its equations open.
2. Seek a low-degree representative of the primitive generator. The construction gives degree $6n$ for every sufficiently large $n$. An explicit locally free presentation or a direct geometry on the nodal section could reduce this bound.
3. For the average retain 25 triple types. To test weights of height seven start with $223+223+223$ and $223+333+333$. First test the rank of the images of the 120 monomials, then the full Gram and moment conditions. The arithmetic restrictions use Supplement T.
4. For a general rational Hodge class, the smoothing argument needs an initial algebraic cycle. Try to produce a bundle or a support from the class without a pre-existing cycle. Test any proposal on a class outside the supplied complete intersection span. The existence of such a construction is open.

## Earlier search for cycles contributing to the invariant direction

[Three terms excluded for the full class](nodal-separator.md) · [Arithmetic search and descent](ci-descent.md)

1. The full class is separated from both three-term cases. For a longer sum evaluate the separator on every term. At least one must give a nonzero result. A family consisting entirely of the adapted cubic splittings in the previous search misses the full target at every length.
2. For the diagonal average the 27 three-term patterns remain open. On the fixed fourfold record the trace against $M^2$ of each candidate determinant. At least one summand must contribute. For an actual three-cubic space check the invariant scalar and diagonal stabilizer tests under the hypotheses of the descent note. Always verify all coefficients of the original equation and the full moment table separately.
3. For each degree type use the finite image of the period map to eliminate the splitting coefficients, starting with restricted charts of small size. Test the method on conjugate pairs from family U before trying classes outside the moving span. Avoid descent of a normalized de Rham line without checking its Betti scale.
4. Work toward algebraic supports beyond projective complete intersections. The finite-image argument fixes the variety and degree types. It provides no general spanning theorem and no existence proof for a first support from an arbitrary rational Hodge class.

## Earlier plan to test the common hyperplane

[Three-summand constraints](three-summands.md) · [Positive controls and literature comparison](sum-recovery.md)

1. For the full nodal class, test $F-a(q\ell)^2$ with $a\ne0$ and $\ell$ linear. Both surviving patterns require at least two decompositions with five cubics, possibly at different values of $a$ for the same hyperplane. Each singular scheme must contain a complete intersection of length 243 disjoint from $V(q\ell)$. A bound on the number of distinct singular points would miss nonreduced candidates. First test the rank of the Jacobian quotient in degrees at or above ten, where a five-cubic point scheme already has constant Hilbert function.
2. For the average impose the 120 extra monomial annihilators in degree six on the 27 remaining patterns. Recover and verify the full period functional for any candidate. The two Dwork reconstructions by translated nodal classes have a different set of allowed summands.
3. Extend the Fermat tensor test to unknown pairings and compare with the deformation of the cubic generators when the product term is turned on. A failure to deform a chosen representation leaves other cycles open.
4. For the general rational Hodge conjecture the central missing step remains the production of supports without a supplied algebraic orbit. Keep the two positive tests as controls for recovery and distinguish them from an existence proof.

## Earlier plan for sums of classes and the next inverse test

[Period-square criterion](period-square.md) · [Canonical obstruction quotient](reduced-obstruction.md) · [Examples](obstruction-examples.md)

1. Audit the degree-balance argument for the period ideal, especially middle-degree generators and specialization of scheme cycles. Check whether a stronger result already appears in work on reconstruction of complete intersections.
2. On the coefficient-ten fourfold the middle ranks 300 and 306 each exceed twice the single complete-intersection maximum 141. Test necessary conditions for three summands using the lower moment matrices and the equations for each candidate summand. An exclusion of three summands would still leave arbitrary sums and non-complete-intersection cycles open.
3. For an input with no supplied support, search for a finite set and section satisfying the reduced obstruction pairing. Require the candidate to reproduce the target functional, including directions outside the image of infinitesimal variation. The two sixteen-point examples show why equality of class lines does not imply equality of liftability.
4. Distinguish formal inversion at a known flag from global construction of a first flag. Investigate ramified lifts before discarding a candidate on a failed first-order motion. Maintain the positive nineteen-dimensional test and the distinct two-dimensional example as controls.

## Earlier plan for first-order obstructions

[Two Koszul calculations](marked-motion.md) · [Rank growth in a family](elliptic-plateaus.md) · [Explicit mixed directions](elliptic-symbols.md)

The rank-four calculation recovers two directions outside the earlier lift using graph symmetries. The rank-growth argument rules out using an arbitrarily long run of constant ranks as a uniform stopping rule. A working search needs information specific to the rational class or the base point.

1. Audit the factorization in §2 of the motion log. For a fixed circuit compute the subspace of the dual value cokernel spanned by the weighted last terms of the shorter Koszul sequences. Compare it with the image of the obstruction map on deformations of the polarized pair. A motion obstruction alone need not supply a nonzero score.
2. On the elliptic grid this cokernel has dimension ten, while the two base directions contribute an image of dimension one. Derive a criterion for the shorter sequence to separate the obstruction image. The joint 64-point equation in §5 has two independent obstructions. Search for such a system with no prescribed graph equation.
3. For a general primitive rational class compare the tangent space to its Hodge locus with the image of a marked incidence. The proved implication goes from an existing moving configuration to a constraint on its functional. A converse would require producing the configuration and controlling higher-order lifting. Account for directions invisible to infinitesimal variation, including rigid varieties.
4. Seek bounds depending on the input class. The degree bound in the elliptic family comes from a morphism between weight-one structures. No analogue for an arbitrary higher-weight class is established.

## Earlier plan for finding enough marked configurations

Start with [the relative pairing and fixed-degree rank](marked-circuits.md) and [the reproducible search](marked-search.md). No formal submission is planned. The general existence step remains open.

1. Audit the relative cup product and its comparison with local periods under changes of node coordinates, especially for divisors with multiple components. Independently compare the underlying interpolation construction with Green and Griffiths, §4.4.2.
2. The elliptic pullback in §4 already has a **proper nonzero rational Hodge subspace** inside its complex primitive $(p,p)$ space. For the next test require a direction outside the pullback from a known example. Hide all support equations. Compute the quotient algebraically at a degree satisfying the vanishings and search for nonzero minors of the rows in §6. Use the independent Hodge data only for evaluation. Products of projective lines already pass but have no transcendental $(p,p)$ complement.
3. Investigate how to bound the rank from below using rational Betti data. At fixed degree, moving the points in an irreducible family cannot supply a second independent row. Prove a new component exists or find a way to increase the rank with degree. The desired bound is the rational Hodge rank, which need not equal the dimension of the complex quotient. A plateau in computed ranks supplies no upper bound.
4. Keep a negative control where minimal dependence forces a degenerate Hessian, and the very general sextic where the primitive rational Hodge space vanishes. Do not treat a nonzero multi-section witness as a successful construction.

## Previous plan for globally nodal sections

Work from [the first-jet calculation](jet-interpolation.md) and [its controls](jet-tests.md). The coefficient-ten search below is retained as a test case.

1. Audit the polynomial class in §2 against the Dolbeault construction in §3. Independently check the mixed Hodge filtration index $p+1$, the normal circle used twice and the local correction before applying Stokes in §5. Verify the argument on a non-hypersurface example.
2. For $X,H,m$ fixed, write $B=H^0(K_X L^p)$ and take the first-jet incidence subspaces $R_x$. Study point sets $Z$ of size at most $1+\dim B$ with minimally dependent evaluations, testing the Hessians and the residual base locus on $W_Z=\bigcap R_x$. A nonzero restriction of $f_{\alpha,Z}$ to this space gives a candidate. The nodal open set must also be nonempty.
3. For the existence proof, identify precisely where rational Betti periods enter. Arbitrary complex classes already fail the proposed common-section conclusion on a very general sextic fourfold. A proof using only nonzero complex linear functionals would encounter that counterexample. In particular a finite interpolation witness with several different sections does not suffice.
4. Test approaches on a rational Hodge class without supplying its support to the reconstruction. Include a control where the full class has a low-degree annihilator but a group projection has none. A positive detection tests a pairing. It does not by itself identify a preassigned class with a supported cycle.

## Earlier positive construction on the special sextic

The [nodal quadric argument](../papers/nodal-quadric.pdf) is a proposed solution to the **invariant line problem at coefficient ten**. Its [source](../papers/nodal-quadric.tex) is standalone. The algebraic cycle is defined through the resolution of the section. Independent verification is the priority. A proof for this line alone would leave the full Hodge conjecture open.

```sh
python3 -B checks/nodal_quadric.py
python3 -B checks/nodal_rank.py
python3 -B checks/hodge_inverse.py
python3 -B checks/orbit_euler.py
OPENBLAS_NUM_THREADS=1 python3 -B checks/replay.py --archive --dihedral --catalog
```

### Results to cross-check before widening the search

[AJ](../papers/nodal-rank.md) gives the period test and compares it with a prior restriction formula. [AL](../papers/nodal-blowup.md) gives a separate proof of injectivity into the higher-degree hypersurface, with no invariant projector. Check the proposed relation $6\sigma_X^2-2\sigma_Q^2=4\sum_s\Delta_s^2$ from the local rulings and compare the square before averaging with the square after averaging.

[AK](../papers/weighted-quadrics.md) explains why changing weights within the three paired monomials cannot produce a different positive Dwork parameter. To pursue the invariant line at a new parameter, first select a candidate where there is evidence of a rational invariant Hodge class. For a general smooth quadric, compute the nodes, the rank of the degree-eight matrix and the extra column $M^2/\lambda$. Require a transverse, ordinary double point check and a characteristic-zero certificate for any positive candidate. The fixed-section deformations in AK provide positive controls outside the pencil.

### Independent review and next construction

1. Recompute the three node strata, the local coordinate volume factors and the multiplier $dF=\lambda dq$. The torus value is $14$. Recompute the $432$ by $1287$ evaluation rank in a second implementation. The degree-twelve test column uses $M^2/\lambda$. Losing this denominator changes the homogeneity.
2. Review the conormal computation of the defect, the map from link homology to complement tubes and the proof that degree-eight evaluations give **all** relations. Check the boundary of each cap, its multiplicity and the passage from a class in a neighborhood of the quadric to one supported on its intersection with the fourfold. Even with the injectivity result of AL, the invariant projection needs a separate test.
3. Compute the divisor of §6 independently via the Picard group of the resolution. Seek explicit equations by considering the map to the product ratios $[p_1:p_2:p_3]$ on the line $p_1+p_2+p_3=0$. On a general fiber the torus coordinates $z_i=x_i^6/p_i^3$ satisfy $\sum_i p_i^3(z_i+1/z_i)=10p_1p_2p_3$. A usable curve must spread over that line. Check that the strict transform has unequal ruling degrees at a given torus node, including contributions from the boundary. This test follows from §6 and avoids recomputing a new period.
4. Distinguish the class normalized using the caps, the divisor in (3) and an ample twist of a multiple of that divisor. The square 456 refers to the first normalization. Check the cup product constant independently. Seek the smallest integral ruling difference and degree, keeping all integral lattice claims separate from rational existence.
5. The general problem requires a construction producing a suitable section from an arbitrary rational Hodge class, or another valid universal argument. Review [B](../papers/simultaneous-equivalence.md) before attempting to generalize this example. No general reduction to this fourfold is known here.

## Earlier searches

[AA](../papers/dihedral-exclusion.md) and [AE](../papers/block-rotation.md) give two separate exclusions for the span of six cubics on the target. [AB](../papers/split-minimum.md), [AC](../papers/split-incidence.md) and [AD](../papers/split-catalog.md) treat reduced plane unions on an auxiliary fiber. The sufficient bundle condition in [AF](../papers/equivariant-bundle.md) led to [AG](../papers/extension-bounds.md) and then [AH](../papers/orbit-bound.md). The last calculation excludes all fourteen signed plane types in the specified equivariant filtration problem. The original targets, equations and search schedule are retained below as historical context.

## What counts as a win

Work over $\mathbf C$ on $X_{10}\subset\mathbf P^5$ with
$$
F_{10}=\sum_{j=0}^5 X_j^6-10\prod_{j=0}^5 X_j .
$$
**First choice.** Produce six cubic forms over an explicit number field with
$$
F_{10}=g_1h_1+g_2h_2+g_3h_3 . \tag{1}
$$
This has a short independent verification. The six cubics cannot vanish at a common projective point because that point would be singular on $X_{10}$. They form a regular sequence. Thus $V(g_1,g_2,g_3)$ is a complete intersection surface of degree 27 on $X_{10}$, counted with its scheme multiplicities. By [J](../papers/fermat-five.md) its intersection signal $D_5=2\deg(S_5\cdot T)-9\deg S$ is odd and its invariant primitive projection is nonzero. Verify that implication separately from the coefficient identity. See [M](../papers/four-symmetry.md) for the equivalent Gram formulation.

**Other acceptable win.** An algebraic cycle with nonzero projected class, proved directly or by transport as below. The full Hodge conjecture still requires a general argument. [B, §2](../papers/simultaneous-equivalence.md) records the quantifier over all varieties. Do not start that argument by assuming an algebraic representative.

## Why these two approaches

* The three-parameter construction in [W](../papers/three-parameters.md) identifies a local Hodge locus in the draft. It does not construct an algebraic surface. The line approach has zero total contribution by [Y](../papers/line-exclusion.md). [Z](../papers/conic-exclusion.md) settles the marked conic component and its translates. Other conics remain possible. Repeating those searches is low priority.
* The archived direct search below used a five-cycle on five coordinates and an even reflection. [M](../papers/four-symmetry.md) excludes a larger four-coordinate permutation symmetry. [Q](../papers/cubic-reduction.md) excludes a specific kind of integral reduction. AA gives the separate dihedral obstruction. AE excludes stability under rotation of a triple by a primitive cube root.
* [Zheng, Theorem C and Example 1.1](https://hexagonmath.org/pdf/2612.04681v1#page=3) distinguishes very general parameters from the volume class on every smooth sextic. The latter is a tensor on the fifth power. It does not supply our surface at $\psi=5/3$.
* [Bae, Kool and Park, Corollaries 4.28 and 5.14](https://arxiv.org/pdf/2208.09474#page=89) offer a second route through a semiregular complete intersection on the split fiber. This has a precise additional condition on the **whole** class. The split rank check below matters for choosing the right input.

## Original four-hour allocation

These were the proposed time limits. The determinant method in AA supersedes the rank-by-rank schedule. Stop early for a verified positive identity. Preserve each exact input and the last completed calculation before switching.

| Elapsed time | Work | Evidence to keep |
| --- | --- | --- |
| 0–15 min | Rebuild the 62 equations, run controls, assign a construction pass and a separate verification pass. | Revision, tool versions, emitted JSON digest and exact control results. |
| 15–65 min | Use the distinguished partition below. Start with the rank-three branch, then the proportional rank-four branch. Eliminate linear unknowns exactly. | Pivot minors, saturation conditions, residual equations, and any exceptional branches. |
| 65–135 min | Handle independent quadratics for the distinguished partition. Start the mixed partition from the same formulas. | Coefficients in explicit fields, branch ledger and exact substitutions. |
| 135–185 min | Finish promising branches. Try finite fields to choose pivots and find candidate seeds. Lift surviving seeds only when all residual equations are tracked. | A candidate over a number field or precise surviving equations. Record each nonzero denominator. |
| 185–220 min | If no viable direct candidate remains, run the split-fiber test below on a bounded list of new mixed complete intersections. If a candidate exists, use this time for exact reconstruction. | Either a geometric candidate with its first-order test or the first failing coefficient on each proposed construction. |
| 220–240 min | Independent replay in original coordinates, proof audit and a restart packet. | Exact witness or a scoped negative result, open branches, next command and resource use. |

After three attempts on the same branch without a new verified equation, a smaller unresolved system or a candidate, move to the next branch. If a branch hits a resource limit, save it as unresolved. A negative result for the whole chart requires every rank stratum, including zero pivots, to be covered in characteristic zero.

## Reproduce the original inputs

From the repository root, with the Python dependencies installed, run

```sh
python3 -B checks/gram_witness.py
python3 -B checks/dihedral_start.py
python3 -B checks/split_planes.py
python3 -B checks/split_preflight.py
python3 -B checks/dihedral_start.py --emit > dihedral.json
```

The [generator](../checks/dihedral_start.py) writes all 62 rows. Each entry `[m,x,y]` contributes $mxy$ to the left side of its row. Exponents are in the declared coordinate order. The generator expands the Fourier substitution independently in the fifth cyclotomic ring at all 462 sextic positions. It also tests the left-hand products on the Fermat control. The finite computations are preliminary checks. AA now excludes solutions in this chart.

## Archived dihedral construction in two branches

### The symmetry and the target

Let $\zeta$ be a primitive fifth root of unity. Set
$$
X_j=r+\sum_{a=1}^4\zeta^{ja}y_a\quad (j=0,\ldots,4),\qquad X_5=v.
$$
The reflection $\rho$ interchanges $y_1,y_4$ and $y_2,y_3$. Weight is the sum of the $y$ indices with multiplicity modulo five. Call total degree in the four $y$ variables the moving degree. Try
$$
F_{10}=AB+C\,\rho(C)+D\,\rho(D) .\tag{2}
$$
Here $A,B$ are reflection-invariant weight-zero cubics, and $C,D$ have weights one and two. AA proves that this chart covers every stable span for the specified group. Other symmetry groups remain open.

The four input spaces have dimensions $10,10,11,11$. The target has $7,0,10,8,15,12,10$ equations in moving degrees zero through six. Indeed the sixth powers select weight zero, and the product of the first five coordinates is the determinant of the circulant with entries $w_{i-j\bmod5}$ for $w=(r,y_1,y_2,y_3,y_4)$. Only one row per reflection orbit is needed. A positive control at coefficient zero comes from $U_j$, the weight-$j$ part of $(r+\sum y_a)^3$. Take $A,B=v^3\pm\sqrt{-5}U_0$ and $C,D=\sqrt{10}U_1,\sqrt{10}U_2$.

### Why ten partitions reduce to two

On $y=0$ the two binary factors $A_0,B_0$ can be made monic in $v$ by reciprocal scaling. Their product is
$$
v^6-10vr^5+5r^6 .
$$
For $b=(5+\sqrt5)/2$ put
$$
a_b(v,r)=v^3+(5-2b)v^2r+bvr^2-br^3 .
$$
The distinguished partition is $a_b a_{5-b}$. For the mixed branch choose a root $\alpha$ of $a_b(t,1)$ and a root $\beta$ of $a_{5-b}(t,1)$. Exchange the linear factors $v-\alpha r$ and $v-\beta r$ by exact division. Retain the field equations for these roots.

Here is the orbit argument. The sextic in $t$ is Eisenstein at 5 and has discriminant $2979200000$. Its Galois group is transitive and preserves the unordered pair of triples by the displayed factorization. At 31 the squarefree factorization has degrees $1,1,1,3$, verified by the generator. The Frobenius cycle type gives a three-cycle on one triple fixing the other pointwise. Transitivity supplies a conjugate three-cycle on the opposite triple. They act transitively on the nine ways to exchange one root from each triple. Equations (2) in Fourier coordinates have rational coefficients, including the reflection. Exchanging $A,B$ is harmless. Hence the existence question over the algebraic closure has two branches. For a finite certificate, solutions of an algebraic system over a number field can be sought over its algebraic closure.

### Linear elimination before the nonlinear search

Write $C=q_1(r,v)y_1+\cdots$ and $D=q_2(r,v)y_2+\cdots$, where $q_i$ are binary quadratics. On binary forms use coefficients in ascending powers of $v$.

1. **Moving degree two.** For each of $y_1y_4,y_2y_3$ solve
   $$
   A_0 B_{2,j}+B_0 A_{2,j}=H_2-q_j^2,\qquad H_2=150r^4+50vr^3.
   $$
   Here $A_{2,j},B_{2,j}$ are linear in $r,v$. The four columns $rA_0,vA_0,rB_0,vB_0$ are independent by coprimality. With $\ell$ their one-dimensional annihilator, require $\ell(q_j^2)=\ell(H_2)$. This level is nonzero. Eliminate eight variables, keeping the two scalar equations.
2. **Moving degree three.** For each of the two reflection orbits the linear columns, up to order, are
   $$
   A_0,\ B_0,\ rq_1,\ vq_1,\ rq_2,\ vq_2
   $$
   with the same right side $H_3=300r^3-50vr^2$. The two six-variable sets are disjoint. Call the column rank $s$. Independent $q_1,q_2$ give $s=4$. If they are coprime their linear multiples fill the binary cubics. With a common linear factor their multiples span the three-dimensional space divisible by that factor, and at least one of $A_0,B_0$ is outside it. Proportional quadratics require $q_2=\pm q_1$ by step 1. Independent sign changes of $C,D$ allow $q_2=q_1$.
3. **Exceptional case first.** A consistent rank drop forces $s=3$, because $A_0,B_0,H_3$ are independent. If $L$ annihilates these three cubics, solve $L(rq)=L(vq)=0$ for the single projective direction $q$. Scale using step 1. The generator checks the required nonvanishings at the split prime 839 on **all ten** partitions. All six roots reduce distinctly, so the nonzero minors and the two nonzero quadratic evaluations persist in characteristic zero. For the distinguished rank-three branch start directly with
   $$
   q_1=q_2=\sqrt{76/34385}\,(325r^2-110rv+134v^2).
   $$
   The checker uses $L=(-2,-12,-5,25)$ and $\ell=(9,11,1,-5,25)$ and verifies the direction and scale exactly. In degree three retain six free coefficients in this case, or four when $s=4$.
4. **Moving degree four.** The eight remaining coefficients of the pure $y$ cubics of $C,D$ appear linearly. On five monomial orbits the numbers of columns are $1,1,2,2,2$ in some order. A two-column orbit uses $q_1,q_2$, up to factors one or two. The rank is eight when they are independent and five when proportional. Keep every compatibility equation. In the independent case choose charts for the nonzero two-row minors. In the proportional case retain three free coefficients.
5. **Moving degrees five and six.** Impose all 22 equations and back-substitute into every earlier row. Before the remaining compatibility tests the independent case has at most $4+4=8$ free parameters. The proportional rank-four case has at most $2+4+3=9$. The exceptional rank-three case has at most $0+6+3=9$. These counts describe the search space, without asserting that any solution exists. Use exact arithmetic in Singular, Sage or equivalent software. For each chart keep both the inverted minors and the rank-drop cases. A finite-field point or a floating-point residual is a lead. It cannot certify (1).

### Independent acceptance test

Undo the Fourier transform with $r=\sum_{j=0}^4X_j/5$ and $y_a=\sum_{j=0}^4\zeta^{-ja}X_j/5$. Use one number field for every coefficient. Save a JSON object with exactly two keys.

* `modulus` is the monic irreducible polynomial in ascending powers of the field generator, for example `[1,0,1]` for $\mathbf Q(i)$.
* `cubics` is a list of six sparse objects in order $g_1,h_1,g_2,h_2,g_3,h_3$. A key such as `"210000"` denotes $X_0^2 X_1$. Its value is a nonempty list of rational coefficients in ascending powers, with length at most the field degree. Use integers or quoted fractions.

Run `python3 -B checks/gram_witness.py candidate.json`. The [checker](../checks/gram_witness.py) multiplies the original forms in the number field and checks all 462 positions at coefficient ten, independently of symmetry. Running it with no file checks a Fermat example, the missing product at ten and a perturbed coefficient. A second pass should verify smoothness, the complete-intersection argument, the odd-degree detector and the input interpretation. Do not execute code supplied inside a candidate.

## Backup route through the split fiber

Use [R](../papers/horizontal.md) with $F_u=\sum X_j^6+(u^2-1)U-(u^3+9u)M$, $u_*=3i$ and endpoint $1$. Write $c_*=[\widetilde Z]-(405/6)h^2$ for the primitive component of the graph sum in [S](../papers/split-transport.md). The following preliminary tests narrow the search.

* [The split calculation](../checks/split_preflight.py) independently evaluates the tangent rank at $3i$. Starting with the 31 middle values checked by S up to scale, apply the ternary Jacobian relations to 148 invariant exponents in degree twelve. The matrix of $L(X^eX^f)$ on degree-six monomials has rank **423** both before and after restricting to the 426 basis terms. In particular this is a computation on the correct fiber.
* For a complete intersection $S=V(a_1,a_2,a_3)$ with $F_{u_*}=\sum a_j b_j$ and $1\le d_j=\deg a_j\le5$, all six forms are regular by smoothness. The tangent rank of $[S]$ is at most the degree-six dimension of the quotient by the six forms. Indeed each variation in their degree-six ideal comes by varying the factors and keeps the class Hodge to first order. The quotient dimension is the coefficient of $t^6$ in $\prod_j(1+\cdots+t^{d_j-1})(1+\cdots+t^{5-d_j})$, at most **141**. Since the ambient class contributes zero to the period form, such a surface cannot have class $\lambda c_*+a h^2$ with $\lambda\ne0$. Seek a mixed class, with additional primitive components.
* There is a second warning about dividing the graph sum. Two planes on the characteristic-five Fermat fiber meet the reduction of $\widetilde Z$ with intersection numbers 63 and 66. The matrices and multiplicity counts are in the checker. For any **integral algebraic cycle** of class $\lambda c_*+a h^2$ on the split fiber, spread out and specialize as in J. The ambient contributions on the two planes agree, hence $3\lambda$ is integral. AB realizes the limiting denominator three. In particular $c_*/27$ cannot be repaired by any ambient correction. For the unscaled class $\gamma=[\widetilde Z]$, [Bae–Kool–Park, Theorem 4.6](https://arxiv.org/pdf/2208.09474#page=8) gives reduced dimension $n-\gamma^2/2+\rho_\gamma/2=n-22752$ with $n=\chi(F)$ for their pairs. The square is 45927. A nonnegative value would still require an actual object and a proof of semiregularity or nonzero reduced virtual cycle.

**Task for this route.** Take new complete intersections on the split fiber outside the reduced plane unions excluded in AC and AD. Verify the three equations and the decomposition of $F_{u_*}$. Test
$$
6iU+18M\ \in\ (a_1,b_1,a_2,b_2,a_3,b_3)_6 .
$$
This is the derivative of the family at $3i$ and the linear test for deforming the factorization. Next require $\langle[S],c_*\rangle\ne0$ using intersections or the [residue formula of Villaflor Loyola, Theorem 1.1](https://arxiv.org/pdf/1812.03964#page=1). For a survivor prove that its **entire** class extends to a rational Betti horizontal section of type $(2,2)$ on the smooth base, or on a connected finite étale cover containing points above both endpoints. Use an exact Gauss–Manin invariant subspace calculation or a checked algebraic solution. Finitely many Taylor coefficients alone do not prove this.

A complete intersection on this smooth Calabi–Yau fourfold has semiregular ideal by [Bae–Kool–Park, Corollary 4.28](https://arxiv.org/pdf/2208.09474#page=89). Given the stated horizontal extension, [Corollary 5.14 and Definition 5.11](https://arxiv.org/pdf/2208.09474#page=107) give algebraicity on the other fibers. On a cover, average the transported classes over the sheets. Their pairing with $c_u$ is constant on the connected cover and nonzero. Project the average to the one-dimensional space of global fixed sections of the summand in R. This preserves that pairing. The resulting section is proportional to $c_u$ and projects nontrivially at $1$ by R and S. Algebraicity at $1$ is preserved by the geometric averages. This proves the conditional implication. No mixed survivor is supplied here.

## Dispatch prompt

> Audit the nodal quadric manuscript from first principles, starting with the passage from a relation among local four-cycles to a period on the smooth fourfold. Seek a counterexample to each identification and rederive the normalization. Then seek a concrete divisor whose strict transform has unequal degrees on the two rulings at one of the torus nodes. Verify the projection and preserve the distinction between the single invariant line, the rest of the fourfold and the universal conjecture.
