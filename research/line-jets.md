# Second-order tests at a common line

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** [The reduced 729-plane input](plane-transfers.md) · [Local model checks](../checks/line_jets.py)

## 1. Which test is lifted

Use the projection $[x:y]\mapsto [x]$ from the split fourfold calculation. Its fibers are linear cuts to points on the cycle of graphs. We study maps from the base $\mathbf P^2_x$ to the relative symmetric product of the affine $y$-spaces in these cuts. We impose the moving equation on these points. This test is necessary for an actual motion of the Chow cycle near the given one. We do not assume that a family for this single projection reconstructs a Chow form for all projections.

Write $s$ for the deformation parameter. A direction from [the first-order construction](plane-transfers.md#6-from-a-hodge-tangent-to-a-chow-form) gives a rational velocity $v_L$ in the $y$ coordinates on every graph. On the complement of the contact lines these give the separate points of the moving cycle. At a generic point of a contact line with $m=2$ or $3$ planes in the cluster, each $v_L$ has poles of order at most $m-1$. Its polar part is in the common difference direction $v$ of those planes. This follows directly by differentiating the degree-two and degree-three products in that construction. Other motions are regular at that generic point. For a smaller support having only two of the three planes the bound is one.

**Local result.** At the generic point of each such line, every first-order motion so obtained extends through order two for this projection, for any prescribed next coefficient of the moving sextic. There is also a criterion for extension to all orders at a line with nonzero first-order smoothing. Neither assertion patches the choices on the full base.

## 2. A local extension through order two

Complete the base at the generic point of a contact line, with ring $R=K[[\ell]]$, $K$ the function field of the line. Use an affine trivialization. Separate clusters of distinct residual points, which is possible formally by the disjoint-support splitting of symmetric products. In a cluster choose a coordinate $t$ in the common difference direction, translated so the initial values are $\lambda_i=\alpha_i\ell$ with distinct constants $\alpha_i$. Take a linear coordinate $z$ transverse to this direction and vanishing on the central cluster. The third coordinate may be taken to be the moving equation itself. Indeed its $y$-gradient on the line is nonzero by smoothness of the plane sextic $R(y)=0$ and invertibility of the graphs. That gradient annihilates the common difference direction, by the factorization on the common three-space. Choose the transverse coordinate so these are formal coordinates by the implicit function theorem. Here the symbol $R$ for the local ring is separate from the sextic polynomial.

In the coordinates $(t,z)$ on the moving hypersurface, write the first-order points over $K((\ell))$ as
$$
 t_i=\lambda_i+s a_i,\qquad z_i=s b_i \pmod{s^2}.
$$
We have $b_i\in R$ and $\operatorname{ord}_\ell a_i\ge1-m$. All symmetric functions of the points are regular through first order. In particular
$$
 \prod_i(T-t_i)=P_0(T)+sP_1(T)\pmod{s^2},\qquad
 P_0(T)=\prod_i(T-\lambda_i),\quad P_1\in R[T].
$$
Choose the degree-$m$ monic polynomial $P_0+sP_1$ with zero second-order correction. Its simple roots over the fraction field lift uniquely to $t_i=\lambda_i+s a_i+s^2 u_i$ modulo $s^3$. For $z_i=s b_i+s^2 c_i$ prescribe
$$
 \sum_i t_i^j z_i=s\sum_i\lambda_i^j b_i\pmod{s^3},\qquad 0\le j<m .
$$
This is an invertible Vandermonde system for the $c_i$ over the fraction field. The symmetric data extend over $R$ even though their individual branch expansions may have poles.

In detail, pure $t$ power sums are integral by Newton identities. The mixed sums with one $z$ are integral by construction and the recurrence from the monic polynomial. Sums with two $z$ factors are $s^2\sum_i\lambda_i^j b_i^2$ through order two, and higher powers vanish. These polarized power sums generate the multisymmetric algebra in characteristic zero. All relations hold over the fraction field and therefore over $R[s]/(s^3)$ by injectivity. This gives a local symmetric-product lift. Substitution back by the formal coordinate change is legitimate in the completed neighborhood of the cluster, with the third coordinate set to zero.

## 3. A stronger condition for a genuine arc

Suppose $P_1(0)$ is a unit of $R$. For this local projection test, the specified first derivative extends to a formal arc on the moving smooth hypersurface **if and only if** the polynomial of degree less than $m$ interpolating the pairs $(\lambda_i,b_i)$ has all coefficients in $R$.

For necessity let $P\in R[[s]][T]$ be the characteristic polynomial in $t$ of a putative formal arc. The finite free algebra
$$
 B=R[[s]][T]/(P)
$$
is local since its closed fiber is $K[T]/(T^m)$. It is regular, since the coefficient of $s$ in the defining equation at $T=\ell=0$ is a unit. Thus $B$ is a normal domain. Over the generic field the $t$ coordinates are distinct by the nonzero discriminant at $s=0$ over $K((\ell))$. The transverse coordinate on the generic collection is an element of $\operatorname{Frac}(B)$ by interpolation and descent. It is integral by its own monic characteristic polynomial, so belongs to $B$. Its restriction to $B/sB$ is zero because this holds on every generic branch and $B/sB$ is free over $R$. Divide by $s$ and reduce again. The resulting element of $R[T]/(P_0)$ gives exactly the desired interpolating polynomial.

Conversely, given such an interpolant $b(T)$ take $P=P_0+sP_1$ and set $z=s b(T)$ in the finite free algebra. Its family of points gives the local arc by taking norms, or by the symmetric functions of the roots. Invert the formal coordinates on the specified hypersurface family as in §2. For two branches this condition just says $b_1-b_0$ is divisible by $\ell$. For three it also requires a second divided difference to be integral. If $P_1(0)$ is not a unit the necessity argument does not apply.

**A warning from an explicit test.** Take $\lambda_j=j\ell$ for $0\le j<m$, $P_1(T)=-\sum_{j=0}^{m-1}T^j$ and $b_j=j^{m-1}$. These have the second-order extension in §2 and violate integral interpolation. For $m=2$ write $A=(t_1-t_0)^2$, $B'=(t_1-t_0)(z_1-z_0)$ and $C=(z_1-z_0)^2$. They are symmetric and $AC=(B')^2$. The order-three equation modulo $\ell$ would require
$$
 [s]A\bmod\ell\ \cdot (b_1-b_0)^2=0 .
