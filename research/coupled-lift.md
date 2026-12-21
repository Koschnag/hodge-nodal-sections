# Moving the old nodes on the mixed sextic

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** [Necessary conditions for detection](coupled-nodes.md) · [First correction](../checks/coupled_nodes.py) · [Higher-order test](../checks/coupled_jets.py) · [Integer vectors](../checks/coupled_jet_vectors.json)

Use the notation of [the node count](coupled-nodes.md). We study how the 6,804 exclusive nodes $E$ can move. A fixed degree-36 polynomial gives a simultaneous lift of their critical values through order seven. We also obtain a precise obstruction at order eight under extra conditions on this polynomial. Allowing the coefficients to vary gives exact families with prescribed nodes. The constructions here supply no nonzero primitive image.

## 1. The first equation and a small explicit correction

On the mixed curve write $F_s=F+sF_1+\cdots$, $Q_s=Q_0+sQ_1+\cdots$. For $x\in E$ on $q_i=0$, put $dF(x)=\lambda_i(x)dq_i(x)$, $G_i=Q_0/q_i$. Thus $dQ_0(x)=\mu_x dF(x)$ with $\mu_x=G_i(x)/\lambda_i(x)$. The condition for retaining the node to first order is
$$
 Q_1(x)=\mu_x F_1(x). \tag{1}
$$
This follows by differentiating both equations at a moving point. It also suffices to first order since the tangent critical-point equations have invertible Hessian. This formula uses the displayed central lift in the polynomial ring.

