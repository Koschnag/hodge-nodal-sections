# A dimension count for equinodal families of detecting divisors, tested on planes

**24 December 2026 · AI-assisted working note, unrefereed.** Base revision [6f8b070](https://github.com/Koschnag/hodge-nodal-sections/commit/6f8b070ee0bca3318e5da159f375073a13659f70) of `research/claude`. The work started from that revision and was committed on top of [73e7435](https://github.com/Koschnag/hodge-nodal-sections/commit/73e74350dd192fd8cab00dad7bd6bad6b46fca10), which changes only `research/automatic-round.md`, together with the companion note [cubic link defect](cubic-link-defect.md) from the same session. The repository owner proposed the criterion in §1 and asked for a critical test. Claude wrote this note in a Claude Code session running Opus 5.6. The review is recorded in §9. *Local claim* marks arguments of this note. *Cited* marks repository notes, themselves unrefereed, and published results. **Scope.** The criterion presupposes a seed that already carries the class by an algebraic cycle. It is a variational statement about spreading detection along a Hodge locus, not the existence step of the Hodge conjecture. All tests concern cubic fourfolds, where the Hodge conjecture is known [Zucker 1977]. No novelty is claimed.

[Detection in families §§2–3](detection-in-families.md) · [Marked motion §2](marked-motion.md) · [Cubic link defect](cubic-link-defect.md) · [Checks](../checks/equinodal_count.py)

## Summary

1. **The criterion is correct as a conditional statement, with one sharpening (Proposition 1).** The equinodal incidence maps into the *simultaneous* Hodge locus $B_\Gamma$ of the whole lattice $\Gamma$ carried by the seed, not only into the Hodge locus $B$ of $\alpha$. So the inequality reads $q-h\ge c_\Gamma\ge c$. Equality $q-h=c$ gives local dominance over $B$, and then also $B_\Gamma=B$. The criterion is equivalent to a statement about the *fibre excess* $e_0=\dim I_0-(N-k)$: always $e_0\ge c_\Gamma$, and $e_0=c_\Gamma$ forces dominance onto $B_\Gamma$.
2. **Support seeds force $h=0$ (Lemma 2).** If all nodes lie on a surface $S\subset D_0$ and no section of $L|_S$ vanishes on them, the divisors through $S$ fill the fibre after the $r$ solvable equations are removed. So $h=0$ and $e_0=q$.
3. **Planes (Proposition 3).** For a plane in a cubic fourfold, $q(m)=1+\binom{m-1}2$, $h=0$ and $c=1$. The criterion in its Krull form ($q-h$ against $c$) is conclusive exactly for $m=1,2$, where it recovers the known fact that the construction dominates $C_8$. For every $m\ge3$ that form is inconclusive, with slack $\binom{m-1}2=h^0(K_X\otimes L|_\Pi)$. At $m=3$: $k=12$, $r=10$, $q=2$, $h=0$, $c=1$.
4. **Triangle (Proposition 4).** The seed carries a primitive lattice of rank $3$, so the image lies in a locus of codimension $3$. That locus is strictly smaller than the codimension-one Hodge locus $C_{20}$ of the signed sum $v=\Pi_1+\Pi_2-\Pi_3$. At $m=3$: $q=6$, $h=0$, with slack $3$ against $\Gamma$ and $5$ against $v$.
5. **Obstruction (Proposition 5).** For a rigid smooth support $S$ in high degree, $q=h^1(N_S)-h^2(N_S)+h^0(K_X\otimes L|_S)$. This grows with $L$ while $c$ is fixed, so for each such $S$ the count is inconclusive in all degrees $m\ge m_1(S)$.
6. **Degree three: a sharper first-order test (Proposition 6, conditional on unobstructedness of the small resolution).** At $m=3$ the seed is a nodal Calabi–Yau threefold. If its small resolution has unobstructed deformations, $I$ is smooth of dimension $n+N-r-\rho$, where $\rho$ is the first-order rank of the base equations. Then $\rho\ge c_\Gamma$, and $\rho=c_\Gamma$ gives local dominance onto $B_\Gamma$. This holds for the plane ($\rho=1$) and the triangle ($\rho=3$), a consistency check only. The Krull form is never conclusive at $m=3$, since $e_0\ge\delta+c_\Gamma$. In every degree the Krull bound is sharp iff the embedded locally trivial obstruction space $H^1(N'_{D_0})$, of dimension $q-\rho$, vanishes.

## 1. The criterion

Let $(T,t_0)$ be a smooth germ of dimension $n$, with no Hodge condition imposed, over which a smooth family of fourfolds $X_t$ and a relative line bundle $L$ are given. Suppose $h^0(L_t)=N+1$ is constant, and write $P\to T$ for the projective bundle of $|L_t|$. Let $\alpha\in H^4(X_{t_0},\mathbf Q)_{\rm prim}$ be a nonzero Hodge class, transported flatly, and let $B\subset T$ be its reduced irreducible local Hodge germ, of codimension $c$. The criterion has five steps.

* **Seed.** Let $D_0\in|L_{t_0}|$ be globally $k$-nodal. Let $f:\hat Y_0\to X_{t_0}$ be its blowup at the nodes, and assume $\alpha=(f_*y)_0$ for some $y\in H^2(\hat Y_0,\mathbf Q)$.
* **Incidence.** Let $I\subset P$ be the germ at $(t_0,D_0)$ of the **equinodal incidence**, the pairs $(t,D)$ such that $D$ has $k$ nodes near those of $D_0$.
* **Counts.** Let $r$ be the rank of the evaluation of $H^0(L_{t_0})$ at all $k$ nodes, and put $q=k-r$. Assume that at fixed base the $q$ remaining equations, in $N-r$ free variables, generate an ideal of height $\ge h$.
* **Conclusion claimed.** $\dim I\ge n+N-k$ and $\dim I_0\le N-r-h$. A slice by $N-r-h$ generic vertical linear equations through the seed has isolated central fibre, and its image in $T$ has dimension $\ge n-q+h$. If the image lies in $B$, then $q-h\ge c$, and equality forces local dominance.
* **Globalization.** Pass to the closed detecting locus of [detection in families §2](detection-in-families.md).

**Proposition 1 (local claim; checks the criterion, with a sharpening).** Let $\Gamma\subset H^4(X_{t_0},\mathbf Q)_{\rm prim}$ be the image of $y'\mapsto(f_*y')_0$ on all of $H^2(\hat Y_0,\mathbf Q)$, and $B_\Gamma\subseteq B$ its simultaneous Hodge germ, of codimension $c_\Gamma\ge c$. Assume $h^{2,0}(\hat Y_0)=0$. Then:

(a) the image of $I$ in $T$ lies in $B_\Gamma$, and along $I$ the divisor $D$ detects the transport of $\alpha$;

(b) every component of $I$ through the seed has dimension $\ge n+N-k$;

(c) with $e_0=\dim I_0-(N-k)$, the image of $I$ has dimension $\ge n-e_0$. Hence $e_0\ge c_\Gamma$. If $e_0=c_\Gamma$, the image is an irreducible component of the germ $B_\Gamma$, and all of it when $B_\Gamma$ is irreducible;

(d) after $r$ equations are solved, $e_0\le q-h$. So $q-h\ge c_\Gamma\ge c$, and equality $q-h=c$ gives image $=B=B_\Gamma$;

(e) if the family is algebraic and $\alpha$ is defined on a component $Z$ of the marked Hodge locus of [detection in families §3](detection-in-families.md) whose germ contains $B$, then local dominance implies $B_m\supseteq Z$.

*Proof.* (a) Over $I$ the nodes form $k$ disjoint sections, by the Morse lemma with parameters, since the Hessians are invertible. Blowing them up gives a smooth proper family $\hat Y\to I$, locally trivial near the exceptional quadrics. So $H^2(\hat Y_s,\mathbf Q)$ is a local system, and the Gysin map $f_{s*}$ and the primitive projection are flat. Since $h^{2,0}=0$ is constant, every transported $y'_s$ is of type $(1,1)$. Hence $(f_{s*}y'_s)_0$, the flat transport of $(f_*y')_0$, is Hodge for every $y'$, and $t\in B_\Gamma$. For ample $L$, Kodaira vanishing and rational singularities give $h^{2,0}(\hat Y)=h^2(\mathcal O_D)=h^{2,0}(X)$. So the hypothesis holds exactly when $h^{2,0}(X)=0$, for instance for cubic fourfolds. If $h^{2,0}(X)\ne0$ (abelian or hyperkähler fourfolds), $y_s$ can acquire a $(2,0)$-part with nonzero image, and the inclusion into $B$ becomes a genuine extra hypothesis. Restricting to $I\times_TB$ then costs $c$ in the Krull bound, and dominance would need $e_0=0$. Three conventions apply. If $I$ is singular, use the local system over $I_{\rm red}$. Take primitive parts with respect to a flat polarization. The irreducibility of $B$ is a hypothesis; without it, $B_\Gamma$ lies in some branch. Detection: $\langle\alpha_s,f_{s*}y_s\rangle=\int\alpha_s^2\ne0$ by Hodge–Riemann, so $\alpha_s|_{D_s}\ne0$.

A single nonzero pairing $\langle\alpha,f_*y\rangle\ne0$ would put the image only in the Hodge locus of $(f_*y)_0$, not of $\alpha$. This is the point made by the owner.

(b) Near each node there is a unique critical point $x_i(t,D)$ of the local equation, and $I=\{v_1=\cdots=v_k=0\}$ for the critical values $v_i$. Globally, $D$ near $D_0$ has no singularity away from the nodes by properness. Krull's height theorem in the Noetherian local ring of the smooth germ $T\times\mathbf C^N$ gives the bound (the owner cites Stacks Project Tag 00OM; not consulted).

(c) Choose a linear subspace $\Lambda$ of codimension $\dim I_0$ in the vertical directions, generic through the seed, so that $\Lambda\cap I_0$ is the seed. The slice $I\cap(T\times\Lambda)$ has every component through the seed of dimension $\ge n+N-k-\dim I_0=n-e_0$. Its projection has an isolated fibre, so it is finite, and its image is an analytic germ of the same dimension. By (a) that image lies in $B_\Gamma$, of dimension $n-c_\Gamma$. If $e_0=c_\Gamma$, the image is an analytic subgerm of $B_\Gamma$ of full dimension. So it is an irreducible component of $B_\Gamma$, and all of $B_\Gamma$ when that germ is irreducible, for instance when it is smooth, as for cubic fourfolds (§2).

(d) Since $D_0$ is singular at the nodes, $\partial v_i/\partial D(\sigma)=\sigma(x_i)$. So the section-direction Jacobian is the evaluation of $H^0(L_{t_0})$ at all nodes, of rank $r$. Solve $r$ equations for $r$ section coordinates by the implicit function theorem. Then $I_0$ sits in $\mathbf C^{N-r}$, cut out by the remaining $q$ equations, and $\dim I_0\le N-r-h$, so $e_0\le q-h$. With (c), $q-h\ge e_0\ge c_\Gamma\ge c$. If $q-h=c$, then all of these are equal, and (c) gives image $=B_\Gamma=B$.

(e) The set $B_m$ is Zariski closed ([detection in families §2](detection-in-families.md), cited). It contains a Euclidean open subset of the irreducible variety $Z$, namely the points of $B$ off the other branches of the germ. So it contains $Z$. ∎

So the criterion holds as stated, but its natural target is $B_\Gamma$. If the seed carries more than $\alpha$, equality with $c$ is impossible unless $c_\Gamma=c$.

## 2. Hodge-locus codimensions on cubic fourfolds

The derivative of the period map, $H^1(T_X)\to\operatorname{Hom}(H^{3,1},H^{2,2}_{\rm prim})$, is an isomorphism onto $H^{2,2}_{\rm prim}$ after evaluation on a generator of $H^{3,1}$. In Griffiths' residue description it is multiplication $R_3\times R_0\to R_3$ in the Jacobian ring [Hassett, §2, cited]. So for a rational primitive sublattice $\Gamma$ of rank $\ell$, the Hodge germ $B_\Gamma$ is smooth of codimension $\ell$ in the local moduli space. The same holds in any parameter germ $T$ that submerses onto the local moduli space, for example the space of cubic forms. For a plane, $c=c_\Gamma=1$, and $B$ is the germ of $C_8$. For the triangle of [cubic link defect §4](cubic-link-defect.md), the carried lattice is spanned by the primitive parts of $\Pi_1,\Pi_2,\Pi_3$. The Gram matrix of $\langle h^2,\Pi_1,\Pi_2,\Pi_3\rangle$ has determinant $48$, so the planes contribute rank $3$, and $c_\Gamma=3$ when the link lattice has rank $3$ (Proposition 4). The signed sum $v=\Pi_1+\Pi_2-\Pi_3$ has $d_v=3\cdot7-1^2=20$, and its Hodge germ is a branch of $C_{20}$ through $X$, with $c_v=1$.

## 3. Support seeds force $h=0$

**Lemma 2 (local claim).** Suppose $D_0\supset S$ for a smooth surface $S$, all nodes lie on $S$, and they form the reduced zero scheme $\Sigma$ of the normal derivative $\sigma\in H^0(N^\vee_{S/X}\otimes L)$. Suppose also that $H^0(L)\to H^0(L|_S)$ is onto and $H^0(\mathcal I_{\Sigma/S}\otimes L)=0$. Then $r=h^0(L|_S)$, the germ of $|\mathcal I_S\otimes L|$ at $D_0$ lies in $I_0$ and has dimension $N-r$, and so $h=0$ and $e_0=q$.

*Proof.* The evaluation factors through $H^0(L|_S)$, injectively on $\Sigma$, so $r=h^0(L|_S)$ and $\dim|\mathcal I_S\otimes L|=N-h^0(L|_S)=N-r$. Divisors near $D_0$ that contain $S$ are singular exactly on the zero scheme of their normal derivative. It deforms the reduced $\Sigma$, with no other singularities nearby, so these divisors lie in $I_0$. After the $r$ equations are solved, $I_0$ lies in $\mathbf C^{N-r}$ and contains an $(N-r)$-dimensional germ. So it is all of $\mathbf C^{N-r}$, and the $q$ remaining equations vanish identically at fixed base. ∎

The same argument applies to the singular support $T$ of a triangle. Every $D\supset T$ is singular at the vertices, because $T_v\Pi_k+T_v\Pi_l=T_vX$, and nondegeneracy there is an open condition. So the germ of $|\mathcal I_T\otimes L|$ at $D_0$ again lies in $I_0$.

In particular, initial forms at fixed base carry no information for such seeds: there is nothing to compute.

## 4. Planes

**Proposition 3 (local claim, with exact checks for $m\le4$).** Let $\Pi$ be a plane in a smooth cubic fourfold, $L=\mathcal O_X(m)$, and $D_0$ general in $|\mathcal I_\Pi\otimes L|$. Then $k=m^2+3$, $r=\binom{m+2}2$, $h=0$ and
$$q(m)=1+\binom{m-1}2=h^1(N_{\Pi/X})+h^0(K_X\otimes L|_\Pi),\qquad c=c_\Gamma=1 .$$
The criterion in its Krull form is conclusive exactly for $m\in\{1,2\}$. There it gives local dominance of the plane-section construction over $C_8$, a known fact used here as a positive control. For $m\ge3$ that form is inconclusive, with slack $q-h-c=\binom{m-1}2$. At $m=3$ the sharper first-order test of Proposition 6 applies instead.

*Proof.* Nodality of a general $D_0$ is shown as in [cubic link defect, Proposition 3](cubic-link-defect.md), with one plane and any $m\ge1$. There $\Sigma$ is the degeneracy scheme of a $2\times3$ matrix with rows of degrees $2$ and $m-1$. By Hilbert–Burch its ideal is generated in degree $m+1>m$, so no plane form of degree $m$ vanishes on $\Sigma$. Then $r=\binom{m+2}2$, and Lemma 2 gives $h=0$. Further $k=c_2(N^\vee(m))=m^2+3$, and $m^2+3-\binom{m+2}2=1+\binom{m-1}2$. For the second expression use the Koszul sequence $0\to\det N\otimes L^{-1}\to N\to\mathcal I_\Sigma\otimes L\to0$ on $\Pi$, with $h^0(N)=h^2(N)=0$, $h^1(N)=1$ (from $\chi(N)=-1$) and $h^2(\mathcal O_\Pi(-m))=h^0(\mathcal O_\Pi(m-3))$. Equality $q=c$ holds iff $\binom{m-1}2=0$, i.e. $m\le2$. ∎

[The check](../checks/equinodal_count.py) computes $(k,r,q,\rho)$ exactly. For $m=1$ it uses the globally nodal hyperplane section of the companion note, with four nodes. For $m=2,3,4$ it uses explicit sections whose nodes on the plane are certified reduced; global nodality of these particular sections is not certified. The counts transfer to a general $D_0$ as in [cubic link defect, Theorem 4(b)](cubic-link-defect.md). $k$ and $r$ are the same for every $D_0$ with reduced $\Sigma$, by Hilbert–Burch, and $\rho\ge$ the computed value is an open condition. The results are $(k,r,q)=(4,3,1)$, $(7,6,1)$, $(12,10,2)$ and $(19,15,4)$ for $m=1,2,3,4$, and for $m\le3$ $\dim|\mathcal I_\Pi\otimes\mathcal O_X(m)|=N-r$ (namely $2$, $14$, $44$). **So the fixed-plane subsystem forces $h=0$, and $m=3$ is inconclusive in the Krull form.** Proposition 6 replaces it there by a first-order test, conditional on (U).

The true geometry is known here. The incidence contains the germ $C_8\times|\mathcal I_\Pi\otimes L|$, of dimension $n-1+N-r$. Krull's bound $n+N-k$ is smaller by exactly $q-c=\binom{m-1}2$. The count fails to see that the extra equations are dependent.

## 5. The triangle

**Proposition 4 (local claim; exact check at $m=3$).** Let $T=\Pi_1\cup\Pi_2\cup\Pi_3\subset X$ be a triangle with $h^1(\mathcal I_T(3))=0$, $m\ge3$, and $D_0$ general in $|\mathcal I_T\otimes L|$. Then the carried primitive lattice $\Gamma$ contains $\langle(\Pi_k)_0\rangle$, of rank $3$. So the image of $I$ lies in a smooth germ of codimension $3$, and it is never dense in the Hodge germ $B_v$ of $v_0=(\Pi_1+\Pi_2-\Pi_3)_0$, of codimension $1$. This part is unconditional. Equality $\Gamma=\langle(\Pi_k)_0\rangle$, i.e. $c_\Gamma=3$, holds for $m\ge4$ by [cubic link defect, Theorem 4(a)](cubic-link-defect.md). At $m=3$ it is proved only for the Fermat cubic, conditional on Theorem 2 there; in general $c_\Gamma\ge3$. The counts are $k=3m^2+6$, $r=3\binom{m+2}2-3$, $q=3\bigl(1+\binom{m-1}2\bigr)$ and $h=0$. At $m=3$: $(k,r,q)=(33,27,6)$, with slack $3$ against $\Gamma$ and $5$ against $v$.

*Proof.* The carried lattice contains all three plane classes, since each plane lies in $D_0$ and lifts to $\hat Y_0$. Their primitive parts are independent (Gram determinant $48$). When the link lattice has rank $3$, the lattice contains nothing more: by [nodal link norms, Corollary 2(3)](nodal-link-norms.md) the primitive class depends only on the link vector. The codimensions come from §2, and Proposition 1(a) gives the inclusion. By [cubic link defect, Lemma 2a](cubic-link-defect.md), $(S/I_T)_m=H^0(\mathcal O_T(m))$, and as in Proposition 3 no form of degree $m$ on $\Pi_k$ vanishes on $\Sigma_k$. So $r=3\binom{m+2}2-3$ (triples agreeing at the vertices), $\dim|\mathcal I_T\otimes L|=N-r$, and Lemma 2 gives $h=0$. The check confirms $(33,27,6)$ and $\dim|\mathcal I_T\otimes\mathcal O_X(3)|=27=N-r$. The slack against $\Gamma$ is $3\binom{m-1}2=\sum_kh^0(\mathcal O_{\Pi_k}(m-3))$, not $h^0(\mathcal O_T(m-3))$. ∎

To reach $B_v$ from a seed carrying $v$, the seed must carry no more than $v$ up to classes that stay Hodge on $B_v$, i.e. $c_\Gamma=c_v$. A seed whose carried lattice is $\mathbf Q v_0$, for instance one containing an irreducible surface of class $v$, is a different test.

## 6. First-order rank and smoothness

Let $\rho$ be the rank of the base derivative of the $q$ remaining equations at the seed. For deformations $F+\varepsilon K$ of the cubic, the critical value at $x$ changes by $-c_xK(\hat x)$, where $\nabla G=c_x\nabla F$. This is the node-persistence computation of [cubic link defect §3](cubic-link-defect.md). So $\rho$ is the rank of $K\mapsto(c_xK(\hat x))_x$ modulo $\operatorname{ev}(H^0(L))$. It is the rank of the obstruction class $o_\Sigma$ of [marked motion §2](marked-motion.md) on the base directions: pulling $G$ back along a trivialization $\varphi_\varepsilon$ with $dF(\varphi')=-K$ gives $b(\hat x)=dG(\varphi')=-c_xK(\hat x)$.

The check gives $\rho=1$ for the plane at $m=1,2,3,4$ and $\rho=3$ for the triangle at $m=3$. For the plane, $\rho\le1$ is forced a posteriori, because the known family of plane-containing pairs has dimension $n-1+N-r$ inside a tangent space of dimension $n+N-r-\rho$. At $m=3$, $L=M$, so by Theorem 2 of the companion note, $\rho=\delta_B-\delta$: $2-1$ for the plane and $6-3$ for the triangle.

**Remark (the obstruction space of the count; local claim).** Let $N'_{D_0}=\ker(N_{D_0}\to T^1_{D_0})$ be the equisingular normal sheaf of the complete intersection $D_0=V(F,G)\subset\mathbf P^5$. Then $N_{D_0}=\mathcal O_{D_0}(3)\oplus\mathcal O_{D_0}(m)$, $T^1_{D_0}=\bigoplus_x\mathbf C_x$, the map is $(K,G')\mapsto(G'(\hat x)-c_xK(\hat x))_x$, and $H^1(N_{D_0})=0$. Hence
$$h^1(N'_{D_0})=\mu-\dim\bigl(\operatorname{ev}(S_m)+c\cdot\operatorname{ev}(S_3)\bigr)=q-\rho .$$
This group is the obstruction space for embedded locally trivial deformations. So Krull's bound equals the tangent dimension of $I$ exactly when this obstruction space vanishes, i.e. $q=\rho$. When $q=\rho$, $I$ is smooth of dimension $n+N-k$, and its image contains a smooth germ of dimension $n-q$. This holds for the plane at $m=1,2$, consistent with Proposition 3. Otherwise smoothness needs another argument.

**Proposition 6 (local claim at $m=3$; conditional on (U)).** Let $D_0=X_0\cap V(G_0)\in|\mathcal O_{X_0}(3)|$ be globally nodal on a smooth cubic fourfold. Assume:

> (U) the deformations of a small analytic resolution $\hat D_0$ are unobstructed.

Then:

* $I$ is smooth of dimension $n+N-r-\rho=n+N-\mu+\delta$;
* the projection $I\to T$ has rank $n-\rho$ at the seed;
* hence $\rho\ge c_\Gamma$, and if $\rho=c_\Gamma$ the image of $I$ is all of $B_\Gamma$;
* moreover $e_0\ge\delta+c_\Gamma\ge c_\Gamma+1$ whenever $\Gamma\ne0$, so the Krull form of the count is never conclusive at $m=3$.

*Proof (as derived in the escalation review, §9, and checked here).*

1. *$I$ represents embedded locally trivial deformations.* A deformation of an $A_1$ germ over an Artinian base $A$ has the form $Q(y)+\phi$ with $\phi\in A$. Its relative singular scheme is $A/(\phi)$, which is flat over $A$ iff $\phi=0$. So the ideal generated by the critical values $v_x$ is intrinsic, and $I$ represents the functor of embedded locally trivial deformations.
2. *Parameters.* Embedded deformations of $D_0$ are complete intersections. The pairs $(F,[G\bmod F])$ form a $\mathbf P^1$-bundle over the Grassmannian of pencils, which is the Hilbert germ, and $I$ is the preimage of the equisingular germ. A slice transverse to $\mathrm{PGL}_6$ does not change smoothness, and $\rho$ does not depend on the slice, because $J_F\cdot S$ contributes only to $\operatorname{ev}(S_3)$.
3. *Abstract deformations.* Locally trivial deformations of $D_0$ correspond, as functors, to deformations of $\hat D_0$. Here $R^1\pi_*\Theta_{\hat D_0}=0$ and $\pi_*\Theta_{\hat D_0}=\Theta_{D_0}$ [Friedman 1986, §1, cited]. The second holds because the vector fields of a node are generated by linear fields of $\mathbf C^*\times SO(4)$, which lift.
4. *Smoothness.* Under (U) the abstract locally trivial functor is smooth. The forgetful map from embedded to abstract locally trivial deformations is smooth, because $H^1(\Theta_{\mathbf P^5}|_{D_0})=0$ (Euler sequence, $H^1(\mathcal O_D(1))=H^2(\mathcal O_D)=0$). So $I$ is smooth, of the dimension of its tangent space, which is $n+N-r-\rho$. By the Remark in the companion note, $r+\rho=\mu-\delta$.
5. *Rank.* The kernel of the differential of $I\to T$ is $\ker\operatorname{ev}$, of dimension $N-r$, so the rank is $n-\rho$. The image therefore contains a smooth germ of dimension $n-\rho$ inside $B_\Gamma$ (Proposition 1(a)). Since $B_\Gamma$ is smooth of codimension $c_\Gamma$ (§2), $\rho\ge c_\Gamma$, and equality makes $I\to B_\Gamma$ a submersion at the seed.
6. *Fibre excess.* Finally $c_\Gamma\le\delta$. By [nodal link norms, Corollary 2(3)](nodal-link-norms.md) the primitive class $(f_*y)_0$ depends only on the link vector of $y$, so $\Gamma$ is the image of the link lattice, of rank $\delta$. So $e_0\ge\dim I-\dim B_\Gamma-(N-\mu)=\delta+c_\Gamma$. ∎

**Applications (consistency checks only, since planes are known to deform along $C_8$).**

* For a general $G$ through a plane of the Fermat cubic, $r=10$ by Hilbert–Burch. $\operatorname{rank}E\ge11$ is open, and $\operatorname{rank}E=\mu-\delta\le11$, so $\rho=1=c_\Gamma$. Under (U), the plane-containing nodal sections dominate $C_8$ already at $m=3$, without using the plane family.
* For the triangle, $\rho=3=c_\Gamma$ (with $c_\Gamma=3$ from companion Theorem 4(b)). Under (U), they dominate the codimension-$3$ germ $B_\Gamma$.
* Without (U), smoothness of $I$ for these two seeds still follows a posteriori: $I$ contains the known families of the dimension of its tangent space. That route assumes the conclusion.

(U) is the content of a Bogomolov–Tian–Todorov theorem for the Moishezon, possibly non-Kähler, $K$-trivial manifold $\hat D_0$. The escalation review traces it through the $\partial\bar\partial$-lemma for Moishezon manifolds [Deligne–Griffiths–Morgan–Sullivan, 5.21–5.22], Deligne's base change for relative Hodge cohomology, and $T^1$-lifting [Ran; Kawamata]. Kawamata states the Kähler case, so the non-Kähler extension needs checking against the sources. Namikawa's and Gross's unobstructedness results for nodal Calabi–Yau threefolds concern all deformations of $D_0$, not the equisingular stratum, and do not apply directly. For $m\ge4$, $K_{D_0}$ is ample and this route is unavailable: $h^1(N'_{D_0})=q-\rho$ is $3$ for the plane at $m=4$.

## 7. An obstruction for support seeds in high degree

**Proposition 5 (local claim).** Let $S\subset X$ be a smooth surface in a smooth projective fourfold with $h^0(N_S)=0$, let $H$ be very ample and $L=H^m$. Assume $m$ is so large that the following hold:

* $H^i(L)=0$ for $i>0$ and $H^0(L)\to H^0(L|_S)$ is onto;
* $H^i(L|_S)=0$ for $i>0$;
* $H^j(\det N_S\otimes L^{-1})=0$ for $j=0,1$;
* a general $D_0\in|\mathcal I_S\otimes L|$ is nodal with all nodes on $S$ (cited: [marked circuits §5](marked-circuits.md) and Supplement B).

Then $h=0$ and
$$q=h^1(N_S)-h^2(N_S)+h^0\bigl((K_X\otimes L)|_S\bigr).$$
The slack is $q-c=(h^1(N_S)-c)-h^2(N_S)+h^0((K_X\otimes L)|_S)$. The first term is $\ge0$: $B$ contains the locus where $S$ deforms, whose codimension is at most $h^1(N_S)$ for rigid $S$. The term $h^2(N_S)$ is fixed. So for each rigid smooth $S$ there is $m_1(S)$ such that the count is inconclusive for all $m\ge m_1(S)$.

*Proof.* The Koszul complex of $\sigma\in H^0(N_S^\vee\otimes L)$, twisted by $L$, gives $0\to\det N_S\otimes L^{-1}\to N_S\to\mathcal I_\Sigma\otimes L\to0$. The vanishings give $H^0(\mathcal I_\Sigma\otimes L)=H^0(N_S)=0$, so Lemma 2 applies with $h=0$ and $q=k-r=h^1(\mathcal I_\Sigma\otimes L)$. The long exact sequence and $H^2(\mathcal I_\Sigma\otimes L)=H^2(L|_S)=0$ give $q=h^1(N_S)+h^2(\det N_S\otimes L^{-1})-h^2(N_S)$. Serre duality and adjunction $K_S=K_X|_S\otimes\det N_S$ give $h^2(\det N_S\otimes L^{-1})=h^0((K_X\otimes L)|_S)$. ∎

For the plane this reproduces $q=1+\binom{m-1}2$, and the needed vanishings hold for every $m\ge1$. Note that $h^1(N_\Pi)=1=c$. The obstruction space of the support accounts exactly for the Hodge condition, and the term $h^0(K_X\otimes L|_S)$ is pure slack. For cubic fourfolds the term $h^0(\mathcal O_S(m-3))$ grows like $\tfrac12m^2\deg S$. So for every fixed rigid support the count fails in all sufficiently high degrees, and in particular cannot be used uniformly in the high-degree regime where the [first-jet framework](jet-interpolation.md) is available ($m\ge7$; Lemma 1 of the companion note). This is not a uniform statement for all $m\ge7$, since $m_1(S)$ depends on $S$. A likely extension, not checked: for a moving $S$ with smooth Hilbert scheme of dimension $h^0(N_S)$, the union of the systems $|\mathcal I_{S'}\otimes L|$ still has dimension $N-r$, and the same formula for $q$ should hold.

## 8. Failed or limited arguments

* *Initial forms at fixed base.* For support seeds the remaining equations vanish identically at fixed base (Lemma 2), so there is no height to compute.
* *First-order upgrade at $m=3$.* My draft claimed that smoothness of $I$ could not be concluded from seed data, because $q>\rho$. The second referee and the escalation review corrected this. Unobstructedness of the small resolution gives smoothness at $m=3$ (Proposition 6, conditional on (U)), even though the naive obstruction space $H^1(N'_{D_0})$, of dimension $\delta$, is nonzero. A second-order computation was not attempted. For $m\ge4$ smoothness remains open except a posteriori.
* *The triangle against $C_{20}$.* The inequality $q-h\ge c_v=1$ holds but is not the sharp one. The image lies in $B_\Gamma$, so no refinement of the count can give dominance over $C_{20}$ from this seed.
* Thomas §5, cited by the owner, was not consulted; arxiv.org was unreachable from this session.

## 9. Checks run and review

* `python3 -B checks/equinodal_count.py` (exact over $\mathbf Q$, about two seconds) prints nine lines beginning with `ok` and then `all checks passed`. It computes $(k,r,q,\rho)$ for the plane at $m=1,2,3,4$ (the last being $(19,15,4,1)$) and the triangle at $m=3$. It checks $\dim|\mathcal I_T\otimes\mathcal O_X(m)|=N-r$, the closed formula for $q(m)$ ($m\le40$), the Gram determinant $48$ and $d_v=20$, and the slacks. It imports the certified node computations of `checks/cubic_link_defect.py`.
* Not machine-checked: the Morse lemma with parameters, Krull's height theorem, finiteness of maps with isolated fibre, Bertini, Hilbert–Burch, and the codimension statements of §2.
* **Review.** A fresh read-only `hodge-referee` reviewed the draft. Its configuration requests Opus 5.6 at extra-high effort; the serving model was not reported back. It had no shell and checked the counts by hand.
  * *Verdict.* Supported as a conditional criterion after repairs, with no unsound core claim.
  * *Repairs made.* The $h^{2,0}(X)=0$ caveat and the conventions in Proposition 1(a); "branch of $C_{20}$" and the submersion remark in §2; the triangle sentence after Lemma 2; the certification wording in Proposition 3; the unconditional and conditional parts of Proposition 4; the quantifier error in Proposition 5 and the Summary; the triangle slack $\sum_kh^0(\mathcal O_{\Pi_k}(m-3))$.
  * *Veronese test.* The referee found the planned Veronese test wrong: the Veronese surface is rigid in a general $X\in C_{20}$. I rechecked this from $27+27=54=\dim C_{20}$ and $\chi(N_{V/X})=-1$.
  * *Disagreement.* The referee disputed my claim that $m=3$ is out of reach from seed data. That claim was then sent, as the one permitted escalation, to the `hodge-escalation` agent, whose configuration requests Fable 5.2; the serving model was not reported back.
* **Escalation outcome.** Claims A–C of Proposition 6 are correct, conditional on (U). The Namikawa and Gross citations do not apply. The Krull form is never conclusive at $m=3$, and the next question should be posed for $m\ge4$. All of this is incorporated above.

## 10. First remaining gap and next question

The Krull form of the count certifies dominance only when the fibre excess equals $c_\Gamma$. For support seeds as in Proposition 5, $e_0=q=c_\Gamma+(h^1(N_S)-c_\Gamma)-h^2(N_S)+h^0(K_X\otimes L|_S)$, which grows with $L$. At $m=3$ it is never conclusive (Proposition 6), and the sharper test there is $\rho=c_\Gamma$ together with (U). The first gap for this route is (U) itself: a Bogomolov–Tian–Todorov theorem for the non-Kähler small resolution, to be checked against the sources.

**Next question.** For $m\ge4$, and in particular in the range $m\ge7$ of the jet framework, is the equinodal incidence $I$ of a nodal $D_0\in|\mathcal O_X(m)|$ on a smooth cubic fourfold smooth at the seed? The naive obstruction space $H^1(N'_{D_0})$ has dimension $q-\rho$, which is $3$ for the plane at $m=4$. So a $T^1$-lifting-type argument is needed in a setting where $K_{D_0}=\mathcal O_{D_0}(m-3)$ is ample. If $I$ is smooth, the first-order test $\rho=c_\Gamma$ certifies dominance. Plane seeds already have $\rho=1=c_\Gamma$ at $m=1,2,3,4$. A moving test case is the cubic scroll in $C_{12}$, with $h^0(N)=2$.

## References

* Repository: [detection in families §§2–3](detection-in-families.md), [marked motion §2](marked-motion.md), [marked circuits §5](marked-circuits.md), [nodal link norms, Corollary 2](nodal-link-norms.md), [cubic link defect §§2–4](cubic-link-defect.md).
* B. Hassett, Special cubic fourfolds, *Compositio Math.* 120 (2000) 1–23, §§2–3 (period map and the divisors $C_d$).
* S. Zucker, The Hodge conjecture for cubic fourfolds, *Compositio Math.* 34 (1977) 199–209.
* Krull's height theorem: the owner cites Stacks Project Tag 00OM, not consulted. R. Thomas, arXiv:math/0212216, §5, cited by the owner, not consulted.
* R. Friedman, Simultaneous resolution of threefold double points, *Math. Ann.* 274 (1986) 671–689, §1. Lemma numbers not checked.
* Inputs for (U), cited by the escalation review and not consulted: P. Deligne, P. Griffiths, J. Morgan, D. Sullivan, Real homotopy theory of Kähler manifolds, *Invent. Math.* 29 (1975), 5.21–5.22; Z. Ran, Deformations of manifolds with torsion or negative canonical bundle, *J. Algebraic Geom.* 1 (1992); Y. Kawamata, Unobstructed deformations, *J. Algebraic Geom.* 1 (1992); E. Sernesi, *Deformations of Algebraic Schemes*, Springer 2006, for the forgetful map (Prop. 3.2.9 as recalled; unverified).