$$
Indeed $A_0=\ell^2$, $B'_0=C_0=C_1=0$ and $[s]B'=\ell(b_1-b_0)$. Here the left side is 4. Thus there is no third-order lift of this example. The example is a local control. For the 729-plane cycle a [separate computation](plane-motion.md#4-a-necessary-third-order-equation) establishes a third-order obstruction on a double line for invariant first velocities in the subcycle construction at nonzero base speed.

## 4. A finite test for simultaneous second-order choices

For a fixed first-order solution the following test uses linear equations in the second-order coefficients. Write the hypersurface as $F+sH+s^2G$ and the generic branches as
$$
 y_L=Lx+s v_L(x)+s^2 w_L(x) .
$$
The $w_L$ are homogeneous rational vectors of degree one. They may have poles only at contact lines, as the central points are distinct elsewhere in codimension one. A sufficient denominator for each is
$$
 D_L=\prod_{\text{contact lines on }P_L}\ell^{\,2m_\ell-1},
$$
using the size of the cluster containing that plane on the given line. To see the bound, take the $s^2$ coefficient of the regular moment $\sum_i t_i^{j+1}$ for $0\le j<m$. After dividing by $(j+1)\ell^j$, the coefficient of $u_i$ is $\alpha_i^j$. The other term for $j>0$ has valuation at least $-1+2(1-m)=1-2m$, and the right side has valuation at least $-j$. Invert the constant Vandermonde matrix. The same calculation with $\sum_i t_i^j z_i$ bounds the transverse second coefficient below by $-m$. The inverse coordinate change uses only regular coefficients and terms of degree at most two in the first velocities, so the common bound $1-2m$ works in the original coordinates.

Take $w_L=N_L/D_L$ with unknown polynomial vectors of degree $1+\deg D_L$. Impose the following equations.

1. Clear denominators in the identities on each graph, with all derivatives in $y$ evaluated at $(x,Lx)$,
$$
 \nabla F\cdot w_L+\tfrac12 v_L^t(\nabla^2 F)v_L+\nabla H\cdot v_L+G=0 .
$$
2. For each cluster on each contact line require the negative powers of $\ell$ to vanish in the second-order coefficient of the traces of all monomials in the three coordinates of $y$ of total degree at most $m_\ell$. Use the individual expansions above. Equivalently one can impose all these moment tests on the full set of points through total degree 729. The bounded generator statement follows from polarizing Newton identities for the power sums of a linear combination of coordinates.

The cluster tests are necessary by separation at the generic point of a line. They suffice for the fixed projection because the full symmetric functions are then regular in codimension one, so extend on each normal affine chart of the base. Their polynomial relations, the hypersurface condition and the chart changes hold on the generic fiber and thus everywhere by coefficientwise injectivity. This gives a section of the symmetric product through order two for this projection if the system is consistent. Even such a section would require further work to give a Chow form satisfying all incidence conditions.

Run `python -B checks/line_jets.py` for the two local controls. The checker verifies the traces through degree $2m+2$, the sharp pole orders three and five in the examples, and the displayed double-branch obstruction. It does not solve the full simultaneous system.
