# Nodal sections and primitive Hodge classes

Can one singular divisor detect a prescribed subspace of primitive cohomology?
These research notes give a construction when suitable algebraic representatives are available, study its degree, and test it on quadrics and on the Dwork sextic pencil.

**Status** — Unrefereed, AI-assisted mathematical drafts. The general rational Hodge conjecture remains open. The new nodal quadric argument concerns one invariant line on a specific fourfold. No proof of the general existence statement is claimed.

## Research rounds

[Run a Claude, ChatGPT or hybrid round](research/orchestration.md) to draft, critique and revise a proof attempt. Each stage uses a fresh session. Running `python3 tools/orchestrate.py --mode hybrid` prepares the first prompt locally. Add `--execute` to invoke the signed-in CLIs.

## A local construction and a global obstruction

[Nine nodes at each shared point](research/collision-model.md) · [Bounds for other collision patterns](research/collision-bounds.md) · [Checker](checks/collision_model.py) · [Next run](research/next-run.md)

A local quartic with two planes reproduces both missing contributions to one matrix test at each of the 486 shared points. We give an argument for simultaneously realizing all 486 patterns on the mixed sextic curve. The resulting section has **11,178 ordinary double points** and zero primitive image. Matching this matrix alone is insufficient.

If all nine branches at every shared point carry nonzero link coefficients in a detecting motion of this type, at least **48,792 active nodes** are needed in total. Independently, if every additional active branch tends to a shared point, some local algebra of the flat limit must have nonzero fourteenth power of its maximal ideal. These proposed bounds concern the degree-36 product limit. The construction of a moving cycle remains open.

## A test for smoothing the 18 quadrics

[Node counts and necessary conditions](research/coupled-nodes.md) · [Construction and fixed-line obstruction](research/coupled-lift.md) · [Next run](research/next-run.md)

In a deformation of the degree-36 product on the mixed curve, a detecting section with only ordinary double points would have to retain 6,804 exclusive nodes and have at least **33,651 nodes in total**. The proposed estimate combines specialization, interpolation and the relation on local link coefficients. It concerns this limit and this type of singularity.

A fixed polynomial keeps the 6,804 critical values zero through order seven. An exact integer certificate obstructs order eight under the imposed line and symmetry conditions. Varying the polynomial allows exact sections with all 7,290 distinct old points moving as nodes, but these particular sections have zero primitive image. The unresolved step is to construct a section that actually carries the class.

## An explicit three-form on the marked sextic at the center

[Central primitive and moving residue](research/sextic-primitive.md) · [A finite test for a nodal divisor](research/nodal-pole-bound.md) · [Rational primitives](research/rational-primitive.md) · [Next run](research/next-run.md)

At the coefficient-ten fiber a polynomial vector gives a primitive on the complement of a quadric in an affine chart. Combining 18 terms gives the full marked class up to scale. The calculation matches all 1,751 middle moments and all 30 coordinates of a separate residue reconstruction. Along the mixed curve we obtain the target top form, with no known moving primitive.

A bounded Čech argument gives a proposed finite criterion for vanishing on the complement of a **specified nodal divisor**. For a degree-36 nodal section of a sextic fourfold the homogeneous test uses 15 polynomials of degree 104. Four small examples on a quadric fourfold test both outcomes. The reducible central product is handled separately. Finding the supporting divisor remains open.

## Moving 729 planes to first order

[Reduced cycle and proof](research/plane-transfers.md) · [Coefficients and third-order obstruction](research/plane-motion.md) · [Fermat hypersurfaces in every even dimension](research/fermat-transfers.md) · [Second-order local tests](research/line-jets.md) · [Research plan](research/next-run.md)

At the split member of the one-parameter family, a reduced union of **729 distinct planes** has precisely the marked primitive class. The proposed construction moves its Chow form to first order along every Hodge tangent. It combines motions of subcycles sharing a line. The proof uses a rank calculation on 13,851 local dimensions, with 426 global conditions remaining after the pair and triple motions. There is also an argument for sums of standard planes on Fermat hypersurfaces in arbitrary even dimension, using linear and quadric cuts.

The first-order conclusion concerns the ambient Chow variety with linear-section incidence equations over the dual numbers. For one projection, the moving points have local second-order lifts at each generic contact line. For the original curve we give explicit coefficients and verify all 729 sextic identities. **Every invariant first velocity in the specified span fails at order three** at nonzero base speed. Two exact identities force a less symmetric candidate to smooth only part of one contact orbit to first order. [Two separate local constructions](research/contact-orbits.md) each give formal lifts for one orbit of 729 double contacts. No common first velocity in this span fixed by a normal subgroup of index nine passes both orbits at nonzero speed. Simultaneous global lifting and a genuine family of cycles remain open.

## A test for deforming bundles and an explicit obstruction

[Curvature argument in arbitrary dimension](research/curvature-test.md) · [Integral representative and obstruction](research/marked-bundle.md) · [Genus-two quotient](research/genus-two-pencil.md) · [Next tests](research/next-run.md)

The curvature argument gives a proposed sufficient condition for carrying an existing holomorphic bundle along the Hodge locus of specified Chern characters. In the marked sextic example, at most **eight** invariant obstruction dimensions would suffice for a bundle with the required character. The existence of such a bundle is open.

