# Supplement A. Moving complete intersections by skew matrices

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** This note gives a sufficient bound for a prescribed algebraic subspace. It leaves the general rational Hodge conjecture open. All varieties are over $\mathbf C$ and cohomology has rational coefficients. No priority claim is made.

## 1. Statement

Let $X=V(F)\subset\mathbf P^{2p+1}$ be smooth of degree $d$, with $p,d\ge2$, and write $h$ for the hyperplane class. Let $P$ denote the middle primitive part, with projection $\pi_P$ along $hH^{2p-2}(X)$. For a divisor $D$ with at worst ordinary double points, let $f$ be the map from the blowup of its nodes to $X$. Set

$$
W(D)=\pi_P f_*H^{2p-2}(\widetilde D),\qquad
\delta(D)=b_{2p}(D)-b_{2p-2}(X).
$$

**Proposition 1.** Suppose $W\subset P$ has a basis of primitive projections of $r$ classes of $p$-dimensional complete intersections in the ambient projective space contained in $X$. For the $i$th complete intersection with equation degrees $e_{ij}$ put

$$
s_i=\min_j\min(e_{ij},d-e_{ij}).
$$

For every integer $m\ge1+\sum_i(d-s_i)$ there is a divisor $D\in |mh|$ with at worst ordinary double points, $W(D)=W$ and $\delta(D)=r$. In particular $m\ge 1+r(d-1)$ suffices, independently of $p$.

**Corollary 2.** On every smooth Dwork sextic fourfold, the space $W_{\rm pure}$ of [Note III, pp. 6–7](simultaneous.pdf) can be realized with defect exactly 1170 for **every $m\ge4681$**. This improves the sufficient bound 5851 in that note. These bounds do not assert minimality or specify a polynomial of least degree.

## 2. The moving construction

Work with one basis element. Saturation of the homogeneous complete intersection ideal gives $F=\sum_{j=1}^{p+1}f_jg_j$. Every partner is nonzero of positive degree. Indeed a nonzero constant partner makes the cycle a complete intersection on $X$ with zero primitive projection. With no such constants, a missing term would leave at most $2p$ positive-degree factors in the expression for $F$, with a common projective zero singular on $X$. All $2p+2$ forms together have no projective zero, again by smoothness. Thus in the polynomial ring they are a homogeneous system of parameters and a regular sequence in every order.

Exchanging the two members of one pair negates the primitive class. Intersect $X$ with the other $p$ chosen equations. The remaining equation is a product, whose divisor is the sum of the two divisors, with multiplicities. Their sum has ambient class. This argument also applies if a complete intersection is singular or nonreduced. Choose the smaller degrees $u_j=\deg f_j\le d/2$ by exchanges. These exchanges only change a basis by signs.

Take the affine parameter space of skew matrices $A$ with independent entries

$$
A_{ij}\in H^0(\mathbf P^{2p+1},\mathcal O(d-u_i-u_j)),\quad i<j.
$$

Put $q=g+Af$ using column vectors. Then $\sum f_jq_j=F$ identically. The joint zero set of $f,q$ is empty, so the regular sequence argument applies again. In particular

$$
Y_A=V(q_1,\ldots,q_{p+1})\subset X
$$

is an ambient complete intersection of dimension $p$, disjoint from $Z=V(f)$, for every $A$. Exchanging all $p+1$ pairs shows that $\pi_P[Y_A]=(-1)^{p+1}\pi_P[Z]$. The ideal of $Y_A$ on $X$ is generated in twist $a=\max_j(d-u_j)=d-s$ by its displayed equations multiplied by forms of complementary degrees.

**Smoothness and simultaneous choices.** On $U=X\setminus Z$ the contraction by $f$ from $\bigoplus_j\mathcal O_X(d-u_j)$ to $\mathcal O_X(d)$ is surjective. Its kernel is a rank $p$ bundle. The $q$ form an affine system of sections of that kernel. At a point with $f_k\ne0$, varying just the entries $A_{ik}$ for $i\ne k$ prescribes all components other than the $k$th. The remaining component is forced by the relation. This uses precisely $d-u_i-u_k\ge0$, including degree zero. Thus the incidence scheme is smooth of codimension $p$ in $U$ times parameter space. There are no omitted points above $Z$.

