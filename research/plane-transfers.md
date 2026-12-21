# First-order motion of a reduced cycle of 729 planes

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** [Exact rank checker](../checks/split_transfer.py) · [Other degrees and dimensions on Fermat varieties](fermat-transfers.md) · [The marked family](../papers/horizontal.md) · [The global question](detection-in-families.md)

## 1. What is constructed

Work over $\mathbf C$ on the smooth split fourfold
$$
 X_*=\{F=R(x)+R(y)=0\}\subset\mathbf P^5,\qquad
 R(x)=\sum x_i^6-10\sum_{i<j}x_i^3x_j^3 .
$$
Let $c_*$ denote the primitive part of the 405-plane cycle in [Supplement S](../papers/split-transport.md). Its Hodge locus has tangent dimension three on a 426-dimensional transverse slice by [the split rank calculation](../checks/split_preflight.py). In particular $c_*$ stays Hodge along the curve of [Supplement R](../papers/horizontal.md) through $u=3i$.

**Proposed result.** There is an explicit reduced cycle $Z$ of 729 distinct planes with $[Z]^\circ=c_*$. For **every** first-order sextic direction preserving the Hodge condition on $c_*$, one can move its Chow form to first order so that every proper linear cut to points lies on the deformed hypersurface in the symmetric product sense defined below. One can choose the motion linearly in the direction. Each plane by itself may be obstructed. The construction uses motions of two or three planes together and individual linear corrections.

In particular it works for the nonzero derivative of R,
$$
 H=6i\left(\sum_{j<k}x_j^3x_k^3+\sum_{j<k}y_j^3y_k^3\right)
       +18 x_0x_1x_2y_0y_1y_2,\qquad F_\epsilon=F+\epsilon H,\quad\epsilon^2=0.