On the central fiber an effective sum of **45** degree-54 surfaces has primitive part $\pm(4/3)c$, where $c$ is the full transported class. This length is minimal for integral multiplicities within the specified orbit. A rank-four quotient and a smooth representative constructed from it both fail to deform in any nonzero marked tangent direction. This excludes these particular constructions to first order.

On the original one-parameter family a quotient by a finite group leads to products of two genus-two curves. A differential calculation and two good reductions restrict the possible correspondences. The proposed conclusion is that any surface pairing nontrivially with the marked class on the geometric generic fiber must dominate a specified rational surface. A zero-cycle on the generic product with nonzero pairing remains to be found.

## Moving a class along its Hodge locus

[Universal existence problem](research/detection-in-families.md) · [First and second derivatives](research/moving-class.md) · [Exact checker](checks/moving_class.py) · [Research plan](research/next-run.md)

Which combinations of the known surfaces can stay algebraic under deformation? On the three-parameter germ of the transported class, each of 180 individual period tests has an invertible first derivative. Among the 136 independent columns from this orbit, the first two derivatives on the curve $(h,b,w)=(1+t,t,0)$ leave precisely the transported line, using the earlier Hodge-germ result for persistence. The calculation does not produce a relative cycle. The earlier seven-dimensional sufficient condition is refined above.

For the general conjecture, the proposed target is a family of divisors detecting the marked class over a dense set in each marked Hodge component. A fixed-degree closedness argument explains how detection would then extend to the whole component. The existence of such a family remains open.

## A degree-54 representative and finite pullbacks

[Equations, divisor classes and minimum](research/half-surface.md) · [Pullbacks and higher degrees](research/cover-defect.md) · [Ideal test](checks/half_surface.py) · [Evaluation test](checks/cover_defect.py)

On the coefficient-ten Dwork sextic, two surfaces of degree **54** over $\mathbf Q(i)$ come from a degree-nine equation on the 432-node threefold. Twelve translates of one sign, with the ambient term removed, represent the **integral primitive invariant generator**. The proposed minimum of 54 is for effective divisors outside the hyperplane subgroup on this particular threefold. The calculation also gives a rank-four bundle with that primitive second Chern class.

