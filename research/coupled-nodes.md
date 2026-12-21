# What must happen at the intersections of the 18 quadrics?

**Proposed argument · 21 December 2026 · AI-assisted, unrefereed.** [Exact and modular checks](../checks/coupled_nodes.py) · [A construction and its obstruction](coupled-lift.md) · [Moving target](sextic-primitive.md) · [Earlier specialization test](pencil-screen.md)

Let $X_s$ be the mixed sextic of [W](../papers/three-parameters.md), with $(h,b,w)=(1+s,s,0)$. At zero its equation is $F=\sum X_i^6-10M$, $M=\prod X_i$. Let $Q_0=\prod_{i=1}^{18}q_i$ be the [degree-36 product](rational-primitive.md#4-a-starting-denominator-of-degree-36). Over a smooth curve germ with parameter $t$ take a nonconstant base change $s=s(t)$ through zero, and degree-36 sections with central restriction $Q_0|_{X_0}$. Write $D_t$ for the divisors on the corresponding fourfolds. Work with algebraic families in characteristic zero and complex topology locally.

Assume $D_t$ has only ordinary double points for general $t\ne0$ and the marked class restricts nontrivially to $D_t$. A family **supporting** the marked class satisfies the detection hypothesis by the nonzero square. We obtain the following necessary conditions.

* The **6,804** nodes belonging to exactly one central factor must all persist as moving nodes.
* On a general nearby fiber at least **33,651** nodes are required. At least **26,847** must therefore come from the intersection loci. The extra nodes have a strong degree-57 base locus condition.
* At least **231** of the extra nodes must satisfy a further order inequality involving the determinant of their local Hessian. Ordinary first-order smoothings at transverse double crossings with Morse residual critical points cannot account for these nodes.

The estimates concern this central limit and the specified mixed curve. There is no assumption of symmetry on the nearby sections. The [companion calculation](coupled-lift.md) constructs deformations retaining all 7,290 distinct old points as nodes but with zero primitive image. No existence of a detecting deformation is claimed.

## 1. Minimal support and node incidences

In fact the central choice is unique up to permutations of the triples among the shortest sums in the [180-translate calculation](sum-recovery.md#2-two-sharp-lengths-in-this-orbit). To see this, use its six-packet description. Each packet contributes its weight to the constant coordinate and that weight times three signs of product $+1$ to its matching. The six internal edges require value $1$, the nine cross edges $-1/3$. A matching of type $M$ has two internal edges and one cross edge. Type $N$ has three cross edges.

There must be three or four packets of type $M$ by counting the two kinds of edges. With four, one internal edge in each triple occurs twice, and exactly one cross edge occurs twice. At least two $M$ packets have a unique cross edge. Each such packet must have **both** internal edges repeated since their required absolute values differ from that of the unique cross edge. Those two repeated internal edges already determine the same cross edge, a contradiction.

With three packets of each type, every internal edge occurs once. The $M$ packets define a bijection of the two triples by their cross edges. Their weights are $\pm1$ and their cross signs are positive. Each of these cross edges must be corrected by another occurrence, exhausting all three repetitions. Thus the $N$ packets partition the nine cross edges. No $N$ packet can mix corrected and uncorrected edges since the required absolute values are $2/3$ or $4/3$ versus $1/3$. The corrected edges therefore constitute a single $N$ packet, and the three $M$ weights have the same sign. The all-negative option gives constant coordinate $-3$. The positive option gives exactly the earlier weights $1,1,1,-4/3,-1/3,-1/3$. After relabeling the bijection as the identity, the two remaining cross matchings are the two cyclic shifts.

The 18 individual primitive lines are independent. Any dependence would shorten a representation with every coefficient nonzero. Put $Y_i=X_0\cap V(q_i)$, and call a node of $Y_i$ **exclusive** if no other factor vanishes there. Each $Y_i$ has 432 nodes by the [single-quadric calculation](../papers/nodal-quadric.pdf). Enumerating the incidences gives

| Packet | Number of factors | Exclusive per factor | Shared per factor |
| --- | ---: | ---: | ---: |
| $M_0,M_1,M_2$ | 9 | 378 | 54 |
| $N_0$ | 3 | 270 | 162 |
| $N_1,N_2$ | 6 | 432 | 0 |

There are 486 distinct shared points. Each is a torus node of two factors, one from an $M_i$ and one from $N_0$. No other factor passes through it. There are no cases of a node also lying on another factor only as a smooth point. The intersection loci of components contain many further points where the **product** is singular.

Let $E$ denote the 6,804 exclusive points and $T$ the 486 shared points. For a finite set $B$ write $h_B(j)$ for the rank of homogeneous evaluation in degree $j$. The bounds used here are
$$
 h_E(13)\ge6471,\qquad h_E(14)\ge6795,\qquad h_{E\cup T}(15)=7290. \tag{1}
$$
In particular all three bounds for the exclusive subset persist when it moves, by openness of the nonzero minors.

## 2. Why the exclusive nodes cannot smooth

By [specialization on the mixed curve](pencil-screen.md#1-a-limit-must-carry-the-right-combination) the nonzero nearby primitive image must be the marked line. This uses the [two-derivative calculation](moving-class.md#4-a-second-order-separation-on-one-curve) in the central orbit span. The claim below would also work directly for a specified class in the nearby image specializing to the stated 18-term combination.

After finite base change take a rational family of surface cycles on the punctured divisor family with primitive image the marked class up to a fixed nonzero scale. Here is why the use of cycles is valid in this step. On a nodal threefold section the middle-plus-one homology is generated by divisors on its resolution. One can blow up the smooth ambient fourfold at the nodes and use adjunction and the hypersurface sequence as in [AJ, §2](../papers/nodal-rank.md#2-algebraicity-and-the-dimension-of-the-relations). In this case $K_{X_s}$ is trivial, $H^1$ and $H^2$ of the structure sheaf vanish, and the adjoint bundle of the strict transform in the blowup is the pullback of $\mathcal O(36)$ plus the exceptional divisor. Adding it has no effect on these two cohomology groups since the restriction to each exceptional space is $\mathcal O_{\mathbf P^3}(-1)$. Thus the resolved threefold has $H^2(\mathcal O)=0$ and Lefschetz $(1,1)$ applies. The exceptional quadrics have no third homology. One may also choose the cycle on a very general fiber and use a dominating component of the relative Hilbert scheme of each term. There are only countably many components. In a connected family the ambient cycle class is locally constant under transport. Taking a multisection and closing up gives the required specialization. Equivalently, choose a single irreducible surface with nonzero primitive image and use its transported multiple of the marked line.

Specialize this family as cycles, retaining multiplicities. Every irreducible surface in the limit is supported on some $Y_i$. A surface contained in two factors has zero primitive image by their independence. Consequently the component coefficients in primitive ambient homology are fixed, including their nonzero scales. On each $Y_i$ its non-ambient homology is one-dimensional and the local link coefficients on the three node strata are proportional, in consistent orientations, to $1,-2,-1$. See [AJ](../papers/nodal-rank.md) and [the integral link normalization](../papers/nodal-blowup.md#4-two-numerical-consequences-in-dimension-four). Hyperplane sections have zero link coefficients. It follows that the limit has nonzero link coefficient at **every** exclusive node.

For clarity, the local link coefficient of a four-cycle is its boundary on a small link in $H_3$ of that link. In a thin open annulus around an exclusive node, the divisor family is smooth and topologically trivial over a small disk, by transversality at all intermediate radii and the submersion theorem with boundary. The annular cycle class in Borel–Moore degree four corresponds to this link class. It is constant through specialization. Indeed the relative cycle restricted to the annulus has a locally finite fundamental class on the smooth total space. Its Gysin restriction to each fiber is the corresponding cycle class with [specialization multiplicities](https://stacks.math.columbia.edu/tag/0H4H), and in the product trivialization these restrictions agree. This avoids assigning component coefficients to arbitrary higher-weight classes of a reducible fiber.

If the node smoothed, its nearby inside piece would be the disk cotangent bundle of $S^3$ by the [ordinary double point model](https://lekili.duckdns.org/teaching/topics/ODP.pdf#page=3). Inclusion of the sphere boundary induces an isomorphism on $H_3$, since $S^3$ is parallelizable. A boundary filled inside would then have zero link class. This contradicts the preceding nonzero value. By the parametric Morse lemma each chosen ball therefore contains exactly one continuing ordinary double point. Call the resulting marked subset $E_t$. All further nodes must limit to intersections of factors. No persistence assertion has been used for $T$.

## 3. A lower bound from interpolation and the node relation

Use the link coefficients of the chosen cycle on a general nearby fiber and let $W$ be the set of nodes where they are nonzero. Thus $E_t\subset W$. There are nonzero weights $w_z$ for $z\in W$ such that
$$
 \sum_{z\in W}w_z P(z)=0\qquad(P\in S_{72}). \tag{2}
$$
Here $S_d$ denotes homogeneous polynomials of degree $d$ in six variables. Indeed take normal tubes in $X_s$ of the links bounding the exterior cycle and integrate $P\omega_s/Q_t^2$ with $\omega_s$ the sextic volume form. The local integral in Morse coordinates is a common nonzero factor times the link coefficient, the volume density in a local frame, and the reciprocal square root of the Hessian determinant. The complete [local tube calculation](../papers/nodal-rank.md#3-identifying-the-relations-with-the-correct-row-weights) on this side uses only the smoothness of $X_s$. The convention for the double cover of a link changes a common scalar. Fix one projective representative of each point throughout.

Here are two useful consequences of (2) for arbitrary point sets. First, the two evaluation images in degrees $a,72-a$ are orthogonal for the nondegenerate diagonal bilinear form with weights $w_z$. Hence
$$
 |W|\ge h_W(a)+h_W(72-a). \tag{3}
$$
Second, let $B\subset W$ be independent for degree-$d$ evaluation. For $0\le r\le72-d$,
$$
 h_W(r+d+1)\ \ge\ |B|+h_W(r). \tag{4}
$$
To prove it, any degree-$r$ form vanishing on $W-B$ vanishes on all of $W$. Multiply by separators on $B$ of degree $72-r$ and use (2). Thus $h_{W-B}(r)=h_W(r)$. There is a degree-$(d+1)$ form $g$ vanishing on $B$ and nowhere on $W-B$. For any one outside point take a linear form vanishing there and avoiding $B$. Multiply it by a degree-$d$ interpolant to cancel the values on $B$ of a form nonzero at that point. Avoid finitely many proper linear subspaces to obtain $g$. The products $g S_r$ contribute $h_W(r)$ dimensions in the kernel of restriction to $B$, proving (4).

Take $B$ to be 6,795 independent points of $E_t$ at degree 14, using (1). Apply (4) once to degree 29 and twice to degree 43. The same subset can be used again because the conclusion concerns $W$.
$$
\begin{aligned}
 h_W(29)&\ge6795+h_W(14)\ge13590,\\
 h_W(43)&\ge6795+h_W(28)\ge2\cdot6795+h_W(13)\ge20061.
\end{aligned}
$$
Equation (3) gives **$|W|\ge33651$**. Also take $B=E_t$ and $d=15$ in the separator argument. Every form of degree at most **57** through the additional nodes must pass through all of $E_t$. This includes the case of imposing all additional nodes, even those with zero link coefficient. The conclusion is about a moving configuration. It does not impose interpolation on the reduced set of its limit points.

## 4. A quantitative restriction at the crossings

Put $G_i=Q_0/q_i$ of degree 34, using the original homogeneous polynomials also on nearby fibers. After a further finite base change label the moving nodes. For an additional node $z(t)$ let
$$
 a_z=\min_i\operatorname{ord}_t G_i(z(t)),\qquad
 b_z=\operatorname{ord}_t\det\operatorname{Hess}_{X_{s(t)}}Q_t(z(t)).
$$
Use any regular projective chart and local frame near its limit. The orders are independent of these choices. All $a_z\ge1$, possibly infinite. At least **231 additional nodes** must satisfy
$$
                         b_z\ge4a_z. \tag{5}
$$
The inequality is unchanged by ramified reparametrization.

For the proof use the degree-36 list $(G_i U)_{i,U}$, where $U$ runs over the 21 coordinate quadrics. Equation (2) says the weighted sum of the outer products of their evaluation vectors is zero. On $E_t$ the sum has a finite limit, block diagonal in $i$. In each block the two powers of $G_i$ cancel the factor $G_i^{-2}$ from the local volume integral for the product divisor. In detail the Hessian at the central exclusive point is multiplied by $G_i$ in four variables, with a compatible choice of square root, or one can use the local integral with numerator $G_i^2 U V$ directly. By the annular argument the remaining link vector is the one for $Y_i$ times a single nonzero scalar for that component.

The full single-factor weighted sum on quadrics times quadrics vanishes by the degree-four relation, so the exclusive block is the negative of the sum over that factor's shared nodes, up to scale. The latter are all torus nodes. With the three phase-adjusted pair products normalized to a permutation of $(-2,1,1)$, their single-factor weights are equal by [the node table](../checks/nodal_quadric.py). In these representatives the shared block is proportional to $V_i^{\mathsf T}V_i$ for the matrix $V_i$ of quadratic evaluations. The modular rank lower bounds are 19 for each $M$ factor, 20 for each $N_0$ factor and zero for the others. Thus the limit on $E_t$ has rank at least $9\cdot19+3\cdot20=231$.

For an additional node with nonzero link coefficient its weight has order $-b_z/2$. Indeed its topological link coefficient is locally constant after labeling and its volume density is a unit. Its matrix term tends to zero if $b_z<4a_z$. The sum of the remaining terms must have a finite limit of rank at least 231. Each term has rank at most one, and the rank bound on their sum is closed under limits even when individual terms have poles. This proves (5).

For example take an unramified deformation locally of the form $uv+t g(u,v,y_1,y_2)+O(t^2)$ at a transverse double crossing in a smooth trivialization of the fourfold. If the restriction $g(0,0,y)$ has a nondegenerate critical point at the limit of nodes, the Hessian determinant has order two by the Schur complement of the invertible normal block. Both normal coordinates at a node are $O(t)$ and so are the original vanishing factors evaluated there. Hence the term cannot contribute to (5). This rules out a deformation whose additional nodes all have this behavior. It leaves more degenerate crossings and smoothing directions open.

**A further restriction at the 486 shared points.** Even if (5) holds, the following configuration cannot supply the needed rank. Suppose every additional node with nonzero link coefficient either has $b_z<4a_z$, or limits to one of the shared points $x$ with
$$
 b_z=4a_z,\qquad a_z<2\operatorname{ord}_t(z(t)-x),
$$
where the point order is the minimum order of its displacement in a fixed projective chart. This includes the case $a_z=1,b_z=4$ on a holomorphically labeled parameter. The strict comparison is unchanged by further base change.

Indeed only two factors $q_i,q_j$ vanish at $x$. They have a common edge in the two matchings. Let its coefficients in the quadrics be $c_i,c_j$. Their gradients are proportional at $x$, and comparison at an endpoint of this edge gives $dq_i/c_i=dq_j/c_j$ since all coordinates are nonzero. Thus $q_i/c_i-q_j/c_j$ vanishes to order at least two at $x$ in the ambient chart. The strict inequality gives equal leading values of the two scaled quadrics along the branch. Hence $G_i/G_j$ tends to $c_j/c_i$, the same ratio for **every** such node of this pair. All other $G_k$ have higher order.

Each surviving matrix term has a finite limit supported in the two blocks $i,j$, with proportional evaluation vectors in those blocks. For the sum over that pair, both diagonal blocks are therefore scalar multiples of the off-diagonal block. Only this pair contributes to that off-diagonal block, which has to vanish because the exclusive limit is block diagonal. Summing over the pairs would now give zero on the diagonal as well. This contradicts the rank bound. A search restricted to these shared points must allow different leading ratios or cancellations of terms with poles, or leave these order conditions in another way.

## 5. Arithmetic and scope

Run `python3 -B checks/coupled_nodes.py`. The incidences are computed in $\mathbf Q(\zeta_{24})$ using $\sqrt2=\zeta_{24}^3+\zeta_{24}^{-3}$ and $\Phi_{24}(z)=z^8-z^4+1$. The rank tests specialize $\zeta_{24}$ to $5^4$ modulo 97. All 7,290 points remain distinct. A nonzero minor there gives a lower bound in characteristic zero. The table (1) makes no upper-rank claim in degrees 13 and 14.

For speed, evaluation is split into characters of the product-one diagonal cube roots on all six coordinates. This is a symmetry at the center. Projective orbits are distinguished by normalized coordinate cubes and the product. The torus orbits have 81 points and the boundary orbits have 27. Monomials in one character are proportional as functions along an orbit after evaluation at one representative. Different characters have disjoint isotypic images, by acting on the fibers of the degree-$d$ line bundle. Equivalently one may use the full diagonal group before quotienting by the common scalar. Sorting characters by exponent differences modulo three implements this decomposition.

The numerical lower bounds require the specialization and tube arguments, not just point counting. They give no obstruction to all possible singular divisors and no general bound for arbitrary Hodge classes.
