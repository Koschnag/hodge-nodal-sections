# Finite pullbacks of nodal sections and the least degree of a surface

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** [The surface of degree 54](half-surface.md) · [Evaluation checks](../checks/cover_defect.py) · [Nodal rank calculation](../papers/nodal-rank.md) · [Sextic family](../papers/weighted-quadrics.md)

## 1. Statement

Let $Y=V(F,q)\subset\mathbf P^5_{\mathbf C}$ be a complete intersection of two smooth hypersurfaces of degrees $d\ge3$, $e\ge1$ with only ordinary double points on $Y$. Write $X=V(F)$, $\Sigma=\operatorname{Sing}Y$ and $N=|\Sigma|$. Let $\pi:\mathbf P^5\to\mathbf P^5$ be given by six degree-$m$ forms with no common projective zero, $m\ge1$. Use subscripts $m$ for inverse images and $H,H_m$ for the hyperplanes on the threefolds.

Assume $\pi$ is étale over $\Sigma$, both inverse-image hypersurfaces are smooth and $Y_m$ is smooth off $\pi^{-1}\Sigma$. These assumptions hold for a general tuple of forms. Indeed the universal evaluation from the source projective space times the open parameter space is smooth by variation of the coefficients at a point. Apply generic smoothness to the preimages of each of the two hypersurfaces, $Y\setminus\Sigma$ and the individual nodes. The maps are finite because $\pi^*\mathcal O(1)=\mathcal O(m)$ is ample, and flat by the graded decomposition below. Each node has $m^5$ reduced preimages and the singularities there are again nodes.

At chosen homogeneous representatives of the nodes put $dF_p=\lambda_p\,dq_p$ and $\Lambda=\operatorname{diag}(\lambda_p)$. Write $E_l$ for degree-$l$ evaluation, zero in negative degrees. Define
$$
 A_j=[E_{2d+e-6+j}\mid\Lambda E_{d+2e-6+j}],\qquad
 \delta_j=N-\operatorname{rank} A_j\qquad (j\ge0).
$$
Write $c_r=[z^r]\,(1+z+\cdots+z^{m-1})^6$, with $c_r=0$ outside its range.

**Proposed transfer formulas.** The defect of the pullback is
$$
 \boxed{b_4(Y_m)-1=\sum_{j=0}^5 c_{mj}\delta_j.}
$$
For node data under the hypotheses above, $\delta_j=0$ for every $j\ge1$. Thus $b_4(Y_m)=b_4(Y)$ and pullback induces an integral isomorphism
$$
 \mathrm{Cl}(Y)/\mathbf ZH\ \xrightarrow{\ \sim\ }\
 \mathrm{Cl}(Y_m)/\mathbf ZH_m .
$$
For each nonzero class modulo the hyperplane, the least degree of an effective representative is multiplied by $m^3$, and every minimizer upstairs is the pullback of a minimizer downstairs. This uses the full pair of evaluation blocks. Section 3 gives the geometric reason why the positive shifts vanish.

## 2. Splitting the evaluation map