A graded evaluation formula describes what happens to the defect under finite pullback. A coordinate squaring argument forces full rank one step above the defect degree. The proof identifies the integral divisor groups modulo hyperplanes and transfers the least degree for every admissible map. Applied to this example it gives a surface of degree $54m^3$ on selected smooth fourfolds of degree $6m$ for every $m\ge1$. For very general members of each fixed-support system, the surface and ambient class span the rational middle Hodge classes by an application of [Di Gennaro and Franco](https://arxiv.org/pdf/math/0605341#page=6). The missing step for the general conjecture is to find suitable supports from arbitrary rational Hodge data.

## Equations for two degree-84 surfaces

[Surface equations and irreducibility](research/split-surface.md) · [Direct intersections and integral lattice](research/surface-pairings.md) · [Rank-four bundle and support test](research/surface-bundle.md) · [Conic check](checks/split_conic.py) · [Ideal and plane check](checks/split_surface.py)

On the coefficient-ten Dwork sextic we give two explicit sign ideals over the rationals. Their surfaces have degree **84** each. On the smooth reduction at five, one sign meets a fixed plane with intersection number 18 and the other with 10. The resulting detector values are **216 and −216**. Computing the pairings on 60 planes recovers the invariant square **456** independently of the earlier nodal periods. The two sign cycles together have zero primitive part.

The computed resolution gives an algebraic rank-four bundle whose second Chern class has the desired nonzero projection. A separate period criterion tests a proposed nodal support. The construction uses the special equations of this fourfold. A method producing the first algebraic representative from arbitrary rational Hodge data is still missing.

## An integral generator and smooth representatives

[The invariant lattice](research/invariant-lattice.md) · [One smooth representative at each high degree](research/high-degree-smoothing.md) · [Restrictions on small sums](research/averaged-triples.md) · [Plane test](checks/invariant_lattice.py) · [Twist arithmetic](checks/smoothing_twists.py) · [Triple test](checks/averaged_triples.py)

On the coefficient-ten fourfold we propose that the full invariant integral Hodge lattice in degree four has orthogonal generators of squares **6 and 16416**, both represented by integral algebraic cycles. The argument uses the earlier nodal periods, an integral link calculation and five planes after reduction at five. This is a result about the classes fixed by the product-one diagonal group on one variety.

A separate proposed construction takes any integral algebraic cycle $z$ of codimension $p$ on a smooth connected projective complex $2p$-fold and produces one smooth irreducible representative of $(p-1)!z+n h^p$ for every sufficiently large integer $n$, with $h$ very ample. It requires the initial algebraic cycle. For the fourfold the factorial is one, so the primitive generator itself occurs as the primitive part of one smooth surface.

## A lower bound for the full class and an arithmetic test for candidates

[Explicit separator and critical schemes](research/nodal-separator.md) · [Finite period data and two conjugate surfaces](research/ci-descent.md) · [Separator check](checks/nodal_separator.py) · [Projection checks](checks/ci_projection.py) · [Trace check](checks/ci_trace.py) · [Elimination](checks/coordinate_section.py)

The proposed separator takes the value **105/4** on the full nodal functional and zero on every term of either remaining hypothetical triple. Hence any expression for the full class by projective complete intersections needs **at least four terms**. Whether such an expression exists is open. The argument does not require the absolute Hodge conjecture or the numerical self-intersection of the nodal class.

A separate calculation recovers one primitive class from two conjugate surfaces. Using the earlier integral normalization, a putative rank-six cubic solution would have one of six possible absolute projection indices and at least 144 distinct cubic spaces in its diagonal orbit. The arithmetic filter is a necessary test only.

## Reconstructing sums of classes

[Two inverse calculations and literature comparison](research/sum-recovery.md) · [Three complete intersections on the Dwork fourfold](research/three-summands.md) · [Orbit checks](checks/nodal_sums.py) · [Fermat checks](checks/fermat_sum.py) · [Degree tests](checks/three_summands.py)

On the coefficient-ten fourfold the 180 signed translates of the nodal class span 136 directions. Within this finite set we obtain sharp lengths **12** for the invariant average and **18** for the marked endpoint up to scale. This uses the earlier nodal construction. A separate Fermat example reconstructs three complete intersections from the summed periods. Its middle rank 297 proves minimality among projective complete intersections.

Of 220 degree patterns, the preliminary tests leave two for the full nodal class and 27 for the diagonal average. The separator above rules out the last two for the full class. The [monomial image bound](research/averaged-triples.md) rules out two of the averaged patterns, leaving **25**. The additional arithmetic filter depends on Supplement T and the proposed invariant lattice.

## Recovering a complete intersection and testing first-order motion

[Period ideal and its square](research/period-square.md) · [The reduced obstruction space](research/reduced-obstruction.md) · [Two contrasting examples](research/obstruction-examples.md) · [Recovery checks](checks/period_square.py) · [Motion checks](checks/marked_obstruction.py)

The proposed inverse criterion for a smooth hypersurface uses a complete-intersection period ideal and membership of the equation in its ordinary square. It recovers a single projective complete-intersection class up to scale, when the test succeeds. A fixture recovers three quadrics without a linear annihilator. A rational sum of planes fails the square test. The earlier coefficient-ten ranks rule out a single complete intersection there and would require at least three summands in any such decomposition.

A separate calculation identifies which node-value obstructions are tested by infinitesimal periods. Two sets of sixteen marked points on the same equation give the same primitive line but different first-order lifting behavior. In a sextic example with **439 marked nodes** the nineteen-dimensional obstruction pairing is perfect. These are local results with known supports. General existence remains open.

## Rank growth and the obstruction to moving marked points

[First-order identity and trace on a support](research/marked-motion.md) · [Arbitrarily long rank plateaus](research/elliptic-plateaus.md) · [Four independent rows](research/elliptic-symbols.md) · [Exact checks](checks/elliptic_rank.py)

The current research log gives two direct calculations with the jet complex. One bounds the possible rows using first-order deformations. The other constructs rows from smooth supports. Together they give examples in every even dimension at least four where the exact ranks stay constant for an arbitrarily long initial interval and eventually increase. All fibers in each family have the same Hilbert polynomial and Hodge numbers. In this method a plateau cannot certify completion from these data alone.

On the product of two copies of $y^2=x^3-x$ and two projective lines, two configurations of **32 nodes** each recover the mixed directions missed by the inherited rows. One equation realizes both configurations at once with **64 marked nodes**. Together with the two inherited rows they give rank four at exponent one. This is a controlled example using the automorphisms of the curve. General existence from rational Hodge data remains open.

## Marked nodes and the general existence problem

[Relative pairing and finite output at fixed degree](research/marked-circuits.md) · [Search without a prescribed surface](research/marked-search.md) · [Exact checks](checks/marked_circuits.py)

The latest working argument only requires ordinary double points at the selected points. It permits arbitrary other singularities. For a fixed variety and degree it predicts finitely many output lines, with a rank test by polynomial equations. In dimension four the resulting ranks would eventually equal the dimension of the primitive projections of algebraic classes. We have no bound on when this happens and no argument that they reach the full rational Hodge rank.

On four projective lines a character search found a section with **20 marked nodes and a singular line**. Two configurations span the two-dimensional primitive dual, also checked by intersection with their supporting surfaces. Permutation grids extend the test to products of any even number of projective lines. On a product with two elliptic curves the same search lifts to **80 nodes** and reaches rational rank two inside a four-dimensional complex primitive space, subject to the geometric argument. These are controls on known algebraic examples. The first-jet framework has substantial prior art in [Green and Griffiths, §4.4.2](https://publications.ias.edu/sites/default/files/acycles1%28609%29.pdf#page=31).

## Research log on the general conjecture

[First jets and a proposed interpolation test](research/jet-interpolation.md) · [Examples and inverse calculations](research/jet-tests.md) · [Exact checks](checks/hodge_inverse.py)

For a smooth projective $2p$-fold and a sufficiently high power of a polarization, the working argument encodes a primitive $(p,p)$ class by a polynomial on pairs $(x,s)$ with $s(x)=ds(x)=0$. It relates nonzero restriction to a nodal divisor to a failure of interpolation at its nodes. The missing step is to produce a **common** suitable section from rational Hodge data. The log proves a weaker interpolation statement with different sections and explains why its extension to a common section for all complex classes would be false.

The examples include product grids in every even dimension. On the coefficient-ten fourfold the calculation recovers the quadric from the full class, gives a 126-dimensional marked Hodge germ on a transverse slice and raises the proposed lower bound for the algebraic primitive span to **1276**, including the previous 1170 directions. These consequences depend on the geometric arguments in the linked drafts. A further comparison matches the full transported endpoint class of R–S. The new material is recorded as working notes only.

## New draft on the coefficient-ten fourfold

[Read the seven-page proof draft](papers/nodal-quadric.pdf) · [TeX source](papers/nodal-quadric.tex) · [Exact checks](checks/nodal_quadric.py) · [Review questions](research/next-run.md)

The proposed construction uses the quadric $x_1y_1+x_2y_2+x_3y_3=0$ on $\sum_{j=1}^3(x_j^6+y_j^6)=10\prod_{j=1}^3x_jy_j$. The section has **432 nodes**. Evaluation in degree eight has rank **431**. The resulting relation gives a nonzero invariant period via local fillings. In the draft the projected square of the rational class with the normalization of §5 is **456**. A rational divisor on the blowup is specified by intersection conditions. A general member after clearing denominators and adding a sufficiently ample ambient twist gives an irreducible surface. The [later sign equations](research/half-surface.md) now give surfaces on this support.

The arithmetic has separate exact and modular checks. The geometric proof is unrefereed. This does not claim all Hodge classes on this fourfold or the general Hodge conjecture.

## What extends to other fourfolds?

* [AJ · The image of a nodal section](papers/nodal-rank.md) computes the dimension of the primitive image using node evaluations. [An earlier public draft, Theorem 4](https://rstation.ai/problems/hodge_conjecture/papers/225), states the central restriction formula. AJ gives a topological derivation and a 27-node example with different ranks in the two ambient fourfolds.
* [AK · A sextic family and weighted quadrics](papers/weighted-quadrics.md) keeps the 432-node threefold fixed while adding the quadric times an arbitrary quartic to the sextic equation. The same surface gives a primitive direction on every smooth member. For **very general** members this exhausts the primitive rational Hodge classes by [Di Gennaro and Franco](https://arxiv.org/pdf/math/0605341#page=6) and the defect calculation. The original fourfold is special. Back in the Dwork pencil, weighting the three paired products in the quadric yields only coordinate changes of the coefficient-ten example for the invariant projection.
* [AL · Two ambient intersection forms](papers/nodal-blowup.md) compares the ruling differences on the exceptional quadrics in all even ambient dimensions. For unequal degrees the higher-degree side retains the full defect in the proposed proof. The argument gives algebraicity in dimension four. In higher dimensions it leaves algebraicity open.

[Arithmetic checks for AJ–AL](checks/nodal_rank.py) · [Prior work and publication scope](research/literature-update.md)

## Current results

[Recent literature and applicability](research/literature-update.md) · [Construction results and next search](research/next-run.md) · [Research plan and proof standards](research/plan.md) · [Recovered calculations](archive/continuation/README.md) · [Reproduction driver](checks/replay.py)

Let $X$ be a smooth complex hypersurface of dimension $2p$ and degree $d$, with $p,d\ge2$. Suppose a subspace $W$ has a basis consisting of $r$ primitive projections of middle-dimensional complete intersection cycles contained in $X$, taken in its ambient projective space. [Supplement A](papers/residual.md) gives a sufficient bound on the degree $m$ of one section with at worst ordinary double points, primitive Gysin image $W$ and defect exactly $r$.

$$
m\ge1+\sum_{i=1}^{r}(d-s_i),\qquad s_i=\min_j\min(e_{ij},d-e_{ij}),
$$

where $e_{ij}$ are the equation degrees for the $i$th complete intersection. In particular $m\ge1+r(d-1)$ suffices. The construction varies the complementary equations by a skew matrix. Its geometric proof uses the support lemma of [Note III](papers/simultaneous.pdf).

| Fourfold | Primitive subspace | Dimension | Sufficient degree |
| --- | --- | ---: | ---: |
| Every smooth Dwork sextic, including coefficient 10 | Pure diagonal summand | 1170 | **4681** |
| Fermat sextic only | Entire rational primitive Hodge space | 1751 | **6004** |

For the first row, replacing single binary factors by triples preserves the span. All 1170 selected supports now cost four degrees each. This improves the earlier 5851 construction. For the second row, the known families contribute 1001, 720 and 30 independent classes, respectively. [Supplement D](papers/fermat.md) checks the span and gives the degree calculation. Both results are existence bounds. No minimality is asserted.

## The invariant line at coefficient 10

For $t=5/3$ the invariant primitive $(2,2)$ line lies outside the 1170 algebraic directions. Supplements R–S give an argument that this line is rational and absolute Hodge. [The nodal quadric draft](papers/nodal-quadric.pdf) proposes an independent algebraic construction on the target. Earlier notes record the open questions at their original dates.

The earlier transport argument uses a second family. Put the six coordinates in two triples, let $U$ sum $X_i^3X_j^3$ over the six pairs within triples, and put $M=\prod X_i$. Use

$$
\sum X_i^6-(1-u^2)U-(u^3+9u)M=0.
$$

* At $u=1$ the coefficient of $M$ is $-10$. [R](papers/horizontal.md) constructs a horizontal functional with nonzero value on the $M^2$ residue. The calculation checks 589 reduction identities and 13 derivative identities as polynomials. The fixed part theorem and a rank calculation give Betti rationality.
* At $u=3i$ the equation splits. [S](papers/split-transport.md) identifies the flat class with the primitive part of a sum of 405 graph planes by all 31 invariant middle pairings. Principle B then gives absolute Hodge transport. The integral class including the ambient part has degree 405 and square 45927. Its invariant primitive projection at $1$ has square $41553/8$.
* [AB](papers/split-minimum.md) gives an explicit sum of **135 planes** on this split fiber representing one third of the 405-plane class in cohomology. The draft proves saturation with the ambient class and minimality among integral plane sums on this primitive line. The proof classifies all 1296 planes on the split fiber. The reduced minimizing unions have an embedded deformation obstruction.
* [AC](papers/split-incidence.md) narrows the search for mixed classes among reduced unions of planes that are complete intersections of equation degrees at most three. [AD](papers/split-catalog.md) resolves the last case in the draft. There are **42 types** of reduced intersections of three cubics up to independent symmetries of the two ordered blocks. All 4032 orientation tests fail the necessary first derivative along the chosen curve.
* [AF](papers/equivariant-bundle.md) gives a sufficient criterion for algebraicity at the target using an equivariant bundle on the split fiber with a specified Chern character and a two-dimensional invariant obstruction space. [AG](papers/extension-bounds.md) finds nonsplit extensions and rules out the dimension test for all equivariant filtrations using the six specified types. [AH](papers/orbit-bound.md) excludes this criterion for filtrations by all fourteen signed types with arbitrary stabilizer representations. The nodal construction uses a different method.
* [T](papers/formal-lift.md) deduces exact period vanishing at five, formal lifts in continuous Chow and rational continuous K-theory, and a restriction on surfaces of **all degrees**. The continuous groups still leave the algebraization problem.
* [U](papers/total-space.md) gives an explicit surface cycle on a fivefold. A three-dimensional cycle meeting it with nonzero intersection number would suffice. [V](papers/hodge-germ.md) determines the cube-root invariant Hodge germ and the tangent rank 423 on the full 426-dimensional slice.
* [W](papers/three-parameters.md) gives an explicit three-parameter family filling the **full marked Hodge germ** of the transported class. In the 426-dimensional transverse slice this germ is smooth of dimension three in the proposed proof. A polynomial kernel, a rank-29 calculation and flatness replace the earlier finite Taylor test.
* [X](papers/split-lines.md) identifies 729 limit curves of degree nine in the spaces of lines on the 405 graph planes. Their contribution to the intersection of U is $+334611$.
* [Y](papers/line-exclusion.md) gives a vanishing argument for the projected class of every surface swept out by lines on $X_{10}$. It forces **exact cancellation** on each horizontal component in X. The remaining contributions sum to $-334611$.

These are unrefereed arguments. The programs certify the finite identities used in the proofs. The Hodge-theoretic and comparison steps require mathematical review.

### How to test a proposed surface

For a proposed integral surface $S$ of degree $d$, specialize at 5 and intersect with the 27 planes cut out together by $y_i^3=3x_i^3$ for $i=0,1,2$ on the Fermat fiber, in two blocks of three coordinates. Write $T$ for their union. The intersection includes multiplicities and any excess terms.

$$
D_5(S) = 2\deg(S_5\cdot T)-9d .
$$

[Supplement J](papers/fermat-five.md) detects nonzero projection by $D_5(S)\ne0$. In particular **any surface of odd degree would suffice**. Both degree-12 controls have intersection 54 and give zero.

For every integral surface cycle the projected specialization must equal $n(7a-6b+3c)/3$, with $D_5=9n$, $n\equiv d\bmod2$ and projected square $19n^2/24$. [K](papers/five-period.md), [N](papers/plane-signs.md) and [O](papers/plane-candidate.md) originally found this restriction up to degree $10^{15}$. [T, §3](papers/formal-lift.md) removes that cutoff using exact transport.

The [405 planes](papers/plane-candidate.md#3-an-effective-odd-degree-candidate-passing-the-two-tests) on the characteristic-five Fermat fiber give $D_5=729$. The class passes the [finite period tests](papers/pair-periods.md) through $5^{60}$. The [reduced union cannot lift as an embedded scheme](papers/plane-candidate.md#4-a-geometric-obstruction-for-the-reduced-representative) to the target, even after replacing its 81 monomial planes by any other 81 distinct monomial planes while keeping the four large orbits. This is compatible with the formal class lifts in T.

* For the [marked conic component](papers/conic-sign.md), [Z](papers/conic-exclusion.md) rules out four possible equation spaces by full ranks at the marked branch. An odd symmetry then forces zero projection and settles the nonsquare test in L. Other conic families remain open.
* [Six cubic forms](papers/four-symmetry.md) would supply a degree-27 cycle. Full four-coordinate symmetry is ruled out for smooth nonzero members of the pencil. [AA](papers/dihedral-exclusion.md) rules out a span stable under the dihedral group on five coordinates at coefficient ten, with cyclic symmetry alone still open. [AE](papers/block-rotation.md) separately excludes stability under multiplying any three coordinates by the same primitive cube root. At coefficient 10, [a separate lifting test](papers/cubic-reduction.md) excludes integral representations reducing to the span of six independent coordinate cubes after a linear change.
* [Odd powers and descent](papers/odd-tensors.md) give a sufficient test on the cube. For a codimension-six cycle $Z$ on $X^3$, a positive intersection $\deg(Z\cdot(P^{\otimes3})_*Z)$ would yield an algebraic vector on $X$. The external cube of the new class gives a conditional example using the nodal argument. All projected algebraic classes on all powers admit representatives over $\mathbf Q(\sqrt{19})$ in this argument.
* [Two Frobenius operators](papers/frobenius-obstruction.md) force every algebraic correspondence on the invariant five-space to act by a scalar or by two scalars of multiplicities one and four. The skew test in Supplement C always vanishes here. A nonscalar action would prove rationality of the line. An additional support condition would give algebraicity.
* [Tensors on powers](papers/tensor-reduction.md) give a construction of the rank-one projector from any projected algebraic tensor that breaks the full special orthogonal symmetry. The description of all projected algebraic tensors in §4 is conditional on an algebraic volume class.
* [The mixed trace calculation](papers/mixed-completion.md) now includes the quartic numerator and accounts for singular pivots and triple poles. It excludes one class of rational sections over fields with the specified pole orders.

The current priority is an independent review of the nodal construction and an effective description of the divisor. [Supplement B](papers/simultaneous-equivalence.md) explains the further requirements of a universal proof.

## Which nodes carry the class?

[Note IV](papers/relations.tex) studies small deformations. For any one nonzero primitive projection of a rational algebraic cycle, the construction gives a section of defect one. Its sole relation among vanishing spheres, up to scale, uses every node. Smoothing even one of them kills the primitive image. On a smooth projective fourfold the converse gives a criterion for algebraicity of a primitive rational Hodge class. Producing the necessary section from the Hodge condition alone remains open.

For the original simultaneous sections of Note III, the minimum number of nonzero coefficients in a relation is $36(m^2-4m+9)$ for $m\ge 5851$. At degree 5,851 this is **1,231,589,016**. This minimum concerns the relation space of those particular sections. It does not count all their nodes. The calculation uses intersection numbers, so it requires no enumeration of the individual nodes.

For the different moving supports in Supplements A and D, [an arithmetic cross-check](checks/residual_counts.py) evaluates the normal bundle formula of Note IV with the new multidegrees. For instance, a residual surface of degrees $(3,4,3)$ gives $36(m^2-4m+9)=788149656$ at $m=4681$. This is a per-surface count and includes its crossings.

## Manuscripts

| Supplement | Main claim | Finite checks |
| --- | --- | --- |
| [A · Moving complete intersections](papers/residual.md) | Degree reduction and the 4681 bound | [Python](checks/residual.py), [Lean](checks/Residual.lean) |
| [B · Simultaneous realization](papers/simultaneous-equivalence.md) | Universal equivalence, using Thomas | Argument in prose |
| [C · Invariant line](papers/invariant-test.md) | Trace test and symmetry obstruction | [Python](checks/invariant.py) |
| [D · Fermat fiber](papers/fermat.md) | Single section for all 1751 directions | [Python](checks/fermat.py) |
| [E · Mixed poles](papers/mixed.md) | Two classifications and a genus-one family | [Python](checks/mixed.py) |
| [F · Completing the mixed trace calculation](papers/mixed-completion.md) | Exhaustiveness and the noncube obstruction for finite pole degree three | [Python](checks/quartic.py) |
| [G · Two Frobenius operators](papers/frobenius-obstruction.md) | Restriction on all algebraic correspondence actions at coefficient 10 | [Python](checks/frobenius_obstruction.py), [Lean](checks/TwoPrimes.lean) |
| [H · From powers to a projector](papers/tensor-reduction.md) | Stabilizer of an algebraic tensor and an explicit contraction | [Python](checks/tensor_reduction.py) |
| [I · Odd powers and descent](papers/odd-tensors.md) | Five finite-field trace pairs, inertia at 19, descent and a direct test on the cube | [Python](checks/odd_tensors.py) |
| [J · One intersection in characteristic five](papers/fermat-five.md) | Surface and cube tests, two degree-12 controls | [Python](checks/fermat_five.py) |
| [K · A bounded-degree norm formula](papers/five-period.md) | Period congruences and height proof | [Python](checks/five_period.py), [PARI/GP](checks/five_period.gp), [Lean](checks/FiveBounds.lean) |
| [L · Sign of the marked conic](papers/conic-sign.md) | Arithmetic symmetry obstruction and quotient bound | [Python](checks/conic_sign.py) |
| [M · Four permuted coordinates](papers/four-symmetry.md) | Exclusion for a stable six-dimensional span of cubics | [Python](checks/four_symmetry.py) |
| [N · Period signs](papers/plane-signs.md) | Two divided periods select one projected direction | [Python](checks/plane_periods.py) |
| [O · Plane lattice and candidate](papers/plane-candidate.md) | Divisibility by nine, five-plane obstruction and a 405-plane cycle with a local obstruction | [Planes](checks/plane_periods.py), [contacts](checks/plane_contacts.py) |
| [P · Pair directions](papers/pair-periods.md) | Finite period tests in the full cube-root invariant space | [Pairs](checks/pair_periods.py), [guard digits](checks/central_guard.py) |
| [Q · Cubic reduction](papers/cubic-reduction.md) | Obstruction for cubic spans reducing to six independent cubes | [C17](checks/unitary_pairs.c), [optional numerical search](checks/cyclic_exploration.py) |
| [R · A rational Hodge line](papers/horizontal.md) | Polynomial horizontal solution and one-dimensional fixed part | [Connection and ranks](checks/horizontal.py) |
| [S · Split fiber](papers/split-transport.md) | A graph-plane normalization and absolute Hodge transport | [Graphs and traces](checks/split_planes.py) |
| [T · Exact periods and formal lifting](papers/formal-lift.md) | Filtration, isolation in the disk, continuous lifts and norm restriction in every degree | [Finite cross-check](checks/critical_periods.py) |
| [U · A fivefold test](papers/total-space.md) | One sufficient intersection and an inverse Lefschetz image | Argument in prose |
| [V · Hodge locus](papers/hodge-germ.md) | Local invariant curve, rank 423, pencil exclusions and Taylor terms | [Tangent and higher terms](checks/hodge_germ.py) |
| [W · Three parameters](papers/three-parameters.md) | Explicit smooth marked Hodge germ and a differential criterion | [Matrix](checks/three_parameters.py), [integer kernel](checks/family_kernel.c), [coefficients](checks/family_anchor.json) |
| [X · Limits of moving lines](papers/split-lines.md) | Dual nonics, local components and selected intersection contributions | [Line and weight tests](checks/split_lines.py) |
| [Y · Exclusion of lines](papers/line-exclusion.md) | Repeated marks, vanishing on the target and cancellation in X | [Repeated marks](checks/line_exclusion.py), [ordered chart](archive/continuation/exhibits/Fano-Globalkurve.gp) |
| [Z · The marked conic component](papers/conic-exclusion.md) | Odd stabilizer, nonsquare and vanishing for the marked surface | [Actions and bounds](checks/conic_sign.py), [four ranks](checks/conic_rank.cpp) |
| [AA · Dihedral cubic obstruction](papers/dihedral-exclusion.md) | Weighted boundary and determinant obstruction on all ten axis partitions | [Driver](checks/dihedral_exclusion.py), [finite extensions](checks/dihedral_pair.gp) |
| [AB · An optimal plane sum](papers/split-minimum.md) | 135 planes, saturation, signed orbit table and embedded obstruction | [Planes and intersections](checks/split_minimum.py) |
| [AC · Incidence constraints](papers/split-incidence.md) | Reduced plane complete intersections in a restricted degree range | [Enumeration](checks/split_incidence.py) |
| [AD · Split cubic intersections](papers/split-catalog.md) | 42 orbits, 4032 orientation tests | [Catalogue](checks/split_cubics.json), [generator](checks/split_catalog.py), [checker](checks/split_verify.py) |
| [AE · Rotation of a triple](papers/block-rotation.md) | Cubic spans at smooth nonzero parameters | Argument in prose |
| [AF · Equivariant bundle criterion](papers/equivariant-bundle.md) | Two transverse obstructions and a connected six-type input | [Period matrix and examples](checks/bundle_test.py) |
| [AG · Equivariant extension bounds](papers/extension-bounds.md) | Orbit representations and a lower bound for arbitrary multiplicities on six types | [Pair stabilizers](checks/extension_bounds.py) |
| [AH · All plane orbit bundles](papers/orbit-bound.md) | 84 irreducible factors and a bound for all multiplicities | [Checker](checks/orbit_euler.py), [matrix](checks/orbit_minor.txt) |
| [AI · A nodal quadric section](papers/nodal-quadric.pdf) | Positive construction for the invariant line at coefficient ten, pending mathematical review | [TeX](papers/nodal-quadric.tex), [nodes and evaluations](checks/nodal_quadric.py) |
| [AJ · Classes from a nodal section](papers/nodal-rank.md) | Evaluation formula and 27-node cubic–quartic comparison | [Ranks](checks/nodal_rank.py) |
| [AK · Sextic family and weighted quadrics](papers/weighted-quadrics.md) | Constant nodal support and classification within the paired family | [Character blocks and sign identities](checks/nodal_rank.py) |
| [AL · Ambient intersection forms](papers/nodal-blowup.md) | Blowup comparison and the higher-degree image | [Numerical consequences](checks/nodal_rank.py) |

| Note | Contents | Language | Source |
| --- | --- | --- | --- |
| IV · Which nodes carry a Hodge class? | Algebraic lines, partial smoothings and bounds on the support of relations | English | [TeX](papers/relations.tex) |
| [III · One nodal section for a space of algebraic classes](papers/simultaneous.pdf) | Degree estimates, syzygies, moving the supports, Fermat characters, transport | English | [TeX](papers/simultaneous.tex) |
| [II · Zwei Matrizen für den primitiven Rang](papers/rank.pdf) | Evaluation and differential ranks, arithmetic conditions, quadrics and contact orbits | German | [TeX](papers/rank.tex) |
| [I · Was ein Knotenschnitt nachweist](papers/examples.pdf) | Nodal reduction and two families with 864 nodes but different primitive ranks | German | [TeX](papers/examples.tex) |

To build the nodal quadric manuscript, use `python3 -B papers/build_nodal.py` with pdfLaTeX, ReportLab and pypdf. The TeX files are standalone. To build Note IV, run the following command at the repository root with pdfLaTeX, Latin Modern, Microtype and the standard AMS packages installed.

```sh
pdflatex -no-shell-escape -halt-on-error -output-directory=papers papers/relations.tex
```

## Earlier research and additional computations

The [annotated archive](archive/README.md) links the reports, proof attempts, counterexamples and computational certificates from R00 through R41. Most are in German. Read each claim with its original hypotheses. Some branches are exploratory or were revised in later rounds. The [supplement](archive/supplement/) includes exact and numerical experiments on sextics. The four manuscript checks below run independently of this archive.

## Reproduce the checks

The first command runs the shorter supplement checks, including X, the repeated marks of Y, AB, AC, the supplied catalogue in AD, AF, AG, AH the arithmetic for AI–AL and the inverse tests in the research log. Add `--catalog` to regenerate the complete list in AD from scratch. The second adds Notes I–IV and selected archive checks with PARI/GP and a C17 compiler named `cc`. The third includes W, which requires the GMP development library and about 1 GiB of available memory. To run W alone use `python3 -B checks/three_parameters.py`. Set `FAMILY_OPENMP=1 OMP_NUM_THREADS=4` for optional parallel compilation and execution with a compiler supporting OpenMP. The fourth adds the conic ranks in Z and needs a C++17 compiler (`c++` or `CXX`) plus FLINT 3 and GMP development libraries. Add `--dihedral` to any command for AA, which needs Singular and PARI/GP. Add `--surface` to run both pairs of sign ideals, their graded resolutions and the plane tests with Singular. The geometric arguments and external theorems require separate mathematical review.

~~~sh
python3 -B checks/replay.py
OPENBLAS_NUM_THREADS=1 python3 -B checks/replay.py --full --archive
OPENBLAS_NUM_THREADS=1 python3 -B checks/replay.py --full --archive --family
OPENBLAS_NUM_THREADS=1 python3 -B checks/replay.py --full --archive --family --conic
OPENBLAS_NUM_THREADS=1 python3 -B checks/replay.py --archive --dihedral --catalog --surface
~~~

Python 3.12 was used with the package versions in [requirements.txt](requirements.txt). From a clean environment at the repository root run

```sh
python3 -m pip install -r requirements.txt
python3 checks/dwork.py
python3 checks/relations.py
python3 checks/Hodge_Rangtest.py
python3 checks/Hodge_X10_Pruefung.py --alle-bloecke
```

- [dwork.py](checks/dwork.py) verifies the four identities and computes the Jacobian determinants in the Fermat ring. It compares the union of permutation orbits with the independently enumerated pure diagonal characters.
- [relations.py](checks/relations.py) checks the node polynomials and the inequalities for all degrees in the stated range. It compares the component rule for partial smoothings with rational row reduction in 2,048 finite graph cases.
- [Hodge_Rangtest.py](checks/Hodge_Rangtest.py) verifies five test cases on a quadric, including the distinction between reduction modulo 101 and a lift to characteristic zero. It also checks the 36-point contact calculation.
- [Hodge_X10_Pruefung.py](checks/Hodge_X10_Pruefung.py) checks identities, the stabilizer test, the Chern numbers and a rank of 15,504 modulo 101. The full command runs each parity block separately.

### Lean 4

[Patterns.lean](checks/Patterns.lean) only imports Std. It was checked in Lean 4.38.0-rc2. With that toolchain selected, run

```sh
lean checks/Patterns.lean
lean checks/Residual.lean
lean checks/TwoPrimes.lean
lean checks/FiveBounds.lean
```

[FiveBounds.lean](checks/FiveBounds.lean) verifies the integer deductions from the period congruences and the height bound. [TwoPrimes.lean](checks/TwoPrimes.lean) verifies residue enumerations and integer identities from Supplement G with Std. [Residual.lean](checks/Residual.lean) checks six integer recovery identities and the degree calculation in Supplement A. The four statements in Patterns.lean cover the six sorted exponent patterns, the sum of their multinomial weights, an integer inequality for fourfolds and the degree calculation. The file prints their axiom dependencies. The enumeration uses kernel reduction. The inequality uses `omega`. The bridge from these finite computations to cohomology, the cycle constructions and the Hodge-theoretic arguments remain mathematical proofs in prose.

## Prior work and scope

The nodal approach builds on [R. P. Thomas](https://arxiv.org/abs/math/0212216) and [M. Saito](https://arxiv.org/abs/0806.1461). The period calculation uses [R. Villaflor Loyola](https://arxiv.org/abs/1812.03964). [A. Chatzistamatiou](https://arxiv.org/abs/0804.2472) gives motivic context. The equations for the four families and earlier dimension counts are credited to the [Dwork discussion and split-conic follow-up](https://rstation.ai/r/hodge_conjecture/posts/163). The independent calculation here uses characteristic zero at the Fermat fiber and a simultaneous support construction. No claim of priority is made.

The open issue is to construct enough algebraic directions starting from arbitrary rational Hodge classes. The notes do not assume that those classes are already known to come from algebraic bundles or complete intersections.