$$
This gives a positive first-order construction with the **full** marked class. The earlier [pole obstruction at minimum length](../papers/split-minimum.md#5-equality-does-not-give-an-embedded-lift) concerns embedded lifts of other unions.

**Scope.** We produce a tangent in the ambient Chow variety satisfying the indicated incidence equations over the dual numbers. We do not identify their scheme structure with a reduced relative Chow locus. We do not prove an embedded Hilbert lift, a second-order lift, or a family over a curve. This distinction matters even when the central cycle is reduced.

## 2. A precise incidence condition

Here is the convention also used in [the Fermat calculation](fermat-transfers.md). Let $Z$ be an effective cycle of dimension $r-1$ and degree $m$ in $\mathbf P^{2r-1}$, supported on $F=0$. Consider a tangent at $Z$ to the ordinary **ambient** Chow variety of effective cycles of this dimension and degree. Concretely, this is a Chow form over $A=\mathbf C[\epsilon]/(\epsilon^2)$ specializing to that of $Z$, with the equations of the ambient Chow variety satisfied. We impose the following tests.

For each choice of $r-1$ hyperplanes cutting $Z$ properly to a zero-cycle, specialize those arguments of the moving Chow form. The resulting zero-cycle must belong to
$$
 \operatorname{Sym}^{m}_A\!\left(V(F+\epsilon H)\right)
 \subset \operatorname{Sym}^{m}_A(\mathbf P^{2r-1}_A).
$$
In the split fourfold example one cuts by two hyperplanes. The specialized zero-cycle is already on their intersection. One may impose the same test inside that linear space.

For clarity, substitution on the open set of proper cuts is a morphism to the zero-cycle Chow variety. Its formula on ordinary cycles follows by the Chow form description of intersection with hyperplanes, or first on transverse cuts and then by specialization. The degree-$m$ zero-cycle Chow form is a product of $m$ linear forms in the remaining argument. In characteristic zero this realizes the symmetric product as a closed subvariety. On an affine chart the product coefficients generate the multisymmetric functions. Indeed the logarithm of the normalized product recovers all polarized power sums, and induction on the number of distinct indices in a symmetrized monomial expresses each orbit sum by such power sums. For background see [Gelfand, Kapranov and Zelevinsky, Chapter 4](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/gelkapzel.pdf#page=143) and [Rydh on zero-cycles](https://arxiv.org/abs/0803.0618).

It suffices to check a dense open set of transverse cuts. The inclusion for the moving hypersurface is closed by exactness of finite group invariants. On the open parameter space of proper cuts times $\operatorname{Spec}A$, a regular function zero on a dense open set times $\operatorname{Spec}A$ is zero, by separating its two coefficients. This argument checks the equations with their first-order terms.

**How the tests are met.** Write $Z=\sum m_L P_L$ with all displayed multiplicities positive. A genuine one-parameter variation of any reduced subcycle through complete intersections in ambient projective space gives a tangent at $Z$ by adding the stationary residual cycle. We may add these tangents at the same point, even when the subcycles overlap. We only add **first derivatives**. On a dense open part of each $P_L$, every elementary variation gives a normal velocity. Write $v_L$ for the sum of those velocities, counting any stationary copies as zero. A sufficient condition is the rational identity on each component
$$
 m_L H|_{P_L}+dF(v_L)=0 .\tag{1}
$$
In fact, a general linear cut avoids every exceptional set on the planes and meets them transversely at distinct points. The resulting velocities at a cut point differ from the normal velocities by vectors tangent to its plane, killed by $dF$. At a point with multiplicity $m_L$, the differential of addition to the symmetric product depends on the sum of the velocities by permutation invariance. Consequently the same tangent there is obtained by moving all $m_L$ points with their mean velocity, which satisfies the hypersurface equation by (1). For $Z$ of §1 all multiplicities are one.

## 3. The reduced support

Use the fourteen types $0,\ldots,13$ of [AB, §4](../papers/split-minimum.md#4-a-lower-bound-for-all-integral-sums-of-planes) and [AF](../papers/equivariant-bundle.md). Their primitive averages under the product-one diagonal cube roots $H_3$ are
$$
 e_0,e_1,e_2,e_3,e_4,\ e_0+e_1-e_3,\ e_0+e_2-e_4
$$
and their negatives in the same order. Take **all** planes of types $0,1,2,3,4,5,12$. Add the orbit of
$$
 y=i(x_2,x_1,x_0)
$$
under $H_3\rtimes(A_3\times A_3)$, with the two alternating groups acting inside the triples. The added orbit has 81 planes of type 7. The code checks the label, the orbit and disjointness. There are 162 planes of type 0 and 81 of each of the other seven selected labels. This gives
$$
 \deg Z=729,\qquad
 [Z]^\circ=81\sum_{j=0}^4 e_j=c_*,\qquad
 [Z]=[\widetilde Z]+54\eta^2
$$
where $\eta$ is the hyperplane class and $\widetilde Z$ is the earlier 405-plane cycle. The equalities use the actual $H_3$-invariance of the selected sets. In particular $[Z]\cdot c_*=37179/2$. This is a central-fiber pairing. Its persistence on a general fiber would require a genuine family. We make no minimality claim for 729.

## 4. Velocities along a common line

For $P_L=\{y=Lx\}$ one has $R(Lx)=-R(x)$. Put
$$
 J=\mathbf C[x_0,x_1,x_2]/(\partial R),\qquad
 W=\bigoplus_{L}J_6 .
$$
The three quintics are a regular sequence, so $\dim J_6=19$ and the socle is in degree 12. Individual graph motions $y=Lx+\epsilon Bx$ contribute precisely the degree-six Jacobian ideal on $P_L$, since $\nabla R(Lx)=-L^{-t}\nabla R(x)$. It is enough to solve (1) in $W$ and then correct by such motions.

Two distinct graphs sharing a line have matrices $L_j=L_0+t_j v\ell$ for $t_0=0,t_1=1$, a column $v$ and a linear form $\ell$ on the first triple. If three share the line, the same expression holds with an additional parameter $t_2=b\ne0,1$. Indeed the relative matrices $L_0^{-1}L_j$ preserve $R$ and fix the two-dimensional kernel of $\ell$ pointwise. The group of linear symmetries of $R$ is finite by smoothness of the plane sextic and finiteness of automorphisms of a curve of genus greater than one. An invariant Hermitian form gives a common stable complementary line. All the differences thus have the same image line. In either case let $m=2$ or $3$ be the number being moved. In their common $\mathbf P^3$ use coordinates $[x:t]$ with $y=L_0x+t v$. Replace the equation of the selected union by
$$
 \prod_{j=0}^{m-1}(t-t_j\ell(x))+\epsilon h(x)=0,\qquad h\in S_m=\mathbf C[x]_m .
$$
This is an ambient hypersurface motion. Put $w=L_0^{-1}v$, $\gamma_j=1+t_j\ell(w)=\det L_j/\det L_0$ and $a(T)=\prod_j(T-t_j)$. The normal derivative on branch $j$ contributes to $dF$ the polynomial
$$
 \frac{h\,q_m}{\gamma_j a'(t_j)},\qquad
 q_m=\frac{\partial_w R(x)}{\ell^{m-1}} . \tag{2}
$$
Indeed $t$ has velocity $-h/(\ell^{m-1}a'(t_j))$ and $L_j^{-1}v=w/\gamma_j$. Polynomiality follows by differentiating $F(x,L_0x+t v)$ at $t=0$ after factoring off the $m$ linear factors. In particular possible poles in the graph velocities disappear from (1).

## 5. The dual equations

Pair two vectors in $W$ by
$$
 \sum_L\det L\,\tau(g_L f_L)
$$
with $\tau$ the nonzero socle functional of [S, §2](../papers/split-transport.md#2-a-trace-on-a-ternary-jacobian-ring). This is perfect by complete intersection duality. Let $B\subset W$ be the span of (2) for the available pairs and triples. The equations for $g\in B^\perp$ are
$$
 g_1-g_0=0\bmod\ell,\qquad
 g_2-b g_1+(b-1)g_0=0\bmod\ell^2 \tag{3}
$$
in $J$, using the second equation for triples in addition to the pair equations.

To verify this, the determinant cancels $\gamma_j$ in (2). Vanishing against all $h$ is equivalent by socle duality to $q_m\sum_j g_j/a'(t_j)=0$ in $J_{12-m}$. In $J$ the annihilator of $q_m$ is $(\ell^{m-1})$. Indeed complete $\partial_w R$ by two more directional derivatives to a basis of the partials. Modulo those other two, $\ell^{m-1}q_m$ is a nonzerodivisor, so one can cancel $q_m$. This also gives dimensions 3 and 7 for the degree-six quotients by $\ell$ and $\ell^2$ respectively in the indicated cases, from the complete intersections of degrees $(5,5,1)$ and $(5,5,2)$. Clearing the nonzero denominators gives (3).

Every global sextic $G$ gives a solution $g_L=G(x,Lx)$ modulo the partials. This follows by expanding in $t_j\ell$ through first degree. Conversely the [rank certificate](../checks/split_transfer.py) proves that **every solution of (3) is a global restriction** on either support in the table below.

| Support | $\dim W$ | Pair nullity modulo 61 | Joint nullity modulo 61 | Independent global restrictions modulo 61 |
| --- | ---: | ---: | ---: | ---: |
| All 1,296 planes | 24,624 | 430 | 426 | 426 |
| The reduced 729 | 13,851 | 594 | 426 | 426 |

Here the pair-only counts are finite-field controls. Joint nullity 426 and the restriction rank 426 hold in characteristic zero by the two opposite bounds in §7. Thus $\dim B$ is 24,198 and 13,425 respectively.

## 6. From a Hodge tangent to a Chow form

Apply this calculation to $f_L=m_L H(x,Lx)$. Membership of $f$ in $B$ is now equivalent to
$$
 \sum_L m_L\det L\,\tau\big(H(x,Lx)G(x,Lx)\big)=0
 \qquad\text{for every sextic }G . \tag{4}
$$
By [S, formula (1)](../papers/split-transport.md#2-a-trace-on-a-ternary-jacobian-ring) the left side up to a common nonzero scalar is the middle residue period for $HG$ on the cycle. The graph formula applies to every matrix here by the same change of generators. Differentiating the pole-two periods in direction $H$ therefore identifies (4) with the infinitesimal Hodge condition. Equivalently one can use the general [period and tangent formulas of Villaflor Loyola](https://arxiv.org/pdf/1812.03964#page=19). The ambient term contributes zero.

For a prescribed direction satisfying (4), solve for $-f$ in the columns (2). Use the resulting $h$'s for the ambient subcycle motions, then cancel the remaining Jacobian multiples by the individual linear graph changes of §4. This proves (1). It is a construction by linear systems over the field of definition of the data. A linear right inverse on the image gives simultaneous choices for a basis of the Hodge tangent space. Section 2 produces the desired Chow tangent. For the derivative of the original curve, the [coefficient calculation](plane-motion.md) constructs this motion explicitly. It also proves a third-order obstruction for invariant first velocities in this span at nonzero speed.

The proof also works with any positive multiplicities on either entire support, using the corresponding Hodge tangent. It does not imply that one can delete arbitrary planes with zero multiplicity, since some subcycle motions would then be unavailable.

## 7. How the ranks are certified

The matrices of AB are defined over $\mathbf Q(i,\sqrt3)$. Their labels at the place above five distinguish the 1,296 graphs, and the graph intersection calculation there identifies exactly the pairs meeting in a line. The code lifts each digit to the entry specified in AB, then evaluates at a place above 61. This is a second reduction of the original matrices. The two finite fields are not identified. The checker verifies rank one for every contact used, the nonzero triple parameters and the local quotient dimensions. For the full set there are nine two-plane lines and twelve three-plane lines through each plane.

For a direct verification of grouping, an order-two reflection contributes one neighbor and an order-three reflection contributes two with the same kernel. The second power of a nonidentity order-three relative matrix preserves $R$ and yields another graph in the full list by AB. Its reduction has the same line. Distinct kernels over characteristic zero could only merge on reduction. For each seed the code checks the nine single neighbors have determinant ratio $-1$ and the 24 others have primitive cube-root ratios. The eigenvalues lift uniquely since the determinant ratios are sixth roots of unity by the frame formulas. Thus the grouping is exact. The smaller configuration inherits the same lines by restriction.

On the full set take the independent diagonal cube roots modulo scalars, of order 243. On the smaller set use $H_3$ of order 81. In both cases each graph orbit is represented by one seed. An exponent vector $c$ of sum zero modulo three labels a character, taken modulo common translation on $H_3$. A monomial $x^e$ at a seed is allowed exactly when its phase agrees with $c$ on the seed stabilizer. On the graph translated by the phases $g=(g_x,g_y)$ its coefficient is multiplied by
$$
 \zeta_3^{\,g\cdot c-g_x\cdot e}.
$$
Thus one imposes (3) only along lines through the seeds. There are 16 seeds for the full set and 15 for the smaller set. Permutations within triples and block exchange reduce the 243 characters to 19 representatives for the full set. Independent cyclic permutations of the triples reduce the 81 characters to 17 representatives for the smaller set. The code checks the required stability and weights the results by orbit sizes. It computes the restriction lower bound separately by substituting the 426 bounded global degree-six monomials at the seeds.

Finally, the bounded local monomials give a basis modulo 61 and hence over the number field. The line quotient dimensions agree with §5, so the modular quotient row spaces are reductions of the characteristic-zero conditions. Pivot minors yield a lower bound for each constraint rank and for the global restriction rank. Since the global restrictions solve the characteristic-zero equations, the bounds meet. No lifting of a modular null vector is required.

Run `python -B checks/split_transfer.py`. The [full replay](../checks/replay.py) includes the earlier plane enumeration, period identity and split tangent rank tests. The incidence argument and the passage to characteristic zero are mathematical proofs proposed for review.
