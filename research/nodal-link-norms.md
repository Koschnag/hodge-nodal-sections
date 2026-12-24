# Link multiplicities bound the norms of nodal rows

**24 December 2026 · AI-assisted working note, unrefereed.** Base revision [26f901d](https://github.com/Koschnag/hodge-nodal-sections/commit/26f901dbe31d07d452356491be59ee571cfd6a0e) of `research/claude`. Written by Claude in a Claude Code session; the session reported Opus 5.5 and Opus 5.6 at different times. The statements marked *local claim* are new arguments of this note and need independent review. *Cited* inputs are results of other repository notes, themselves unrefereed, or published results named in the references.

[Marked circuits](marked-circuits.md) · [First jets](jet-interpolation.md) · [Cubic degree obstruction](cubic-degree-obstruction.md) · [Elliptic norm bound](elliptic-norm-bound.md) · [Checks](../checks/nodal_link_norms.py)

## Summary

1. **Norm identity (local claim, Theorem 1).** On a smooth projective variety of dimension $2p$, for a divisor $D\in|L|$ with only ordinary double points and any class $y$ on the blowup $Y$ of $D$ at its nodes,
$$(f_*y)^2=\int_Y y^2\,f^*c_1(L)+(-1)^p\sum_x n_x(y)^2 ,$$
where $n_x(y)\in\mathbf Z$ is the link multiplicity of $y$ at the node $x$. The proof is intersection theory on the blowup of $X$ at the nodes.
2. **Primitive bound (local claim, Corollary 2).** For $L=H^m$ and $p\ge2$ the primitive part $v_0$ of $f_*y$ is a Hodge class depending only on the link vector $n$, and $0\le(-1)^p\int_X v_0^2\le\|n\|^2$. No hypothesis on $\alpha$, no cycle and no rationality result is used.
3. **Discriminant bounds (Corollary 3, Theorem 4).** On a smooth hypersurface of degree $e$ in $\mathbf P^{2p+1}$ every nodal link class $v$ satisfies $0\le(-1)^p\operatorname{disc}\langle h^p,v\rangle\le e\|n\|^2$. For cubic fourfolds, a nonzero nodal row at degree $m$ on a very general member of $C_d$ forces $d\le3\|n\|^2$, and with unit multiplicities $d\le3+3h^0(\mathcal O_X(2m-3))\sim6m^4$. This makes the [cubic degree obstruction](cubic-degree-obstruction.md) effective for nodal unit rows.
4. **Multiplicities, window and parity (§4).** Entries $|n_x|\ge2$ occur. For an irreducible surface $W$ in $D$ the excess $\|n\|^2-q$ is bounded by an explicit function of $m$ and the degree of $W$. In dimension four $\sum_x n_x$ has a parity fixed by Wu classes.
5. **Marked rows (§5).** In dimension four the bound extends to marked rows with rational extra singularities when an explicit avoidance class in $\operatorname{coker}(H^2(X)\to H^2(\operatorname{Sing}D\setminus Z))$ vanishes.

## 0. Conventions

$X$ is smooth projective of dimension $2p$, $H$ very ample, $h=c_1(H)$, $L=H^m$, $M=K_X\otimes L^p$, $B=H^0(M)$. For $v\in H^{2p}(X,\mathbf Q)$ write $v_0$ for its primitive part. By Hodge–Riemann, a nonzero real primitive class of type $(p,p)$ satisfies $(-1)^p\int_X v_0^2>0$.

A row is the functional $\alpha\mapsto f_{\alpha,Z}(s)$ of an eligible pair $(Z,s)$. In dimension four the relation of [marked circuits §4](marked-circuits.md) is $\langle\alpha,\gamma_{Z,s}\rangle=(2\pi^2/\lambda)f_{\alpha,Z}(s)$ with $\lambda\ne0$. Only proportionality is used below. A row is **nodal** if every singular point of $D=V(s)$ is an ordinary double point. By [first jets §§4–5](jet-interpolation.md) (cited), the row is then proportional to pairing with the primitive part of the class of a $2p$-cycle on $D$ whose link vector is the primitive integral relation vector $n$ of the row.

## 1. The norm identity

**Setup.** Let $D\in|L|$ have singular set $\Sigma$ consisting of ordinary double points, where $L$ is any line bundle. Let $\pi:\hat X\to X$ be the blowup of $\Sigma$ with exceptional divisors $E_x\cong\mathbf P^{2p-1}$. The strict transform $Y$ of $D$ is smooth, $[Y]=\pi^*[D]-2\sum_xE_x$, and $Y\cap E_x=Q_x$ is a smooth quadric of dimension $2p-2$. Put $f=\pi|_Y$. The middle cohomology $H^{2p-2}(Q_x,\mathbf Q)$ is spanned by the classes $\Lambda_x,\Lambda_x'$ of the two families of $(p-1)$-planes, labelled once for each node. For $y\in H^{2p-2}(Y,\mathbf Q)$ write $y|_{Q_x}=a_x\Lambda_x+b_x\Lambda'_x$ and
$$n_x(y)=a_x-b_x .$$
Since $[Q_x]|_{Q_x}$ is minus the hyperplane class, adding multiples of the exceptional classes does not change $n_x$. For $p=2$ the integer $n_x(y)$ is the local class of $f_*y$ in $\operatorname{Cl}(\mathcal O_{D,x})\cong\mathbf Z$, equivalently its class in the third homology of the link.

**Theorem 1 (local claim).** For every $p\ge1$, every such $X$, $L$, $D$ and every $y\in H^{2p-2}(Y,\mathbf Q)$,
$$(f_*y)^2=\int_Y y^2\,f^*c_1(L)+(-1)^p\sum_{x\in\Sigma}n_x(y)^2 .$$

*Proof.* (1) By the blowup formula, $H^{2p}(\hat X,\mathbf Q)=\pi^*H^{2p}(X,\mathbf Q)\oplus\bigoplus_x\mathbf Q\lambda_x$, where $\lambda_x$ is the class of a linear $\mathbf P^p\subset E_x$. We have $\pi_*\lambda_x=0$ and $\pi^*u\cdot\lambda_x=0$. The normal bundle of $\mathbf P^p$ is an extension of $\mathcal O(-1)$ by $\mathcal O(1)^{p-1}$, so $\lambda_x^2=-1$, and $\lambda_x\lambda_y=0$ for $x\ne y$. Writing $w=\pi^*u+\sum c_x\lambda_x$ gives $\pi_*w=u$, $c_x=-w\cdot\lambda_x$ and
$$(\pi_*w)^2=w^2+\sum_x(w\cdot\lambda_x)^2 .$$
(2) Let $j:Y\hookrightarrow\hat X$ and $w=j_*y$, so $\pi_*w=f_*y$. The self-intersection formula [Fulton, Cor. 6.3] gives
$$w^2=\int_Y y^2c_1(\mathcal O(Y)|_Y)=\int_Yy^2f^*c_1(L)-2\sum_x\int_{Q_x}(y|_{Q_x})^2 .$$
(3) A general $\mathbf P^p\subset E_x$ meets $Y$ transversally in a quadric of dimension $p-1$, whose class on $Q_x$ is the power $g^{p-1}$ of the hyperplane class, and $g^{p-1}=\Lambda_x+\Lambda'_x$. Hence $w\cdot\lambda_x=\int_{Q_x}y|_{Q_x}(\Lambda_x+\Lambda'_x)=a_x+b_x$, since $\Lambda^2+\Lambda\Lambda'=1$ in every dimension.
(4) For $p$ even, $\Lambda^2=\Lambda'^2=0$ and $\Lambda\Lambda'=1$, so $-2(y|_Q)^2+(a+b)^2=-4ab+(a+b)^2=(a-b)^2$. For $p$ odd, $\Lambda^2=\Lambda'^2=1$ and $\Lambda\Lambda'=0$, so the same expression equals $-2a^2-2b^2+(a+b)^2=-(a-b)^2$. ∎

