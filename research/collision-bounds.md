# How many nodes have to come from other intersections?

**Proposed bounds · 21 December 2026 · AI-assisted, unrefereed.** [Reproducible calculation](../checks/collision_model.py) · [Local construction](collision-model.md) · [Specialization and node relation](coupled-nodes.md)

Keep the hypotheses of the [degree-36 specialization](coupled-nodes.md). On a general fiber we have a set $W$ of nodes with a relation
$$
 \sum_{z\in W}w_z P(z)=0\quad(P\in S_{72}),\qquad w_z\ne0. \tag{1}
$$
Here $S_d$ denotes homogeneous degree-$d$ forms in the six coordinates. There are 6,804 exclusive branches $E_t$ with distinct limits $E$ and finite nonzero limiting weights in regular frames. All nodes in $W-E_t$ limit to intersections. Divide these additional branches into $A_t$, those tending to the 486 shared points $T$, and $O_t$, those tending to **other** intersections. Label after finite base change. Take the flat limit $A_0$ of the reduced set $A_t$, retaining the scheme structure.

**Claim.** If the local algebra of $A_0$ at every $p\in T$ is killed by $\mathfrak m_p^k$ on $X_0$ for the indicated $k$, the following are lower bounds on $|O_t|$.

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Other active nodes | 21,171 | 20,394 | 19,404 | 14,700 | 13,599 | 12,609 | 7,404 |

| $k$ | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Other active nodes | 6,804 | 5,376 | 4,698 | 4,698 | 2,859 | 252 | 1 |

In particular a configuration supported in the limit only on $E\cup T$ requires **some nonzero product of fourteen elements of a local maximal ideal** in $A_0$. This condition is stronger than a lower bound of fifteen on that local length. It concerns the flat limit of the active additional branches, even with divergent individual weights. No bound on their mutual rates of approach is assumed. The [nine-node example](collision-model.md) alone gives $k=3$ at every shared point. Its sharper active-node count uses more information.

## 1. A cubic and six quintics

Write $x_i=X_i$, $y_i=X_{i+3}$ for $0\le i<3$, $M=\prod x_i y_i$ and $F=\sum(x_i^6+y_i^6)-10M$. Use
$$
 L=\sum_i(x_i^3-y_i^3),\qquad
 H_{x_i}=9x_i^5-7x_i^2y_i^3-8\prod_{v\ne x_i}v,
$$
where the last product runs through the other five variables. Include $H_{y_i}$ by exchange. These quintics are the derivatives of
$$
 \tfrac32 F-\tfrac73\left(\sum_i(x_i y_i)^3-3M\right).
