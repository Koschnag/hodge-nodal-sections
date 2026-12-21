# Replacing each common node by nine nodes

**Proposed construction · 21 December 2026 · AI-assisted, unrefereed.** [Exact and modular checks](../checks/collision_model.py) · [Earlier necessary conditions](coupled-nodes.md) · [Other collision patterns](collision-bounds.md) · [Next run](next-run.md)

Work on the mixed sextic curve with the degree-36 product $Q_0$, the 6,804 exclusive nodes $E$ and the 486 shared points $T$ of the [incidence calculation](coupled-nodes.md#1-minimal-support-and-node-incidences). The following statements concern different questions.

* There is a motion of the product with **exactly 11,178 ordinary double points** on a general fiber. Each shared point gives nine. This construction has zero primitive image.
* Two local plane classes in the rescaled model can supply the entire missing leading matrix for the tests $G_i U$ of the [crossing argument](coupled-nodes.md#4-a-quantitative-restriction-at-the-crossings), where $G_i=Q_0/q_i$ and $U$ is quadratic. This is a calculation of local boundary data.
* A detecting nodal motion with these nine branches **all active** at each shared point would need at least **48,792 active nodes** in total. Additional branches are allowed in this statement. The two plane classes also produce a distinct obstruction involving first derivatives of test polynomials.

Here active means that the node has nonzero link coefficient for the cycle under consideration. Nothing below constructs a global cycle realizing the local choices.

## 1. The quadratic terms at a shared point

Relabel the indices locally so that the two matchings are $(01)(23)(45)$ and $(01)(24)(35)$. The common edge has the two heavy coordinates. Scale the representative of the point so that its sixth powers are $(-8,-8,-1,-1,-1,-1)$, the product is $-2$, and the three phased pair products are $(-2,1,1)$ for each matching after dividing out an overall phase from each quadric. The [checker](../checks/collision_model.py) verifies the ratios and sixth powers at all 486 points in cyclotomic coordinates. The product of the three phases in a matching is one.

In a local slice write $X_j=X_j(p)e^{w_j}$, with $\sum w_j=0$. Set
$$
\begin{aligned}
w_0&=h+r,&w_1&=h-r,\\
w_2&=-h/2+x+y+z,&w_3&=-h/2+x-y-z,\\
w_4&=-h/2-x+y-z,&w_5&=-h/2-x-y+z .
\end{aligned}
$$
In the equation $\sum X_j^6-10M=0$ the linear term is $-84h$. The quadratic part at $h=0$ is $-288r^2-72(x^2+y^2+z^2)$. Thus on the fourfold
$$
 h=h_2+O(3),\qquad h_2=-(24r^2+6(x^2+y^2+z^2))/7 .
$$
The first normalized quadric is $-2e^{2h}+2e^{-h}\cosh(2x)$ and the second uses $y$. Make the invertible change
$$
 x=u_1+v_1,\qquad y=u_2+v_2,\qquad
 6r=\mathrm i(4u_1-3v_1),\qquad 3z=\mathrm i(3u_2-4v_2).
$$
Writing $\xi=(u_1,u_2,v_1,v_2)$, the original two quadrics have expansions $q_i=4\alpha_i a+O(3)$ and $q_j=4\alpha_j b+O(3)$ with nonzero constants $\alpha_i,\alpha_j$, where
$$
 a=v_1^2-v_2^2+8u_1v_1+6u_2v_2,\qquad
 b=-u_1^2+u_2^2+6u_1v_1+8u_2v_2 .
$$
Put $C=16\alpha_i\alpha_j\prod_{\ell\ne i,j}q_\ell(p)$ in this frame. Then $Q_0=Cab+O(5)$.

## 2. A quartic with two planes

Consider the affine model
$$
 R=ab+24(u_1v_1+u_2v_2).
$$
Its nine singular points are the origin and pairs $\pm c_k e_k$ on the four axes, with
$$
 (c_1^2,c_2^2,c_3^2,c_4^2)=(3,-4,-4,3).
$$
For instance, Euler's formula implies $ab=u_1v_1+u_2v_2=0$ at any singular point. If $a=b=0$ the gradient forces the origin. If $a=0$, $b\ne0$, the $u$ derivatives give $(8b+24)v_1=(6b+24)v_2=0$. In the corresponding $v$ derivative a nonzero $v_i$ would then give $\pm2bv_i=0$. So $v=0$ and the remaining conditions are $u_1(8b+24)=u_2(6b+24)=0$. The other case exchanges the roles of the planes. The checker also reduces the six mixed monomials and four axis cubics modulo the singular ideal over $\mathbf Q$.

Both planes $P_u=\{v=0\}$ and $P_v=\{u=0\}$ lie on $R=0$. With rows $u$ and columns $v$ let $J=R_{uv}$. On either plane the full Hessian determinant is $(\det J)^2$. The following weights belong to the indicated plane, with one entry per node and a common tube normalization suppressed.

| Plane | Origin | First axis of the plane, each | Second axis of the plane, each |
| --- | ---: | ---: | ---: |
| $P_u$ | $1/576$ | $-1/288$ | $1/384$ |
| $P_v$ | $1/576$ | $1/384$ | $-1/288$ |

In fact the weights are $1/\det J$. Near a node on $P_u$ write $R=v_1h_1+v_2h_2$. In the coordinates $(h_1,h_2,v_1,v_2)$ the plane has its fixed ruling orientation and the coordinate volume acquires the factor $1/\det J$ at the node. Apply the [local tube integral](../papers/nodal-rank.md#3-identifying-the-relations-with-the-correct-row-weights). Interchanging the two blocks of size two preserves the volume sign, so the two contributions add at the origin. In particular every node is ordinary. The [link convention](../papers/nodal-blowup.md#4-two-numerical-consequences-in-dimension-four) may introduce one common factor if full parametrized tubes are used throughout.

Take $g=(b,a)^{\mathsf T}$. For either row of weights $m$, summing over its five nodes gives
$$
 \sum m=0,\qquad \sum m\,\xi=0,\qquad \sum m\,g=0.
$$
The two second moments, in the order $P_u,P_v$, are
$$
\begin{aligned}
 \sum m\,gg^{\mathsf T}
 &=\tfrac1{48}\operatorname{diag}(1,0),\quad
   \tfrac1{48}\operatorname{diag}(0,1),\\
 \sum m\,\xi\xi^{\mathsf T}
 &=-\tfrac1{48}\operatorname{diag}(1,1,0,0),\quad
   -\tfrac1{48}\operatorname{diag}(0,0,1,1).
\end{aligned} \tag{1}
$$
In particular the first pair of matrices separates the two missing diagonal terms with no mixed term.

## 3. Realizing all 486 models in a single motion

Take $s=t^4$ on the mixed curve. Use smooth coordinates on the family extending the centered coordinates of §1. The target expansion in each such chart is
$$
 Q_t(t\xi)=C t^4(R(\xi)+O(t)). \tag{2}
$$
With $Q_t=Q_0+t^2P_2+\cdots$ this only requires a prescribed two-jet for $P_2$ at each $p\in T$, with constant and linear terms zero and quadratic part $24C(u_1v_1+u_2v_2)$. The change of the fourfold by $t^4$ contributes no term of order four to the product there, since each vanishing factor starts in order two in the scaled coordinates.

The degree-36 system maps onto the values at $E$ and all two-jets at $T$ simultaneously. Indeed the [evaluation ranks](../checks/collision_model.py) are $h_{E\cup T}(15)=7290$ and $h_T(8)=486$. Prescribe the values first. For a selected $p\in T$ take a degree-15 separator on $E\cup T$ times the square of a degree-eight separator on $T$. This degree-31 form is a unit at $p$, zero on $E$ and zero to order at least three at the rest of $T$. The remaining five degrees supply all two-jets at $p$ by smoothness. In particular we can take $P_2$ zero on $E$.

Choose a linear right inverse for this interpolation. Introduce the following independent parameters, initially zero, adding the corresponding homogeneous forms times the powers of $t$ shown.

| Slot in the interpolation | Multiplier |
| --- | ---: |
| Value at each exclusive point | $t^2$ |
| Each of the four pure squares at a shared point | $t^2$ |
| Each of the four linear monomials at a shared point | $t^3$ |
| Constant at a shared point | $t^4$ |

All the other slots of a given control are zero. Allow also an arbitrary $t^5 S$ of degree 36. At an exclusive point solve the four critical point equations in a fixed local frame by the nonsingular Hessian. The resulting critical value is divisible by $t^2$. At a shared point first divide the scaled equation by $Ct^4$. At zero parameters its Hessians are invertible at the nine displayed points, so again solve for the critical points. All these operations are regular near the chosen solutions. At $t=0$ the Jacobian of the normalized critical values in the controls is block diagonal. Its exclusive part is the identity in the chosen frames. Each other block is evaluation of
$$
 1,\quad \xi_k,\quad \xi_k^2\quad(1\le k\le4)
$$
on the origin and the four opposite pairs, up to invertible scalings. Subtract the origin and take pair differences and sums to see invertibility. Critical point motions contribute nothing to these derivatives.

The implicit function theorem now solves the 11,178 critical value equations with the controls still zero at $t=0$. The construction works over an algebraic curve germ. For this use étale coordinates with the same two-jets as the logarithmic chart, obtained by truncation in regular parameters. The normalization by powers of $t$ is regular on the scaled charts, as seen by expanding in the ideal of their centers. Equivalently take the chart of the blowup with coordinates $\xi$ and parameter $t$. The critical point and value equations have the [invertible Jacobian required for an étale map](https://stacks.math.columbia.edu/tag/02GU). One can restrict to a curve or pass to a finite extension of its function field. In (2) the nine resulting branches have $\xi=\xi_{\rm model}+O(t)$ in scaled coordinates.

For a general choice there are no other singularities. Here are details accounting for the constrained controls. At a fixed nearby $t\ne0$ the derivative with respect to the free $S$ after solving the equations covers the space of degree-36 forms vanishing on the assigned nodes. In fact for such a direction the critical value derivatives before adjusting the controls are already zero, and $t^5$ is a unit. By §4 the assigned points impose independent conditions in degree 16. Thus at any outside point there is a degree-17 form through them nonzero at that point. To construct one, use a linear form vanishing there and avoiding the assigned points, then interpolate the requisite correction in degree 16. Multiplication by forms of degree 19 now supplies every first jet there. An extra singularity therefore cuts out five independent conditions on the family with a variable outside point of dimension four. Its projection misses a dense open in the parameter space. This dimension argument takes place on the open of the étale chart where the controls stay invertible. A general curve through the central solution meets this good open and has $t$ as a local parameter, for example by lifting a general line through its image. This proves existence with exactly the assigned nodes on a general fiber.

## 4. Evaluation ranks and the number of active nodes

Let $B_t$ be the set consisting of the 6,804 exclusive branches and the nine prescribed branches at every shared point, allowing other nodes elsewhere. Its moving evaluation ranks satisfy
$$
 h_{B_t}(13)\ge7776,\qquad h_{B_t}(14)\ge10254,\qquad
 h_{B_t}(16)=11178 . \tag{3}
$$
To obtain a lower bound take the following limits of rows. At a shared point keep the center value, the four first derivatives, and the four pure second derivatives along the axes of §1. Indeed, after subtracting the center, opposite differences divided by $2c_k t$ give the first derivatives. Opposite sums less twice the center divided by $c_k^2t^2$ give the second derivatives up to linear combinations of the first derivatives, which can be subtracted. Changing the local frame only adds lower-order rows and unit scalings. The base motion starts in order four. The exclusive values limit to ordinary evaluation. These operations give rows in the limit of the moving row spaces.

The [checker](../checks/collision_model.py) computes the ranks of these limiting rows modulo 97, with the [same cyclotomic reduction and character splitting](coupled-nodes.md#5-arithmetic-and-scope) as before. Use the smaller light index first, then its partners in the first and second matching, then the remaining index. The order and logarithmic directions are constant on each of the six diagonal orbits in $T$. For the monomial $X^e$ the additional rows are its value times
$$
 \sum e_j w'_j,\qquad
 \left(\sum e_j w'_j\right)^2+
 2h_2\left(e_0+e_1-\tfrac12\sum_{j=2}^5 e_j\right)
$$
in the corresponding local order, with $h_2$ evaluated on the axis. This computes (3) by nonzero minors. The nine rows at each point also identify the local flat limit of just these nine branches. Its dual is spanned by evaluation, first derivatives and the four pure second derivatives. These functionals are independent on local two-jets and exhaust the length nine. The local algebra is killed by $\mathfrak m^3$.

For the motion with exactly $B_t$, (3) implies that degree-72 evaluation is onto. Hence the [tube relation](coupled-nodes.md#3-a-lower-bound-from-interpolation-and-the-node-relation) forces every link coefficient to be zero. By the [comparison with a smooth exterior](../papers/nodal-rank.md#2-algebraicity-and-the-dimension-of-the-relations), the primitive image is zero.

In contrast, suppose a detecting motion has all of $B_t$ active in its degree-72 relation on $W$. Apply the [two Hilbert inequalities](coupled-nodes.md) to the independent subsets guaranteed by (3). In degrees 29 and 43 this gives
$$
 h_W(29)\ge 2\cdot10254,\qquad
 h_W(43)\ge 2\cdot10254+7776.
$$
Thus $|W|\ge48792$, requiring at least **37,614 other active nodes**. Every degree-56 form through the other active nodes must already vanish on $B_t$, by multiplication by degree-16 separators. These statements also hold for other nonzero link coefficients on the same nine branches.

## 5. Which local test succeeds, and which fails?

Use the classes of $P_u,P_v$ truncated in a large fixed transverse ball of the scaled model. Under the small node-preserving deformations of §3 their local link data persist. Indeed cut out disjoint Morse balls around the nodes. The remaining compact exterior between the cuts and the outer boundary varies by a proper submersion with boundary. Transport the plane chains there, then close toward the nodes by cones. This gives relative classes with boundary at the outer cut. No matching at different outer cuts follows from this argument.

In (2) the leading tube weights for either plane have the common factor $C^{-2}t^{-4}$ times the central volume density. This follows either from the Hessian or from $d^4(t\xi)/t^8$. In these coordinates
$$
 (G_i,G_j)=Ct^2\left(\frac b{4\alpha_i},\frac a{4\alpha_j}\right)+O(t^3),
 \qquad G_\ell=O(t^4)\quad(\ell\ne i,j).
$$
For the products $(G_iU)(G_jV)$ the first line of (1) now gives zero in the mixed block. On the first diagonal block the $P_u$ contribution, apart from the volume and common tube constants, is
$$
 \frac{U(p)V(p)}{48(4\alpha_i)^2}.
$$
This is exactly the single-quadric coefficient for $q_i$ oriented by its tangent ruling $v=0$, since $\det a_{uv}=48$. The $P_v$ calculation gives the corresponding coefficient for $q_j$, with $\det b_{uv}=48$. All other blocks vanish. The nonzero axis nodes have $\min_\ell\operatorname{ord}_t G_\ell=2$, Hessian determinant order eight, and displacement order one. They attain the equality missed by the [strict-order exclusion](coupled-nodes.md#4-a-quantitative-restriction-at-the-crossings).

Choose the two local multiples to reproduce the signed central link coefficients in these orientations. This is possible over $\mathbf Q$ because the single-node ruling classes are rational generators. Their absolute magnitudes are in ratio $3:4$ by the [marked combination](rational-primitive.md#4-a-starting-denominator-of-degree-36) and the equal torus multiplicities of the two factors. So the two origin contributions cannot cancel. Adding these local data supplies the missing shared-point part of every leading matrix entry in that test, including all 18 blocks. The exclusive part then cancels it by the central single-factor relations.

There is a different test in degree 36. Take forms $H,K$ vanishing on $T$ and apply the degree-72 relation to $HK$. In the scaled model $H=t\,dH_p(\xi)+O(t^2)$. Multiply the relation by $t^2$. The exclusive terms tend to zero. At each shared point the second line of (1) now gives a bilinear form of rank four on differentials, since both plane multiples are nonzero. These differentials can be prescribed independently. A squared degree-eight separator on $T$ times a linear form vanishing at the chosen point and a degree-19 factor nonzero there suffices. The resulting sum on $I_T(36)$ has rank $4\cdot486=1944$.

Consequently any extension with those particular local link vectors needs at least **1,944 other active branches with Hessian determinant order at least four** in the parameter of (2). Indeed each other summand has rank at most one and tends to zero after this rescaling if the order is less than four. Rank is bounded under finite limits of sums even with individual poles. For a further ramification of order $e$ replace four by $4e$. This refines the type of contribution needed among the 37,614 additional branches. The obstruction concerns these local choices. For bounds independent of the plane model see the [collision filtration](collision-bounds.md).