Use the [defect formula of Kloosterman, Proposition 4.7](https://arxiv.org/pdf/1503.05420#page=7), see also [Cynk, Theorem 6 and §3](https://arxiv.org/pdf/1607.08106#page=4). The Cayley equation $uF+vq$ has a node over $p$ with coordinate $[1:-\lambda_p]$. The coefficient degrees in the evaluation formula are $2d+e-6,d+2e-6$. Thus $\delta_0=b_4(Y)-1$, as explained in [AJ, §2](../papers/nodal-rank.md#2-algebraicity-and-the-dimension-of-the-relations). Use the same formula upstairs with degrees $md,me$.

Let $S$ be the source polynomial ring. The six defining forms $\pi_i$ are a homogeneous system of parameters and a regular sequence. Choose homogeneous lifts $b_\nu$ of a basis of $S/(\pi_0,\dots,\pi_5)$. The number of lifts of degree $r$ is $c_r$. The $\pi_i$ are algebraically independent by dominance. Induction on degree gives generation of $S$ over $\mathbf C[\pi_0,\dots,\pi_5]$ by the lifts. Equality of Hilbert series gives freeness. Taking the degree components in one residue class modulo $m$ and sheafifying on the target gives
$$
 \pi_*\mathcal O(a)=
 \bigoplus_{r\equiv a\bmod m}\mathcal O\big((a-r)/m\big)^{c_r}.
$$
Equivalently, on each target coordinate chart localize at the corresponding $\pi_i$ and take the indicated degree. Each residue has total multiplicity $m^5$, by counting six exponents in $\{0,\dots,m-1\}$ with specified sum modulo $m$.

For a node representative $p$ choose each lift $x$ scaled to satisfy $\pi(x)=p$. By the chain rule its multiplier is exactly $\lambda_p$. After evaluation the basis change on the fiber is the matrix $(b_\nu(x))_{x,\nu}$ for the appropriate residue class. This matrix is invertible by the preceding bundle decomposition on the reduced fiber. For the two upstairs degrees $m(2d+e)-6$ and $m(d+2e)-6$ the residue is the same. In the chosen representatives the basis change is identical for both blocks and commutes with the multiplier, which is constant on that fiber. Different choices of lift scaling merely rescale the rows by common units.

The degrees of the lifts in this residue class are $r=6(m-1)-mj\ge0$. After the inverse row changes the two downstairs degrees attached to such a lift are
$$
 \frac{m(2d+e)-6-r}{m}=2d+e-6+j,\qquad
 \frac{m(d+2e)-6-r}{m}=d+2e-6+j .
$$
Grouping by basis vector therefore gives $c_r$ independent copies of $A_j$. Symmetry gives $c_r=c_{mj}$ and $0\le j\le5$. This proves the defect formula, including $m=1$.

The same linear algebra applies if one appends $\Lambda^{-1}E_{3d-6+j}$ downstairs and uses its counterpart of degree $3md-6$ upstairs. The difference of the enlarged and original ranks transforms by the same weighted sum. Its interpretation as the dimension of a primitive image uses the additional argument of [AJ](../papers/nodal-rank.md). No use of that interpretation is needed below.

## 3. Why the first shifted evaluation is always onto

There is a useful constraint on actual node data. The split matrix of §2 can have a positive first shifted defect on abstract point configurations. For the geometric hypotheses of §1 this cannot occur.

Choose general linear coordinates on the target and use coordinatewise squaring in these coordinates. This is an admissible map with $m=2$. Indeed the nodes avoid the coordinate hyperplanes and every coordinate stratum is transverse to $X$, $V(q)$ and the smooth locus of $Y$, by successive general hyperplane sections. At any source point the differential of squaring maps onto the tangent space to the target stratum determined by the zero coordinates. Thus the pulled-back equations are smooth of the required codimension off the lifted nodes. For each coordinate the ramification divisor $R_i=Y_2\cap\{x_i=0\}$ is smooth, avoids the nodes and is fixed pointwise by the corresponding sign change.

The affine threefold $Y_2\setminus R_i$ has zero ordinary $H^4$ by the [Andreotti–Frankel–Hamm theorem, including singular affine varieties](https://arxiv.org/pdf/2505.01906#page=1). A tubular neighborhood of $R_i$ lies in the smooth locus. Excision and Thom give an exact sequence with rational coefficients
$$
 H^2(R_i)\longrightarrow H^4(Y_2)\longrightarrow H^4(Y_2\setminus R_i)=0 .
$$
The first map is equivariant for that sign change, which preserves the complex normal orientation. It follows that the sign change acts trivially on $H^4(Y_2)$. The sign changes generate the entire deck group $G=(\mathbf Z/2)^6/\langle(1,\ldots,1)\rangle$.

The quotient is $Y$, including over the branch locus. Indeed the map is finite with fibers the $G$-orbits and $Y$ is normal. Rationally $H^4(Y)=H^4(Y_2)^G$. One way to see this is that a finite proper map has zero higher direct images of the constant sheaf by proper base change. On each stalk the invariant functions on the fiber are precisely the constants, and the averaging idempotent splits off this summand. Thus $b_4(Y_2)=b_4(Y)$.

Using the weights for $m=2$ in §2 now gives
$$
 \delta_0=\delta_0+15\delta_1+15\delta_2+\delta_3 .
$$
All summands are nonnegative, so $\delta_1=0$. Multiplying by a linear form nonvanishing at the finite node set then gives $\delta_j=0$ for every $j\ge1$. In particular the defect formula for **any** admissible $\pi$ reduces to $b_4(Y_m)=b_4(Y)$. Only the proof of vanishing used a Galois map.

This also gives a necessary test for a proposed weighted node set. The two evaluation blocks one degree above the defect calculation must together have full row rank, regardless of the initial defect. No separate surjectivity of either block is implied in general.

## 4. The integral step

We spell out the lattice argument because equality of Betti numbers alone would allow an index. As in [the divisor computation](half-surface.md#4-the-integral-divisor-class-group), the blowup of the nodes and the exponential sequence identify $\mathrm{Cl}(Y)$ with $H_4(Y,\mathbf Z)$. The same vanishing works for these degrees by [AJ, §2](../papers/nodal-rank.md#2-algebraicity-and-the-dimension-of-the-relations). Restriction to the exceptional quadrics gives the ruling differences $\Delta_p$, with common kernel $\mathbf ZH$. These assertions apply to both threefolds.

The image of the ruling differences in $\mathbf Z^\Sigma$ is saturated. Here are details of the identification with the [link calculation](invariant-lattice.md). Let $U$ be the compact exterior of small nodal neighborhoods, $L=\partial U$ the disjoint union of links. The map
$$
 H_4(Y,\mathbf Z)\longrightarrow H_3(L,\mathbf Z)\longrightarrow H_3(U,\mathbf Z)
$$
is exact at the middle by Mayer–Vietoris, since the deleted neighborhoods are cones. On the resolution a link is the normal circle bundle of an exceptional quadric $E$. The boundary map from $H_2(E,\mathbf Z)$ onto $H_3(L_p,\mathbf Z)$, via the Thom isomorphism for the disk bundle, has kernel generated by $(1,1)$, the normal Euler class up to sign and duality. Indeed $H_3(E)=0$ and the map from $H_4(E)$ is intersection with that Euler class. Restricting a lifted divisor to $E$ and applying this boundary gives exactly its link class. Thus the middle coordinates are the ruling differences up to the choice of sign.

By Poincaré–Lefschetz duality and collapse,
$$
 H_3(U,\mathbf Z)\simeq H^3(U,L;\mathbf Z)
 \simeq H^3(Y,\Sigma;\mathbf Z)\simeq H^3(Y,\mathbf Z).
$$
This is torsion-free because $H_2(Y,\mathbf Z)=\mathbf Z$ by comparison with a smoothing as in [the integral link proof](invariant-lattice.md). Exactness proves saturation.

Pullback on Weil classes can be taken on the smooth open and extended across the finite omitted set. At each lifted node it duplicates the local difference, orienting the two rulings using the local isomorphism. Consequently the map modulo hyperplanes is injective. The two lattices have equal rank by §3. An integral vector upstairs therefore lies rationally in the repeated downstairs subspace. Reading off one lift per node yields an integral vector in the rational span of the downstairs lattice. Saturation downstairs puts it in that lattice, proving surjectivity.

## 5. Exact sections and least degrees

For any Weil divisor $D$ on $Y$ and integer $a$ one has
$$
 h^0(Y_m,\mathcal O(\pi^*D+aH_m))=
 \sum_{r\equiv a\bmod m} c_r\,
 h^0(Y,\mathcal O(D+((a-r)/m)H)).
$$
The divisorial sheaves are reflexive. Restrict to the smooth open downstairs and its preimage, use finite base change and the projection formula with the bundle decomposition of §2, then extend sections across the nodes by normality. This proof includes non-Cartier $D$.

Fix a nonzero class modulo $H$. There is an effective representative after sufficiently large twist, so a least degree exists. Every corresponding divisor class upstairs can be written $\pi^*D+tH_m$ with $0\le t<m$ by §4 and $\pi^*H=mH_m$. It is effective precisely when $D$ is effective up to linear equivalence. Indeed $c_t>0$ and the other summands involve only $D-jH$ for positive $j$. Since $\pi$ has degree $m^5$ and $H_m^3=m^2de$,
$$
 \deg(\pi^*D+tH_m)=m^3\deg D+t m^2de .
$$
The least degree thus requires $t=0$ and a minimizing $D$. Then every lower twist has zero sections and the only remaining summand is the single degree-zero basis element, which can be chosen to be 1. So all minimizing divisors are actual pullbacks. The same result follows for the minimum over all nonzero classes whenever such classes exist.

## 6. Application in unbounded degree

Use the [coefficient-ten equations and $W=W_+$](half-surface.md). The base threefold has $432$ nodes, $\delta_0=1$ and $\delta_1=0$. For every $m\ge1$ and admissible $\pi$, the conclusions are
$$
 \begin{aligned}
 \#\operatorname{Sing}Y_m&=432m^5,\qquad b_4(Y_m)=2,\\
 \mathrm{Cl}(Y_m)&=\mathbf ZH_m\oplus\mathbf ZW_m,\qquad W_m=\pi^*W,\\
 \min\{\deg D:D\ge0,\ [D]\notin\mathbf ZH_m\}&=54m^3 .
 \end{aligned}
$$
The total minimum implies that $W_m$ is an integral divisor cycle. Its scheme pullback is also integral. Indeed finite flat pullback of the unmixed ideal has no embedded components, by going down and preservation of nonzerodivisors under flat extension. Equivalently, on affine opens over $W$ the finite flat algebra injects into its generic fiber, a field by the multiplicity-one and single-component conclusion. For $m=2$ this gives 13,824 nodes and a degree-432 surface on a degree-twelve fourfold.

Every smooth member
$$
 X_{m,B}=V(F(\pi)+q(\pi)B),\qquad \deg B=4m ,
$$
has a nonzero primitive rational Hodge class given by the primitive part of the same $W_m$. For $B=0$ the class is the flat pullback of the base class. The primitive part is preserved since $\eta$ pulls back to $m\eta_m$ and the intersection pairing on pulled back classes scales by $m^5$. It is nonzero by the degree-54 plane test. In the connected smooth parameter locus the class of the fixed surface is flat, since its inclusions are homotopic in a local differentiable trivialization. The ambient class is flat as well. This gives the lower bound two everywhere for the rational middle Hodge rank including the ambient direction.

For **very general** $B$ one has precisely
$$
 \mathrm{Hdg}^4(X_{m,B},\mathbf Q)=
 \mathbf Q\eta_m^2\oplus\mathbf Q[W_m].
$$
Indeed $Y_m$ is the complete intersection of a smooth degree-$2m$ hypersurface with a degree-$6m$ hypersurface and has only isolated singularities. The full degree-$6m$ system through it consists of $cF(\pi)+q(\pi)B$ by its homogeneous ideal, with $c=0$ excluded for smooth members. Since $6m>\max(2m,5)$, [Di Gennaro and Franco, Theorem 1.2](https://arxiv.org/pdf/math/0605341#page=3) gives surjectivity from the space of algebraic surface classes of $Y_m$ for a general member. Their [Corollary 1.6](https://arxiv.org/pdf/math/0605341#page=6) gives the rational Hodge conjecture there. Together these give the upper bound $b_4(Y_m)=2$ for very general members. This last step is an application of an existing theorem.

The family fixes a special support. This gives neither an upper bound of two on special members nor a procedure for finding the support of an arbitrary Hodge class. The degree minimum concerns divisors on $Y_m$, without any lower bound for surfaces elsewhere on a fourfold.

## 7. Reproduction and limits

Run `python3 -B checks/cover_defect.py`. It tests the graded dimensions through $m=12$ and compares direct and split evaluations on a separate finite-field example. Eight points on a line lift to 256 points under coordinate squaring. For $(d,e)=(3,2)$ the four shifted pairs of defect and rank increment are $(3,3),(2,2),(1,1),(0,0)$. Weights $1,15,15,1$ give $(48,48)$, also computed directly modulo 1009. This fixture tests the splitting on abstract data. Its positive first shifted defect violates the necessary condition of §3 for actual nodes in characteristic zero. The [base calculations](../checks/nodal_rank.py) check the actual sextic ranks. The geometric conclusions require the proofs above.