**Remarks.** No positivity of $L$ is needed. For $p=1$ this is the classical computation on a nodal curve: two curves meeting transversally in $\delta$ points give $C_1^2=C_1(C_1+C_2)-\delta$. If $D'\in|L|$ is general and $B_s=D\cap D'$, the first term equals $\int_{B_s}(y|_{B_s})^2$. For $p=2$ the term $n_x^2$ is the self-intersection of the Lefschetz thimbles in the pencil spanned by $D$ and $D'$. I first derived the identity in that topological form; the algebraic proof above is the one to rely on.

## 2. The primitive bound

Let $p\ge2$, $L=H^m$, $D\in|L|$ nodal, $D'\in|L|$ general, so that $B_s=D\cap D'$ is smooth, misses $\Sigma$ and is isomorphic to $f^{-1}(D')$. Put $Q_L(y,y')=\int_Y yy'f^*c_1(L)=\int_{B_s}y|\,y'|$. Then $Q_L(f^*\beta,f^*\beta')=m^2\int_X\beta\beta'h^2$, which is nondegenerate on $H^{2p-2}(X,\mathbf Q)$ by hard Lefschetz. Every $y$ splits uniquely as $y=f^*\beta(y)+y_1$ with $Q_L(y_1,f^*H^{2p-2}(X))=0$.

**Corollary 2 (local claim).** For every $y\in H^{2p-2}(Y,\mathbf Q)$ and $v=f_*y$:

1. $v_0=f_*y_1$;
2. $y_1$ is a Hodge class, $v_0$ is a Hodge class, and
$$0\le(-1)^p\int_Xv_0^2=\|n(y)\|^2-(-1)^{p-1}\int_{B_s}(y_1|_{B_s})^2\le\|n(y)\|^2 ,$$
with equality on the right iff $y_1|_{B_s}=0$;
3. $v_0$ depends only on $n(y)$. Write $\gamma_n$ for it.

*Proof.* (1) For $\beta'\in H^{2p-2}(X)$ the projection formula gives $\int_Xv\,h\beta'=Q_L(y,f^*\beta')/m=m\int_X\beta(y)\beta'h^2$. Also $f_*f^*\beta=\beta\cdot[D]=mh\beta$. So $v-mh\beta(y)$ is orthogonal to $h\cdot H^{2p-2}(X)$. The Lefschetz decomposition $H^{2p}(X)=P^{2p}\oplus h\cdot H^{2p-2}(X)$ is orthogonal, hence $v_0=v-mh\beta(y)=f_*y_1$.

(2) The equality follows from Theorem 1 applied to $y_1$; note that $n(f^*\beta)=0$ because $f$ contracts $Q_x$. For the Hodge type, $X\setminus D$ is affine of dimension $2p$, so $H^k(X,D;\mathbf Q)\cong H_{4p-k}(X\setminus D)=0$ for $k<2p$, and $H^{2p-2}(X)\cong H^{2p-2}(D)$. The exact sequence of the blowup square $(Y,\bigsqcup Q_x)\to(D,\Sigma)$, together with $H^{2p-2}(\Sigma)=0$ and $H^{2p-3}(Q_x)=0$, shows that $f^*H^{2p-2}(X)\to H^{2p-2}(Y)$ is injective with cokernel inside $\bigoplus_xH^{2p-2}(Q_x)$, which is of Tate type. By semisimplicity of polarizable Hodge structures, $H^{2p-2}(Y,\mathbf Q)=f^*H^{2p-2}(X,\mathbf Q)\oplus T$ with $T$ consisting of Hodge classes. The $Q_L$-projection onto $f^*H^{2p-2}(X)$ is a morphism of Hodge structures. Hence $y_1=t-f^*\beta(t)$ is Hodge for the component $t\in T$ of $y$. Then $v_0=f_*y_1$ is Hodge.
For the sign, by the Lefschetz hyperplane theorem applied twice, $H^{2p-4}(B_s)$ is the restriction of $H^{2p-4}(X)$. Thus $y_1|_{B_s}$ is orthogonal to $h\cdot H^{2p-4}(B_s)$, i.e. primitive on $B_s$. Hodge–Riemann on $B_s$ in degree $2p-2$ gives $(-1)^{p-1}\int_{B_s}(y_1|)^2\ge0$, with equality only for $y_1|=0$. Hodge–Riemann on $X$ gives the left inequality.

(3) If $n(z)=0$, part 2 gives $0\le(-1)^p\int(f_*z_1)^2\le0$, and definiteness on real primitive Hodge classes gives $f_*z_1=0$. ∎

**Corollary 3 (local claim, hypersurfaces).** Let $X\subset\mathbf P^{2p+1}$ be smooth of degree $e$, $p\ge2$. For every nodal $D\in|\mathcal O_X(m)|$ and every integral $y\in H^{2p-2}(Y,\mathbf Z)$, with $v=f_*y$,
$$0\le(-1)^p\bigl(e\,v^2-(v\cdot h^p)^2\bigr)\le e\,\|n(y)\|^2 .$$
The middle term is $(-1)^p\operatorname{disc}\langle h^p,v\rangle$. It vanishes iff $v_0=0$.

*Proof.* By Lefschetz $H^{2p-2}(X,\mathbf Q)=\mathbf Qh^{p-1}$, so $v_0=v-(v\cdot h^p/e)h^p$ and $e\int v_0^2=ev^2-(v\cdot h^p)^2$. Apply Corollary 2. ∎

## 3. Cubic fourfolds

Let $X$ be a smooth cubic fourfold, $p=2$, $e=3$. For $v\in H^4(X,\mathbf Z)$ put $d_v=3v^2-(v\cdot h^2)^2=3\int v_0^2$.

**Theorem 4.**

(a) *Local claim, unconditional.* For every nodal $D\in|\mathcal O_X(m)|$ and every $\sigma\in H_4(D,\mathbf Z)$ with link vector $n$, $d_{i_*\sigma}\le3\|n\|^2$. Indeed every integral 4-cycle on $D$ lifts to an integral class on $Y$: near a node, take the strict transform closed up by the disc bundles over lines of one ruling of $Q_x$. Then apply Corollary 3.

(b) *Uses [Hassett, Thm. 1.0.1 and §§3–4].* If $v_0\ne0$, the saturation of $\langle h^2,v\rangle$ is a rank-two lattice of Hodge classes of discriminant $d'\le d_v$, so $X\in C_{d'}$. On a very general member of $C_d$ the Hodge lattice has rank two and discriminant $d$, so $d\le3\|n\|^2$. Every nonzero primitive projection of an integral class there has $\int v_0^2\ge d/3$, so the primitive integral generator $w_d$ of the row line has norm at most $9\|n\|^2$, and at most $\|n\|^2$ when $d\equiv0\bmod6$.

(c) *Uses [first jets §§4–5].* A nonzero nodal row on a very general $X\in C_d$, with primitive relation vector $n$, gives $d\le3\|n\|^2$. Here $n$ is the link vector of an integral class because the link lattice $\ker(\mathbf Z^\Sigma\to H_3(D_t,\mathbf Z))$ is saturated, $H_3$ of the smooth complete intersection $D_t$ being torsion-free. With unit multiplicities $\|n\|^2=|Z|\le1+\dim B$, so
$$d\le3+3\,h^0(\mathcal O_X(2m-3))=3+3\Bigl[\tbinom{2m+2}{5}-\tbinom{2m-1}{5}\Bigr]\sim6m^4 .$$

| $m$ | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- |
| bound on $d$ | 21 | 168 | 696 | 2001 |

(d) *Uses [first jets §4].* On the incidence of nodal circuits over the smooth cubic equations, the ratios $n_x^2/n_y^2=\ell_x^2D_x/(\ell_y^2D_y)$ are regular and take rational values, so they are constant on each of the finitely many irreducible components. Hence $F(m)=\max\|n\|^2<\infty$, and every nodal row at degree $m$ lies on some $C_d$ with $d\le3F(m)$. This is not explicit. An arithmetic Bézout argument might make $F$ computable; I have not attempted it.

Consistency: for a plane ($C_8$) and a general nodal section through it, $\|n\|^2=m^2+3$ and Corollary 2 predicts $\int_{B_s}(y_1|)^2=-m^2-1/3$, which matches the direct computation on $B_s$. For the cubic scroll ($C_{12}$) there are $3m^2-4m+7$ nodes and $\int v_0^2=4$.

## 4. Multiplicities, a window and a parity

**Example 4.1 (local claim).** Let $W\subset D$ be a surface with $k$ smooth branches through a node $x$, pairwise meeting only at $x$, whose tangent planes lie in one ruling of the tangent cone. Then $n_x(W)=\pm k$, since the strict transforms meet $Q_x$ in $k$ lines of one ruling. For $k\le3$ the ruling condition is automatic for pairwise transverse planes: three skew lines in $\mathbf P^3$ lie on a unique smooth quadric, all in one ruling. Consistency check: for a surface with one such $k$-fold point and a general nodal section through it, Theorem 1 gives $S^2=\tau^2+k^2+(\#\text{other nodes})$, and Fulton's double point formula [Thm. 9.3] gives $S^2=c_2(N)+k(k-1)$. These agree identically. So unit multiplicities are a genuine restriction in Theorem 4(c). I have not checked that such surfaces occur in a cubic fourfold with a nodal section at small $m$.

**Proposition 5 (local claim, window).** Let $p=2$, $D\in|L|$ nodal, $W\subset D$ an irreducible reduced surface and $n=n(W)$. Then
$$\int_Xv_0^2\le\|n\|^2\le\int_XW^2+2+\int_X(K_X+2L)\cdot L\cdot[W].$$
*Proof.* Theorem 1 with $y=[\tilde W]$ gives $\|n\|^2=W^2-C^2$, where $C=W\cap D'$ is an irreducible curve on the smooth surface $B_s$ by Bertini. Adjunction gives $C^2\ge-2-K_{B_s}\cdot C$ with $K_{B_s}=(K_X+2L)|_{B_s}$. ∎
For a cubic fourfold and $e=\deg W$ this reads $d_W/3\le\|n\|^2\le d_W/3+e^2/3+2+(2m-3)me$. For the plane the right inequality is an equality exactly for $m=1,2$, when $C$ is rational.

**Proposition 6 (local claim, parity).** Let $p=2$ and $y\in H^2(Y,\mathbf Z)$. Then
$$\sum_xn_x(y)\equiv\int_Xf_*y\cdot\bigl(c_2(X)+c_1(X)^2+c_1(X)c_1(L)\bigr)\pmod2 .$$
*Proof.* By the Wu formula [Milnor–Stasheff, Thm. 11.14], $v^2\equiv v\cdot(c_2+c_1^2)$ on $X$. On $B_s$, $z^2\equiv z\cdot c_1(B_s)$ with $c_1(B_s)=-(K_X+2L)|$. Insert both into Theorem 1 and use $n^2\equiv n$. ∎
For cubic fourfolds this gives $\sum n_x\equiv(m+1)\deg v$. For $E\times F\times\mathbf P^1\times\mathbf P^1$ both Chern classes are even, so $\sum n_x$ is always even.

## 5. Marked rows with other singularities ($p=2$)

Let $(Z,s)$ be eligible, $D=V(s)$ reduced, $K=\operatorname{Sing}D\setminus Z$, and let $\Gamma=A-\sum n_xC_x$ be the 5-cycle of [marked circuits §3](marked-circuits.md) (cited: $\Gamma$ lies in $X\setminus K$ and $[\Gamma]=0$ in $H_5(X,\mathbf Q)$). Alexander–Lefschetz duality gives the exact sequence
$$H^2(X)\to H^2(K)\to H_5(X\setminus K)\to H_5(X).$$
Define the **avoidance class** $o(Z,s)\in\operatorname{coker}(H^2(X,\mathbf Q)\to H^2(K,\mathbf Q))$ as the class of $[\Gamma]$. It vanishes automatically when $K$ is finite or an irreducible curve. With $c$ curve components and no surface components the group is $\mathbf Q^{c-1}$.

**Theorem 7 (local claim; proof sketch needing review).** Suppose $D$ has rational singularities and $o(Z,s)=0$. Then $\Gamma=\partial C$ for a rational chain $C\subset X\setminus K$, and $\sigma=C\cdot D$ is a 4-cycle in $D\setminus K$ whose link vector is the relation vector $n$ up to a universal factor ($T_x$ is twice the generator of the local fourth homology). The row is proportional to $\langle\cdot,(i_*\sigma)_0\rangle$, and $\int(i_*\sigma)_0^2\le\|n\|^2$.

*Sketch.* The computation of Theorem 1 only uses the self-intersection formula along the support of the lifted class. That support lies in the smooth locus of the strict transform of $D$ in $\operatorname{Bl}_ZX$. For the Hodge type use a resolution $\tilde Y$ that is an isomorphism near the lift. Rational singularities and Kodaira vanishing give $H^2(\mathcal O_{\tilde Y})\cong H^2(\mathcal O_X)$, hence $H^2(\tilde Y,\mathbf Q)=f^*T(X)\oplus NS(\tilde Y)_\mathbf Q$, and the argument of Corollary 2 applies. The steps needing scrutiny are the link computation of $\sigma$ at $Z$ and the cited identification $\int_\Gamma\eta_v\propto\int_\sigma v$. If $C$ can be taken integral, Theorem 4 applies to marked rows of this kind.

## 6. Comparison with the mixed elliptic calculation

Let $X=E\times F\times\mathbf P^1\times\mathbf P^1$ with $H$ as in [elliptic plateaus §1](elliptic-plateaus.md), and suppose $\operatorname{Hom}(E,F)=\mathbf Zg$ with $\deg g=d$. As in [elliptic norm bound](elliptic-norm-bound.md), the integral primitive mixed Hodge classes are multiples of $\alpha=\beta(u-v)$, and $N=\int\alpha^2=4d$. For integral $y$ on $Y$, the mixed part of $v=f_*y$ is $\beta_1u+\beta_2v$ with $\beta_i$ integral. Its primitive part is $\tfrac12(\beta_1-\beta_2)(u-v)$, because $\beta(u+v)\in h\cdot H^2$. Since $v_0$ is Hodge, $\beta_1-\beta_2\in\mathbf Z\beta$. So a nodal row whose class has a nonzero mixed component satisfies
$$N/4\le\int v_0^2\le\|n\|^2 ,\qquad\text{and with unit multiplicities}\quad N/4\le1+64m^2(4m-1)^2 .$$
The [elliptic norm bound](elliptic-norm-bound.md) proves that some marked row detects $\alpha$ once $2m>1+N/4$. A nodal unit row, by contrast, needs $m\gtrsim(N/4096)^{1/4}$. The gap between the exponents $1/4$ and $1$ is open; the two statements concern different classes of rows.

For the support class $[\Gamma_g\times\mathrm{pt}\times\mathbf P^1]$ the primitive norm is $(d+1)^2/3$. With the marked count $16m^2(1+d)$ of [elliptic plateaus §3](elliptic-plateaus.md), Corollary 2 requires $48m^2\ge d+1$ whenever that section is nodal. This holds under $2m>1+d$, so it is a consistency check, not a new constraint. The plateau theorem counts all marked rows, so the lower bound here concerns only the nodal unit subclass.

## 7. Failed and withdrawn arguments

- *Bounding $n$ by vanishing-cycle intersections.* Cramer's rule on the matrix of vanishing cycles fails: the vanishing cycles at distinct nodes of one fiber are disjoint, so their intersection matrix is zero. Pairing with other cycles introduces coordinates that are not controlled.
- *Bounding $\|n\|$ by an effective representative.* Proposition 5 reduces an explicit $F(m)$ to bounding $W^2$ and $\deg W$ for an irreducible representative. Neither is bounded in terms of $m$ by anything proved here.
- *Double-line example.* An earlier computation of a correction term $m-1$ for a divisor containing a plane $P$ and singular along a line $\ell\subset P$ is withdrawn: the base surface $D\cap D'$ is singular at the $m$ points of $\ell\cap D'$, so the self-intersection used was undefined. What survives: for $m\ge3$ the $3+(m-1)^2$ nodes off $\ell$ impose independent conditions on $B$, since $H^1(N_{P/X}(m-2))=0$ (three quadrics on $P$ without common zero generate all forms of degree $\ge4$) and $H^2(\mathcal O_P(-1))=0$. So this $D$ has no marked row, although the class of $P$ restricts nontrivially to $D_{\mathrm{red}}$.
- *Sextic remark.* An expected-codimension count for Hodge loci of sextic fourfolds was withdrawn: such a count neither establishes atypicality nor decides density.
- *Normalization.* An earlier display inverted the factor $2\pi^2/\lambda$. The arguments use only proportionality.

## 8. Checks run

- `python3 -B checks/nodal_link_norms.py` (SymPy, exact over $\mathbf Q$) prints eleven lines beginning with `ok` and then `all checks passed`. It verifies: the blowup correction $(-1)^p(a-b)^2$ for $p=1,\dots,8$; the smooth-support identity $c_p(N)=Q_L+(-1)^p\#\text{nodes}$ for $p=1,\dots,8$; two $p=1$ controls; the $k$-fold point identity for $k=1,\dots,6$; the plane values and the window equality cases; the parity reduction and two parity families; the unit-bound table; and the elliptic norm $(d+1)^2/3$ and $\dim B$.
- The repository controls `checks/marked_circuits.py` and `checks/marked_obstruction.py` were rerun and exit successfully.

These verify finite algebra. The geometric inputs (Bertini, Hodge–Riemann, the blowup sequence, the cited identification of rows with link vectors) are not machine-checked.

## 9. First remaining gaps

- **Global, unchanged.** For a nonzero rational primitive Hodge class $\alpha$, show that $\alpha$ is not in the common annihilator of all rows over all degrees. Granting the cited marked results and the support construction, this is equivalent to the Hodge conjecture for $H^4$ of a fourfold.
- **Explicit bound for nodal rows.** Give an explicit $F(m)$ with $\|n\|^2\le F(m)$ for the primitive relation of every nodal circuit at degree $m$ on a cubic fourfold. By Proposition 5 it would suffice to bound the degree and self-intersection of an irreducible surface representing the link class. That is an effective regularity question for rank-one reflexive sheaves on nodal hypersurface sections.
- **Marked rows.** The first unproved step for marked rows is the vanishing of $o(Z,s)$ when $K$ has several curve components, a surface component or non-rational points. Integrality of the filling $C$ is also open.

**Next question.** Does some nodal $D\in|\mathcal O_X(3)|$ on a smooth cubic fourfold carry a circuit whose primitive relation vector has an entry $|n_x|\ge2$? By Example 4.1 such entries come from Weil divisors with several branches through a node in one ruling.

## References

- Repository: [first jets §§4–5](jet-interpolation.md), [marked circuits §§2–4](marked-circuits.md), [elliptic plateaus §§1–3](elliptic-plateaus.md), [elliptic norm bound](elliptic-norm-bound.md), [cubic degree obstruction](cubic-degree-obstruction.md).
- W. Fulton, *Intersection Theory*, 2nd ed., Springer 1998: Cor. 6.3 (self-intersection formula), Thm. 9.3 (double point formula).
- B. Hassett, Special cubic fourfolds, *Compositio Math.* 120 (2000) 1–23: Thm. 1.0.1 and §§3–4.
- S. Zucker, The Hodge conjecture for cubic fourfolds, *Compositio Math.* 34 (1977) 199–209.
- J. Milnor and J. Stasheff, *Characteristic Classes*, Princeton 1974: Thm. 11.14 (Wu formula).
- C. Voisin, *Hodge Theory and Complex Algebraic Geometry I*, Cambridge 2002: §6.3 (Hodge–Riemann relations, Lefschetz decomposition).
- J. Kollár and S. Mori, *Birational Geometry of Algebraic Varieties*, Cambridge 1998: §5.1 (rational singularities).

I have not found Theorem 1 stated in the literature. Local corrections of this kind for Weil divisors on nodal threefolds are familiar, so it may be known in some form.