In the search invariant under the product-one cube roots within each block and simultaneous permutations of the triples, (1) imposes **61 independent conditions**. In fact there are 33 orbits of size 162, ten of size 81, six of size 54 and twelve of size 27. The checker identifies them by the cubes and the two block products, up to scale and simultaneous permutations. These data reconstruct the diagonal orbits even at zeros, since phases on zero entries can absorb the product condition. Every group element has order dividing six. Its action on the degree-36 fiber at a fixed point is trivial. Degree-15 interpolation from [the node count](coupled-nodes.md#1-minimal-support-and-node-incidences) gives surjectivity in degree 36, and averaging gives surjectivity on invariants. The [2,882-dimensional space](rational-primitive.md#4-a-starting-denominator-of-degree-36) leaves 2,821 affine directions, including change of scale. This is a count for first-order sections, with no assertion about the remaining singularities.

We can solve (1) for **any** sextic perturbation. Write $U_j=X_j^3$. For a six-digit exponent $e$ let $[e]$ denote the sum of $U^e$ over the twelve simultaneous permutations and block interchanges, **counting** repetitions. Take
$$
\begin{aligned}
384C={}&1511M^5[000000]+2208M^4[000011]+1566M^4[001001]\\
 &+5388M^3[001111]+84M^3[000112]+10464M^3[001012]-120M^3[001021]\\
 &-96[001333]+96[022303]+96[023032].
\end{aligned}
$$
The [checker](../checks/coupled_nodes.py) verifies the exact equality of all six components
$$
               dQ_0(x)=C(x)dF(x)\qquad(x\in E\cup T). \tag{2}
$$
It uses $Q_0=\prod_m(\sum_{\{i,j\}\in m}U_iU_j-3M)$ with the six matchings of the endpoint. On the chosen torus representatives the cubes are $\pm1,\pm2\sqrt2$ and $M=2$. On the boundary they are $0,\pm1,\pm i$ and $M=0$. Logarithmic derivatives suffice at nonzero coordinates. At either zero coordinate on the boundary both true derivatives vanish since there are two zeros.

Thus $Q_1=CF_1$ works. Equivalently take a fixed polynomial $Q_0-CF$ and restrict it to $X_s$. The change of ambient lift is important. For example, insisting that the polynomial family start **literally** at $Q_0$ and remain invariant under all product-one diagonal cube roots blocks (1). To see this take a cube root $\epsilon\ne1$ multiplying $p_x=X_0X_1X_2$ and $\epsilon^{-1}$ multiplying $p_y=X_3X_4X_5$ by a diagonal substitution. With $s_x,s_y$ the sums of cubes, [W](../papers/three-parameters.md#1-the-family-and-the-statement) gives
$$
 F_1=2U-12M-\big((3s_x+s_y)p_y-6p_x^2\big),
$$
where $U$ is the sum of $U_iU_j$ over pairs within the same triple. The term in parentheses is multiplied by $\epsilon^{-1}$. It is nonzero modulo 97 at 5,508 exclusive points in our enumeration. Both $\mu$ and a fully invariant $Q_1$ transform trivially. This is an obstruction for an unramified first-order test with that fixed central lift. On $X_s$ the fixed polynomial $Q_0-CF$ agrees with $Q_0+C(F_s-F)$ and escapes this restriction.

## 2. A fixed polynomial through order seven

We now choose a different degree-30 polynomial $B$ and keep
$$
                         R=Q_0-FB
$$
fixed in the ambient projective space. Require $B$ to be invariant under all product-one diagonal cube roots, simultaneous permutations and block interchange. These symmetries are imposed on $R$ at the endpoint. The full group need not preserve $X_s$.

For each $x\in E$ choose representatives as in §1. On the torus let $J_x$ be the two indices with $X_j^6=8$. On the boundary take the two with $X_j^6=1$. Let $L_x(v)$ scale the selected entries by $1+v$, fixing the others. Exchanging the two nonzero groups on the boundary parametrizes the same projective line in reverse, up to a common unit. At zero the derivative of $F(L_x(v))$ is $6\sum_{j\in J_x}X_j^6-20M$, equal to 56 on the torus and 12 on the boundary.

Here is the positive linear system solved by the first integer vector.
$$
 (\partial_j R)(L_x(v))=O(v^7)\qquad(x\in E,\ 0\le j<6). \tag{3}
$$
On these lines vanishing of logarithmic derivatives to the stated order is equivalent. For zero coordinates all terms have true derivatives zero since the two coordinates stay zero and the invariant exponents are congruent modulo three. At $v=0$ we have $R=0$, so $R(L_x(v))=O(v^8)$ as well.

Transversality gives a unique nearby intersection of this line with $X_s$, at $v=v_x(s)=O(s)$. In a local frame the restricted section there has value $O(s^8)$ and gradient $O(s^7)$. Its Hessian is invertible at zero since the restriction at zero is the original exclusive node. The exact nearby critical point is displaced from the line intersection by $O(s^7)$, changing the value by $O(s^{14})$. In particular the critical value vanishes through order seven, simultaneously at all 6,804 sites. This calculation works for any smooth perturbation through the indicated central sextic.

## 3. Where the fixed construction stops

For the mixed curve there is **no** invariant $B$ satisfying (3) for which all these critical values vanish through order eight. The additional test on an orbit containing a point with $F_1(x)\ne0$ is
$$
 [v^7]\sum_{j\in J_x}(X_j\partial_j R)(L_x(v))=0 . \tag{4}
$$
Indeed $v_x'(0)\ne0$ at that point. The change in value due to passage to the true critical point has order at least 14. The sum in (4) is $(1+v)\,dR(L_x(v))/dv$, so (4) is exactly the vanishing of the eighth coefficient on the line under (3). Vanishing to this order is transmitted by the symmetries of $R$ and is independent of the chosen unit and local parameter on the line. It suffices that **one** point in the orbit has the nonzero displacement. The checker uses only such orbits for the extra conditions.

Here are reproducibility details for the two integer certificates.

1. For invariance all six exponents must agree modulo three. In degree 30 take the 456 distinct orbit sums of $X^{3e+a\mathbf1}$ for $a=0,1,2$ and $|e|=10-2a$, now **without** repeated terms. Sort by orbit size, the maximum entry of the lexicographically first exponent, and then that exponent itself.
2. There are sixteen orbits on $E$ under the larger group. The [checker](../checks/coupled_jets.py) matches the actual cube patterns with the ordered list `REPS`, retaining the two coefficients in the basis $1,\sqrt2$ or $1,i$. The cube data suffice because $M$ is fixed by the sextic equation and the nonzero cube roots can be adjusted with product one.
3. Form an augmented matrix with columns from $F$ times each orbit sum and last column from $Q_0$. For a monomial $X^e$, a logarithmic derivative multiplies by $e_j$, and evaluation on the line adds the factor $(1+v)^{\sum_{i\in J_x}e_i}$. In (3) use the orders 0 through 6, then the representative index, basis component and derivative index, in that order. This gives 1,344 rows. Append 32 rows for (4) in representative and basis order.
4. Write the augmented matrix as $[A\mid b]$. With subscripts denoting the first 1,344 rows, the [integer vectors](../checks/coupled_jet_vectors.json) satisfy
$$
 A_7 x=1453614076772620963200\,b_7,\qquad
 y^{\mathsf T}A=0,\qquad y^{\mathsf T}b=27513294655447640309760.
$$
Divide $x$ by its displayed scale to obtain the 188 nonzero coefficients of $B$. The left certificate has 218 nonzero entries. The checker verifies the exact products and checks that every orbit used by the obstruction contains a point with nonzero $F_1$ after reduction modulo 97. Fixed-width assembly has an absolute coefficient bound checked in the code. The certificate products use arbitrary-precision integers.

The restriction (3) prescribes extra ambient gradient conditions along chosen lines. An arbitrary moving node need not obey them. In particular this obstruction does not rule out different point motions, other lifts, varying sections, or a ramified family.

## 4. Exact moving sections with zero primitive image

For comparison there is an exact algebraic construction when the coefficients can vary. Choose moving sections of the smooth fourfold family through **all 7,290** distinct points of $E\cup T$, after étale localization or a finite cover. For example use transverse lines, taking the branch at each marked point. Their degree-15 evaluation stays onto. Choose degree-15 separators $l_i$ varying regularly by inverting a nonzero minor. Their squares vanish to second order at the other points. Multiplying $l_i^2$ by forms of degree six gives arbitrary first jets at point $i$ and zero first jets at all the others. Thus degree-36 sections with vanishing first jets on the fourfold form a vector bundle over a neighborhood of the center. The product $Q_0$ belongs to its central fiber even at the shared points. Extend it as a section of this bundle.

The general nearby choice has nondegenerate quadratic part at every assigned point, since $l_i^2$ times a degree-six form with vanishing first jet can prescribe an arbitrary quadratic part there. Away from the assigned points, degree-16 forms through the set are base point free by the separator argument of [§3 of the count](coupled-nodes.md#3-a-lower-bound-from-interpolation-and-the-node-relation). Their squares times degree-four forms give base point freeness for the linear system with the prescribed double points. Bertini applies off the assigned points. The resulting dense open in the generic linear system can be reached with the imposed central value by varying a local extension by $t$ times general sections of the kernel bundle. In particular the resulting divisor has exactly the 7,290 assigned nodes on the general fiber. This argument makes no symmetry requirement.

But degree-72 evaluation there is onto, so the tube relation has to be zero. A four-cycle with zero local link coefficients has only ambient image, by comparison of the exterior with a smooth section as in [AJ, §2](../papers/nodal-rank.md#2-algebraicity-and-the-dimension-of-the-relations). Thus this positive construction has zero primitive image. To obtain the desired class by a nodal smoothing one must create many additional, specially related nodes, subject to the [base locus and Hessian tests](coupled-nodes.md).