For any subset of the chosen cycles use independent matrices and intersect the corresponding open sets. The same argument for the direct sum gives smooth incidence of codimension $p$ times the size of the subset, or empty incidence. Generic smoothness in characteristic zero and dimension counting give smooth individual fibers, transverse pairwise intersections and empty triple intersections for one common general choice. Each smooth $Y_A$ is connected since a positive-dimensional projective complete intersection has $H^0(\mathcal O_{Y_A})=\mathbf C$ by the Koszul resolution.

Apply the support lemma of [Note III, p. 2](simultaneous.tex) with these twists $a_i$. Its extra degree makes the line bundle on the simultaneous graph very ample. The lemma gives the stated equality of subspaces and of defect and rank. For $r=0$ take a smooth section and use weak Lefschetz and duality. This proves Proposition 1.

## 3. Replacing linear factors by triples

Write the Dwork equation as $\sum x_i^6-6t\prod x_i=0$, with $t^6\ne1$, and denote the six coordinates by $a,b,c,d,e,f$ in this section. Put $D_1=a^3-b^3$, $D_2=c^3-d^3$, $u=ab$, $v=cd$, $w=ef$, $M=u+v+tw$. The identity underlying families B and V is

$$
F_t=(D_1+\mathrm iD_2)(D_1-\mathrm iD_2)
+ M\,2(u^2+v^2+t^2w^2-uv-tw(u+v))
+ e^6-2t^3e^3 f^3+f^6 .
$$

The last binary form has six distinct linear factors $L_j$ since its quadratic in $(e/f)^3$ has two distinct nonzero roots. For each subset $T$ of size three take the first equations $D_1+\mathrm iD_2,M,\prod_{j\in T}L_j$, with the complementary cubic as last partner. In the Chow group the resulting surface has class $y_T=\sum_{j\in T}x_j$, where $x_j$ denotes the surface with last equation $L_j$. Indeed one cuts the fixed ambient complete intersection of the first two equations by a product of nonzerodivisors. All summands are supported on $X$, and the equality is an equality of cycles with multiplicities.

Every B surface in the construction is one such triple. Every V surface can be recovered over $\mathbf Q$, since for each $i$

$$
\sum_{T\ni i}y_T=6x_i+4\sum_j x_j,\qquad
\sum_T y_T=10\sum_j x_j .
$$

The incidence Gram matrix has diagonal 10 and off-diagonal 4. In fact $\sum_jx_j$ has zero primitive projection since it is the intersection of $X$ with the first two equations. The formulas hold after each of the permutations and diagonal transports of Note III. For diagonal changes that alter $t$, perform the factorization at the transformed parameter and pull back the whole identity. Thus the enlarged list of triples has precisely the same span as the corresponding list of all single factors. The extra single factors are already among the allowed choices in V, obtained by changing the sixth root at the Fermat point and transporting it. Equivalently, at zero they are diagonal translates, and the transported classes stay in the same flat subspace.

Replace the full B and V lists by these triples and keep U and W. The span is still the specified 1170-dimensional space by the character and transport calculation of Note III. Extract an independent sublist over $\mathbf Q$. One can first take the original 360 B, 90 U and 360 W classes, then extend by 360 triples. All resulting multidegrees are $(3,2,3)$ or $(2,2,3)$, so every $s_i=2$. Proposition 1 gives

$$
1+1170(6-2)=4681 .
$$

The invariant primitive $(2,2)$ line is still outside this construction, also for $t=5/3$. The algebraicity and rationality questions for that line are separate.

## 4. Checks and dependencies

[The exact Python check](../checks/residual.py) computes the incidence identities, tests the six factors, expands the skew cancellation and checks the Fermat supports in characteristic zero. [Lean](../checks/Residual.lean) checks the finite recovery and numerical budget. Neither program proves the geometric arguments. The earlier inputs are [Note III](simultaneous.tex), [Villaflor Loyola on complete intersection periods](https://arxiv.org/abs/1812.03964) and the [Dwork constructions cited there](https://rstation.ai/r/hodge_conjecture/posts/163). The simultaneous support lemma refines the nodal method of [Thomas](https://arxiv.org/abs/math/0212216).