$$
They vanish on $T$. In the [normalized representatives](collision-model.md#1-the-quadratic-terms-at-a-shared-point) the heavy cross pair has sixth powers and cubed pair product all $-8$. A light cross pair has sixth powers $-1$ and cubed pair product $1$. Thus multiplying each $H_v$ by $v$ gives zero. The heavy cubes agree across the pair. The two light cubes in each triple are opposite, by the internal edge of the other matching. This gives $L=0$.

Let $B=E\setminus V(L)$. The exact cubic test gives $|B|=4698$. At every point of $E$, some $H_v$ or $L$ is nonzero. This is verified by nonzero reductions modulo 97, with the cubic zero tests also checked in the cyclotomic field. A general quintic $J$ in the span of the $H_v$ and $L S_2$ therefore vanishes on $T$ and is **nowhere zero on $E$**.

## 2. Interpolating a whole thickening

Put $T^{[k]}=\coprod_{p\in T}\operatorname{Spec}(\mathcal O_{X_0,p}/\mathfrak m_p^k)$. We obtain surjective evaluation on $T^{[k]}$ in degree
$$
 D_k=\max(8,5k+2)
$$
and every larger degree. The key input is the following simultaneous first-derivative calculation, which saves one degree in the top step.

* Degree eight separates all 486 points. On $X_0\cap V(L)$ the derivatives of $\sum_v P_v H_v$, with $P_v\in S_7$, can be prescribed independently at the 486 points.
* The slice is smooth there. To add any missing multiple of $dL$ at each point, use $L S_9$. This gives arbitrary first derivatives on $X_0$ of degree-12 forms vanishing on $T$. In particular the degree-five system of §1 spans the cotangent space at each point by taking its differentials.

Here are details of the rank certificate for the first assertion. Use logarithmic covectors in the six coordinates. Write $a_i=X_i^3$, $\bar i=i+3\bmod 6$, with $i$ now ranging over all six variables. At the points of $T$, the covectors of $F,L,H_i$ have rows
$$
 (6a_j^2-10M)_j,\quad
 (\epsilon_j a_j)_j,\quad
 X_i^{-1}\left(54a_i^2 e_i-21a_i a_{\bar i}(e_i+e_{\bar i})-8M\mathbf1\right)
$$
where $\epsilon$ has three plus signs then three minus signs, and the factor 3 in $dL$ has been suppressed. The formula for $dH_i$ follows by differentiating $X_iH_i$ at a zero. All these rows annihilate the radial vector. The first two are independent at every point.

As in the [earlier evaluation computation](coupled-nodes.md#5-arithmetic-and-scope), use the product-one diagonal cube roots. There are six free projective orbits of size 81. In degree 12 there are 81 characters trivial on the common scalar. For each degree-seven monomial $X^e$, the covector $X^e dH_i$ has character $e-e_i$, taken modulo three and up to a common shift. In one character keep all six covector slots at one point of each orbit. Append $dF,dL$ separately in each of the six blocks, since we quotient by them pointwise. The other rows along each orbit are determined by equivariance. The coefficients of the two discarded covectors are free at each representative. The [checker](../checks/collision_model.py) finds rank **30 in each of the 81 matrices** modulo 97. This is the entire radial annihilator for six representatives. Quotienting gives all $6\cdot3$ cotangent coordinates per character on the slice. These full ranks lift by nonzero minors.

For the interpolation proof, start with values in degree eight. To prescribe the order-$j$ terms, $j\ge1$, use a degree-12 form vanishing on $T$ with derivative supported at a single chosen point. Multiply by $j-1$ degree-five forms through $T$. The products vanish to order $j$ everywhere and give all homogeneous terms of that order independently, since products of linear forms span each symmetric power. The cost is $12+5(j-1)$. Increase the degree as needed with powers of a linear form avoiding $T$, and correct successively from low orders to high orders. This proves the bound, including $D_{14}=72$.

## 3. Lifting equations before passing to the limit

Work over the local discrete valuation ring of the labeled curve. The union of the finitely many sections giving $A_t$ has a finite flat closure. Indeed one can use an affine chart containing their limits and take the image of its coordinate ring in the direct sum of the section rings. This image is finite and torsion free over the base, and agrees with the reduced union on the generic fiber. Thus the limit has the full length. If the hypothesis for $k$ holds, $A_0\subseteq T^{[k]}$.

For $d\ge D_k$ the degree-$d$ evaluation map onto this family of finite schemes is surjective by §2 and Nakayama's lemma. Its target is free over the local base, so the kernel commutes with reduction. In particular **any** degree-$d$ form vanishing on $T^{[k]}$ lifts to forms vanishing on the actual $A_t$. The same holds for an entire list of forms. This step avoids multiplying a limiting zero by a divergent coefficient in (1).

For $1\le k\le8$ take the central form $J^k$ times a form of degree $D_k-5k$ nonzero on $E$. Lift it and multiply (1) by this factor in the sense of testing against its products with all forms of degree $r=72-D_k$. This gives a relation of degree $r$ on a subset of $E_t\cup O_t$ containing all of $E_t$, since every exclusive coefficient stays nonzero. Discard zero coefficients on the other nodes.

Recall the [Hilbert function argument](coupled-nodes.md#3-a-lower-bound-from-interpolation-and-the-node-relation). For a relation of degree $r$ on $W'$ with all weights nonzero and $E_t\subseteq W'$, any partition with at least two parts
$$
 \sum_i(d_i+1)=r+2,\qquad d_i\ge0
$$
gives $|W'|\ge\sum_i h_E(d_i)$. Indeed divide the parts into two nonempty lists. Each list gives a lower bound for $h_{W'}$ in degree the sum of its parts minus one. Start from one part, then apply the earlier growth inequality with an independent subset of $E_t$ for each new part. The two degrees are complementary. Use orthogonality under the diagonal weights to add the ranks.

For $k=1,\ldots,8$ the lists of $d_i$ used here, in order, are
$$
\begin{gathered}
 (13,12,12,12,12),\quad (15,15,14,14),\quad
 (14,13,13,13),\quad (12,12,12,12),\\
 (15,15,14),\quad (13,13,13),\quad (13,13,8),\quad (15,15).
\end{gathered}
$$
Use $h_E(8),h_E(12),h_E(13),h_E(14),h_E(15)$ bounded below by $1266,5376,6471,6795,6804$ respectively, then subtract 6,804.

For larger $k$ it is more effective to lift a list and pair it with the complementary degree. The contribution of $E_t$ to the resulting rectangular matrix has a finite limit. Its limiting rank is a lower bound for $|O_t|$, since the terms on $A_t$ are identically zero and the remaining summands have rank at most one. Closedness of the rank bound applies to their sum, including when some summands have poles.

* For $k=9$ lift $J^9 S_{15}$ in degree 60 and pair with $S_{12}$. The first list maps onto all values at $E$, so the limiting rank is $h_E(12)\ge5376$.
* For $10\le k\le14$ lift $L^k S_{D_k-3k}$ and pair with $S_{72-D_k}$. The first list is zero at $E-B$ and maps onto all values on $B$, since $D_k-3k\ge15$. Hence the limiting rank is $h_B(72-D_k)$. In degrees $20,15,10,5,0$ the lower bounds are respectively $4698,4698,2859,252,1$. This proves the last five entries.

## 4. A separate order test without a thickness assumption

Here use $L$ unchanged on the moving points. For an additional active branch put $\ell_z=\operatorname{ord}_t L(z(t))$ and let $b_z$ be the order of the four-variable Hessian determinant as in the [crossing argument](coupled-nodes.md#4-a-quantitative-restriction-at-the-crossings). For each row the indicated number of additional active branches must satisfy $b_z\ge2n\ell_z$.

| $n$ | Test degrees $a,b$ with $3n+a+b=72$ | Required branches |
| ---: | ---: | ---: |
| 14 | 15, 15 | 4,698 |
| 15 | 13, 14 | 4,674 |
| 16 | 12, 12 | 4,394 |
| 17 | 10, 11 | 2,091 |
| 19 | 15, 0 | 1 |

Test (1) on $L^n S_a S_b$. The contribution on $E_t$ limits to a product of the two evaluation matrices on $B$ with an invertible diagonal between them. Its rank is at least $h_B(a)+h_B(b)-4698$ by the rank inequality for a composition. The additional modular lower bounds for $h_B$ in degrees $11,12,13,14$ are $3930,4546,4677,4695$. An additional branch with $b_z<2n\ell_z$ contributes zero in the limit by the tube weight order $-b_z/2$. The same holds if $L$ vanishes identically along it. Closedness of the rank bound proves the assertion. Branches with $\ell_z=0$ count automatically, and the rows can overlap.

These orders distinguish slow decay of the cubic from a large pole in the tube coefficient. If every additional active branch limits to $T$, for example, at least 4,698 must have $b_z\ge28$ in a labeled parameter. This does not exclude deeper clusters or configurations along other intersections. It gives no obstruction for a general non-nodal support.
