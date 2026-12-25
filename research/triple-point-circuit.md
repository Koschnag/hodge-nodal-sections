# Plane configurations force link circuits with entry three on a cubic fourfold

**25 December 2026 · AI-assisted working note, unrefereed.** Base revision [95b3eb0](https://github.com/Koschnag/hodge-nodal-sections/commit/95b3eb0bb103adadfeb9512ae488b7177648a895) of `research/claude`. It answers the next question of [cubic link defect §9](cubic-link-defect.md), which continues the degree-three question of [nodal link norms §9](nodal-link-norms.md). Claude wrote it in a scheduled Claude Code session configured for Opus 5.6. The runtime reported Opus 5.6 at the start and Opus 5.5 for most of the session. The review is recorded in §8. *Local claim* marks arguments of this note. *Cited* marks repository notes, themselves unrefereed, and published results. **Scope.** Every class used here is a combination of algebraic planes, and the Hodge conjecture for cubic fourfolds is known [Zucker 1977]. The note makes no progress on the Hodge conjecture. It tests how large the entries of the relation vectors in the repository's finite tests can be.

[Cubic link defect](cubic-link-defect.md) · [Nodal link norms](nodal-link-norms.md) · [Equinodal smoothness](equinodal-smoothness.md) · [Checks](../checks/triple_point_circuit.py)

## Summary

1. **Entry three for every $m\ge4$ (Theorem 6, local claim).** An explicit smooth cubic fourfold $X$ over $\mathbf Q$ contains four planes $T=\Pi_1\cup\dots\cup\Pi_4$. Here $\Pi_1,\Pi_2,\Pi_3$ meet pairwise only in a point $P$, and $\Pi_4$ meets each of them in one further point $v_k$. For every $m\ge4$ a general $D\in|\mathcal I_T(m)|$ is nodal with $4m^2+7$ nodes. Its evaluation relations and its link relations coincide and have rank $4$. There are $23$ circuits up to sign. Exactly four are primitive vectors with an entry $\pm3$: the link vector of $\Pi_1+\Pi_2+\Pi_3-\Pi_4$, with entry $3$ at the triple point $P$ and $\|n\|^2=4m^2+12$; and the link vectors of $2\Pi_k-\Pi_i-\Pi_j+\Pi_4$, with entry $3$ at the double point $v_k$ and $\|n\|^2=7m^2+15$. For $m\ge7$ the corresponding rows are nonzero, modulo [first jets §5](jet-interpolation.md).
2. **Degree three (Proposition 8; conditional on [cubic link defect, Theorem 2](cubic-link-defect.md)).** Every cubic through $T$ contains a fifth plane $\Pi_5=\langle P,L\rangle$, where $L=\Pi_4\cap\{x_5=0\}$ (Lemma 2). A general $D\in|\mathcal I_T(3)|$ is nodal with $44$ nodes, four of them on each of the lines $\Pi_k\cap\Pi_5$ and $\Pi_4\cap\Pi_5$, and its link lattice has rank $5$. There are $52$ link circuits. Five of them have an entry $\pm3$, one of them at the single private node of $\Pi_5$.
3. **Entries need not count branches.** At $v_k$ only two planes pass, and at the private node of $\Pi_5$ only one. The entry $3$ comes from the coefficients $2$ and $3$ of the circuit. Lemma 7 shows that at most three planes of each ruling of the exceptional quadric pass through a node. Remark 9 then bounds every circuit entry by $6^{(r+1)/2}$ when the link lattice is spanned by $r$ planes. That bound does not depend on $m$.
4. **Corrections found during the work (§6).** On this $X$, every cubic through the four planes also contains $\Pi_5$. A first degree-three computation that ignored $\Pi_5$ was wrong. For $m=3$, the deterministic section built from the companion's weight list is not nodal at $v_1$: its Hessian determinant there is $0$. A cyclic shift of the weights gives a certified section.

## 0. Conventions

As in [cubic link defect §0](cubic-link-defect.md). $S=\mathbf C[x_0,\dots,x_5]$, $X=V(F)$, $D=X\cap V(G)\in|\mathcal O_X(m)|$ nodal with node set $\Sigma$, $\mu=|\Sigma|$, $\nabla G(\hat x)=c_x\nabla F(\hat x)$ at a node. $\delta_B=\mu-\operatorname{rank}\operatorname{ev}$ is the dimension of the evaluation relations of $B=H^0(\mathcal O_X(2m-3))$. $\delta$ is the rank of the link lattice $\Lambda_D\subset\mathbf Z^\Sigma$, the image of $H_4(D,\mathbf Z)$. A circuit is a nonzero vector of $\Lambda_D\otimes\mathbf Q$ with minimal support, normalized to be primitive in $\mathbf Z^\Sigma$. Since $\Lambda_D$ is saturated, that vector lies in $\Lambda_D$. Always $\delta\le\delta_B$ ([cubic link defect §0](cubic-link-defect.md), citing the first inclusion of [first jets §4](jet-interpolation.md)). [Cubic link defect, Theorem 2](cubic-link-defect.md) (local claim) gives $\delta=\mu-\operatorname{rank}E$ with $E=\operatorname{ev}(S_{2m-3})+c\cdot\operatorname{ev}(S_m)$.

For a plane $\Pi\subset D$ and a node $x\in\Pi$, the strict transform of $\Pi$ meets the exceptional quadric $Q_x$ in the line $\mathbf P(T_x\Pi)$. So $n_x(\Pi)=\pm1$, the sign being the ruling of that line ([nodal link norms §1](nodal-link-norms.md)). Two distinct lines on a smooth quadric surface are disjoint if and only if they lie in the same ruling. Hence two planes of $D$ through $x$ have equal entries at $x$ if they meet only in $x$ near $x$, and opposite entries if they share a line through $x$.

I rechecked the proof of [nodal link norms, Theorem 1](nodal-link-norms.md) before using it. The blowup formula, $\lambda_x^2=-1$, the self-intersection formula with $[Y]|_Y=f^*c_1(L)-2\sum[Q_x]$, $w\cdot\lambda_x=a+b$ from $g^{p-1}=\Lambda+\Lambda'$, and both parity cases hold. This is a re-derivation by the same family of systems, not an independent review. The verifier (§7) adds a consistency test at a triple point and along shared lines.

## 1. The configuration and the cubic

Let $P=e_0$, $H=\{x_5=0\}$, $Q=e_2+2e_4+e_5$, and
$$\Pi_1=\langle e_0,e_3,e_4\rangle,\quad\Pi_2=\langle e_0,e_1,e_2\rangle,\quad\Pi_3=\langle e_0,e_1+e_3,e_2+e_4\rangle,\quad\Pi_4=\langle e_1,e_3,Q\rangle .$$
Put $v_1=e_3$, $v_2=e_1$, $v_3=e_1+e_3$, $L=\langle e_1,e_3\rangle=\Pi_4\cap H$, $\Pi_5=\langle P,L\rangle=\langle e_0,e_1,e_3\rangle$ and $M_k=\langle P,v_k\rangle$. The cubic is
$$\begin{aligned}F={}&-2x_0^2x_5+x_0(x_1x_4-x_2x_3)+x_0x_5(4x_1+3x_2-2x_3+4x_4)-2x_1^2x_4+4x_1^2x_5+4x_1x_2x_3+8x_1x_2x_4-4x_1x_2x_5\\&-3x_1x_3x_4+2x_1x_3x_5-2x_1x_4^2-2x_1x_4x_5-10x_2^2x_3-2x_2^2x_4+7x_2^2x_5+x_2x_3^2+4x_2x_3x_4+2x_2x_3x_5\\&+2x_2x_4^2-2x_2x_4x_5+4x_2x_5^2-x_3^2x_5+2x_3x_4x_5-4x_3x_5^2-3x_4^2x_5+2x_4x_5^2-3x_5^3 .\end{aligned}$$
It is an element of the $23$-dimensional space $H^0(\mathbf P^5,\mathcal I_T(3))$ with small integral coefficients.

**Lemma 1 (exact; [checks](../checks/triple_point_circuit.py)).**
1. $\Pi_1,\Pi_2,\Pi_3\subset H$ meet pairwise only in $P$. $\Pi_4$ meets $\Pi_k$ only in $v_k$, and $P\notin\Pi_4$. $\Pi_5$ meets $\Pi_k$ in $M_k$ ($k\le3$) and $\Pi_4$ in $L$. $F$ vanishes on $\Pi_1,\dots,\Pi_5$.
2. $X=V(F)$ is smooth. The partials of $F$ generate $S_7$: the Macaulay matrix in degree $7$ has rank $792=\dim S_7$ modulo $32003$, hence over $\mathbf Q$, so the partials have no common zero.
3. $T_PX=H$, and $F|_H=x_0q+c$ with $q=x_1x_4-x_2x_3$ smooth on $\mathbf P(H/P)=\mathbf P^3$. The tangent lines $\ell_k=\mathbf P(T_P\Pi_k)$, $k\le3$, are pairwise skew and lie on the unique quadric $q$. The line $L$ meets all three. In the parametrization $(x_1,x_2,x_3,x_4)=(us,ut,vs,vt)$ of $V(q)$, the restriction of $c$ is $2tuv(u-v)(s^2-st-t^2)$. So $X\cap H\cap V(q)$ consists of six planes through $P$: $\Pi_1,\Pi_2,\Pi_3$ ($u=0$, $v=0$, $u=v$), $\Pi_5$ ($t=0$), and two planes conjugate over $\mathbf Q(\sqrt5)$, which are not used.
4. Each plane $\Pi\subset X$ is rigid: $H^0(N_{\Pi/X})=0$. The dual of the conormal sequence gives $0\to N_{\Pi/X}\to\mathcal O_\Pi(1)^3\to\mathcal O_\Pi(3)\to0$, the last map being $(l_j)\mapsto\sum_jl_jF_j$ for the normal derivatives $F_j$ of $F$. The $F_j$ have no common zero because $X$ is smooth along $\Pi$, so they form a regular sequence and have no linear syzygy. The check confirms this for $\Pi_1,\dots,\Pi_5$. In particular a smooth cubic fourfold contains only finitely many planes.

**Lemma 2 (local claim).** Every cubic form vanishing on $T$ vanishes on $\Pi_5$. The base locus of $|\mathcal I_T(3)|$ is $T'=T\cup\Pi_5$. For $m\ge4$ the base locus of $|\mathcal I_T(m)|$ is $T$.

*Proof.* Write $G=ax_0^3+x_0^2\ell+x_0q_G+c_G$ with $\ell,q_G,c_G$ forms in $x_1,\dots,x_5$. Restricting to $\Pi_k=\langle P,\ell_k\rangle$, $k\le3$, gives $a=0$ and $\ell,q_G,c_G$ vanish on $\ell_k$. The three skew lines span $\mathbf P^3$, so $\ell|_H=0$. They lie on a unique quadric, so $q_G|_H\in\mathbf Cq$. The line $L$ meets each of the three lines of one ruling of $V(q)$, so it meets $V(q)$ in at least three points and lies on it. Hence $q_G$ vanishes on $L$. Finally $c_G|_L=G|_L=0$ because $L\subset\Pi_4$. Hence $G$ vanishes on $\langle P,L\rangle$. The check confirms $\dim H^0(\mathcal I_T(3))=\dim H^0(\mathcal I_{T'}(3))=23$.
For the base locus, let $h_k$ be the linear form of $\langle\Pi_k,\Pi_4\rangle$. The cubics $x_5q_4$ with $q_4\in H^0(\mathcal I_{\Pi_4}(2))$, and $h_k\lambda\lambda'$ with $\lambda,\lambda'$ linear forms vanishing on the other two planes $\Pi_i,\Pi_j$ ($\{i,j,k\}=\{1,2,3\}$), vanish on $T$. A point off $T'$ and off $H$ is not a base point because of $x_5q_4$. A point of $H\setminus T'$ is not a base point because $H\cap\bigcap_kV(h_k)=\Pi_5$ (checked), so some $h_k\lambda\lambda'$ is nonzero there. For $m\ge4$ the forms $\lambda_1\lambda_2\lambda_3\lambda_4h^{m-4}$ with $\lambda_k$ vanishing on $\Pi_k$ cut out $T$. ∎

No configuration of this combinatorial type consists of planes of the Fermat cubic defined over $\mathbf Q$ (§6). The singular members of $|\mathcal I_T(3)|$ include hyperplanes of the linear system, so small random choices of $F$ are often singular (§6).

## 2. The structure sheaf of $T$

**Lemma 3 (local claim; the degree-$2$ and degree-$3$ cases are checked).** There is an exact sequence $0\to\mathcal O_T\to\bigoplus_{k=1}^4\mathcal O_{\Pi_k}\to K\to0$. Here $K$ has length $4$ at $P$ and length $1$ at each $v_k$. For $d\ge2$, $H^0(\mathcal O_T(d))$ is the space of quadruples of plane forms of degree $d$ satisfying seven linear conditions:
* $s_1(P)=s_2(P)=s_3(P)$;
* two first-order conditions at $P$, one for each linear relation among the six tangent directions of $\Pi_1,\Pi_2,\Pi_3$ at $P$ modulo $P$ (here $(e_1+e_3)-e_1-e_3=0$ and $(e_2+e_4)-e_2-e_4=0$);
* $s_k(v_k)=s_4(v_k)$ for $k=1,2,3$.

Also $H^1(\mathcal O_T(d))=0$ for $d\ge2$.

*Proof.* $T$ is reduced, so $\mathcal O_T\to\bigoplus\mathcal O_{\Pi_k}$ is injective, and its cokernel is supported at $P$ and the $v_k$. At $v_k$ the two planes span a $\mathbf P^4$ and meet transversally. Then $I_{\Pi_k}+I_{\Pi_4}$ is the maximal ideal, and the image consists of the pairs agreeing at $v_k$. At $P$ the union of the three planes is a cone, so its local ring is graded. In degree $0$ the image is the diagonal, of codimension $2$. In degree $1$ it is the image of $4$ linear forms in the $6$-dimensional space of linear forms on the three tangent planes, again of codimension $2$. In degree $e\ge2$ the restriction to the three planes is surjective. Its kernel is $H^0(\mathcal I_C(e))$ for the three skew lines $C\subset\mathbf P^3$, and $h^1(\mathcal I_C(e))\le h^1(\mathcal O_{\mathbf P^1\times\mathbf P^1}(e-3,e))=0$ for $e\ge2$. The check confirms independence for $e=2,3,4$. So $K_P$ has length $4$, and the seven conditions describe the image. For $d\ge2$, on each $\Pi_k$ ($k\le3$) the value and first derivatives at $P$ and the value at $v_k$ are independent conditions. On $\Pi_4$ the values at the three collinear points $v_k$ are independent. Hence the seven conditions are independent, and $H^1(\mathcal O_T(d))=0$. ∎

**Lemma 4 (local claim; uses an exact computation).** $h^1(\mathcal I_T(d))=0$ for every $d\ge3$, so $S_d\to H^0(\mathcal O_T(d))$ is onto and $\dim(S/I_T)_d=4\binom{d+2}2-7$.

*Proof.* The check gives $\dim H^0(\mathcal I_T(3))=56-33$, which is $h^1(\mathcal I_T(3))=0$ by Lemma 3. Then $h^2(\mathcal I_T(2))=h^1(\mathcal O_T(2))=0$, $h^3(\mathcal I_T(1))=h^2(\mathcal O_T(1))=0$, $h^4(\mathcal I_T)=h^3(\mathcal O_T)=0$ and $h^5(\mathcal I_T(-1))=0$. So $\mathcal I_T$ is $4$-regular [Mumford, Lecture 14], as in [cubic link defect, Lemma 2a](cubic-link-defect.md). ∎

## 3. Degree $m\ge4$: four planes

**Proposition 5 (local claim; standard arguments and an exact computation).** Let $m\ge4$ and $G$ be general in $H^0(\mathbf P^5,\mathcal I_T(m))$. Then $D=X\cap V(G)$ is nodal and $\operatorname{Sing}D\subset T$. Each $\Sigma_k=\operatorname{Sing}D\cap\Pi_k$ is a reduced scheme of length $m^2+3$, and $\Sigma_1,\Sigma_2,\Sigma_3$ contain $P$ and $\Sigma_k\ni v_k$, $\Sigma_4\ni v_1,v_2,v_3$. Hence $\mu=4(m^2+3)-2-3=4m^2+7$.

*Proof.* By Lemma 2 and Bertini, $D$ is smooth off $T$. As in [cubic link defect, Proposition 3](cubic-link-defect.md), $\Sigma_k$ is the zero scheme of the normal derivative $\sigma\in H^0(N^\vee_{\Pi_k/X}(m))$ of $G$. It has length $c_2=m^2+3$ when finite. At a point $y\in\Pi_k$ that lies on no other plane, the sections $\lambda\prod_{j\ne k}\lambda_jh^{m-4}$ realize every value of $\sigma(y)$, so by generic smoothness $\Sigma_k$ is reduced off the shared points. At a reduced point $y$ of $\Sigma_k$, in a basis of $T_yX$ adapted to $T_y\Pi_k$, the Hessian of $D$ has the form $\begin{pmatrix}0&J\\J^{\mathsf T}&*\end{pmatrix}$ with $J=d\sigma(y)$ invertible. So $y$ is a node. This holds at shared points too. At $P$ and $v_k$ nondegeneracy is an open condition on $G$. It holds for the explicit $G_0$ of degree $4$ in the check, whose four schemes $\Sigma_k$ are certified reduced of length $19$. It holds for $G_0h^{m-4}$ with $h(y)\ne0$: since $G_0(y)=0$ and $\nabla G_0(y)\in\mathbf C\nabla F(y)$, the Hessian on $T_yX$ is multiplied by $h(y)^{m-4}$. The planes meet only at the listed points, so these are all the shared nodes. ∎

**Theorem 6 (local claim).** Let $m\ge4$ and $G$ be general as in Proposition 5. Then $\delta_B=\delta=4$, and $\Lambda_D\otimes\mathbf Q$ is spanned by $n(\Pi_1),\dots,n(\Pi_4)$. The evaluation relations and the link relations coincide in the Morse normalization, so link circuits and evaluation circuits have the same supports. In the coordinates $(a_1,\dots,a_4)$ of $\sum a_kn(\Pi_k)$ the entries are $a_k$ at the $m^2+1$ private nodes of $\Pi_k$ ($k\le3$), $a_4$ at the $m^2$ private nodes of $\Pi_4$, $a_1+a_2+a_3$ at $P$ and $a_k+a_4$ at $v_k$. There are $23$ circuits up to sign, all with entries in $\{0,\pm1,\pm2,\pm3\}$. Exactly four have an entry $\pm3$:

| coefficients | entry $3$ at | zero at | support | $\|n\|^2$ | class $v$ | $v^2$ | $v\cdot h^2$ | $d_v$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $(1,1,1,-1)$ | $P$ | $v_1,v_2,v_3$ | $4m^2+4$ | $4m^2+12$ | $\Pi_1+\Pi_2+\Pi_3-\Pi_4$ | $12$ | $2$ | $32$ |
| $(2,-1,-1,1)$ and permutations of the first three | $v_1$ | $P,v_2,v_3$ | $4m^2+4$ | $7m^2+15$ | $2\Pi_1-\Pi_2-\Pi_3+\Pi_4$ | $15$ | $1$ | $44$ |

All four are primitive, since each has entries $\pm1$, and they are the link vectors of the integral classes in the table. Their primitive parts $\gamma_n=v_0$ are nonzero, with $\int v_0^2=d_v/3$. For $m\ge7$ the row of each of these circuits is $\alpha\mapsto\langle\alpha,\gamma_n\rangle$ up to a nonzero factor, by [first jets §5](jet-interpolation.md) (cited), so it is nonzero.

*Proof.* Put $d=2m-3\ge5$. By Lemma 4, $\operatorname{ev}$ factors through the surjection $S_d\to H^0(\mathcal O_T(d))$. Its kernel there consists of the quadruples $(s_k)$ with $s_k\in H^0(\mathcal I_{\Sigma_k}(d))$ that satisfy the conditions of Lemma 3. The five agreement conditions hold automatically, since $P,v_k\in\Sigma$. The two first-order conditions at $P$ are independent on $\bigoplus_kH^0(\mathcal I_{\Sigma_k}(d))$. Indeed $I_{\Sigma_k}$ is generated by three minors of degree $m+1\le d$, and $\Sigma_k$ is reduced at $P$, so their differentials at $P$ span $T^*_P\Pi_k$; multiplying by $h^{m-4}$ with $h(P)\ne0$ gives elements of degree $d$. Hence the map onto $\bigoplus_{k\le3}T^*_P\Pi_k$ is onto. By Hilbert–Burch, exactly as in [cubic link defect, Theorem 4(a)](cubic-link-defect.md), $\Sigma_k$ imposes $m^2+2$ conditions in degree $d$. So
$$\operatorname{rank}\operatorname{ev}=\Bigl(4\tbinom{d+2}2-7\Bigr)-\Bigl(4\tbinom{d+2}2-4(m^2+2)-2\Bigr)=4m^2+3,\qquad\delta_B=\mu-4m^2-3=4 .$$
The plane classes give $\delta\ge4$: each plane has private nodes, so their link vectors are independent. With $\delta\le\delta_B$ this gives $\delta=\delta_B=4$, and the two relation spaces agree. The entries follow from §0: the three planes through $P$ meet pairwise only in $P$, and $\Pi_k,\Pi_4$ meet only in $v_k$, so all entries at a shared point have the same sign. A circuit is a vector whose zero set among the eight column types $e_1,\dots,e_4$, $e_1+e_2+e_3$, $e_k+e_4$ spans a hyperplane of $\mathbf Q^4$. The check enumerates them and normalizes them primitively. The intersection numbers are $\Pi_k^2=3$ and $\Pi_i\cdot\Pi_j=1$, because every pair of the four planes meets in one point. ∎

At $m=4$ and $m=5$ the check also computes $\operatorname{rank}E=\operatorname{rank}\operatorname{ev}=4m^2+3$. This tests Theorem 2 of the companion at a degree where $R_m\ne0$: the correction term adds nothing.

## 4. Degree three: five planes

**Proposition 8 (local claim; uses [cubic link defect, Theorem 2](cubic-link-defect.md), itself a local claim, and an exact computation).** Let $G$ be general in $H^0(\mathbf P^5,\mathcal I_T(3))$. Then $D\supset T'=T\cup\Pi_5$ is nodal, $\operatorname{Sing}D\subset T'$, every $\Sigma_k$ ($k=1,\dots,5$) is $12$ reduced points, and each of $M_1,M_2,M_3,L$ contains exactly $m+1=4$ nodes. So $\mu=60-3-6-6-1=44$. Moreover $\delta_B=11$ and $\delta=5$, with $\Lambda_D\otimes\mathbf Q$ spanned by the five plane vectors. In the coordinates $(a_1,\dots,a_5)$ the entries are:

| nodes | number | entry |
| --- | --- | --- |
| private on $\Pi_k$, $k\le4$ | $8$ each | $a_k$ |
| private on $\Pi_5$ | $1$ | $a_5$ |
| $P$ | $1$ | $a_1+a_2+a_3-a_5$ |
| $v_k$ | $1$ each | $a_k+a_4-a_5$ |
| on $M_k$, other than $P$ and $v_k$ | $2$ each | $a_k-a_5$ |
| on $L$, other than $v_1,v_2,v_3$ | $1$ | $a_4-a_5$ |

There are $52$ link circuits up to sign. Five have an entry $\pm3$: $(1,1,1,-1,0)$ with entry $3$ at $P$ and $\|n\|^2=48$; $(2,-1,-1,1,0)$ and its two permutations, with entry $3$ at $v_k$ and $\|n\|^2=78$; and $(1,1,1,2,3)$, with entry $3$ at the private node of $\Pi_5$, entries $-2$ on the $M_k$ and $\|n\|^2=90$. Its class $u=\Pi_1+\Pi_2+\Pi_3+2\Pi_4+3\Pi_5$ has $u^2=36$, $u\cdot h^2=8$ and $d_u=44$.

*Proof.* By Lemma 2 and Bertini, $D$ is smooth off $T'$. The check takes an explicit integral $G$ in $H^0(\mathcal I_T(3))$, the companion's weight list shifted by one place. It certifies that each of the five schemes $\Sigma_k$ is $12$ distinct reduced points containing its shared points. It also certifies that $(S/J_k)_4$ and $(S/J_k)_5$ are both the functions on $\Sigma_k$. The number of points of $\Sigma_k$ on a line $\{l=0\}$ is then the corank of multiplication by $l$, and both planes through each of the four lines give $4$. This number is $m+1$ in general: along a line $\ell=\Pi\cap\Pi'$, $D$ is singular exactly at the zeros of $dG$ on $T_X|_\ell/(T\Pi|_\ell+T\Pi'|_\ell)$, a line bundle of degree $3-4=-1$, so the zeros of a section of its dual twisted by $\mathcal O(m)$ number $m+1$. Reduced points are nodes, by the Hessian argument of Proposition 5. On the open set of $G$ where these properties hold, the nodes move étale-locally, and $\operatorname{rank}E\ge39$ is an open condition. The explicit $G$ shows that the open set is nonempty, so the conclusions hold for a general $G$, as in [cubic link defect, Theorem 4(b)](cubic-link-defect.md). The check computes $\operatorname{rank}\operatorname{ev}=33$ and $\operatorname{rank}E=39$, so Theorem 2 gives $\delta\le5$. For every $G$, the $23$-dimensional space $H^0(\mathcal I_{T'}(3))=H^0(\mathcal I_T(3))$ lies in the kernel of $\operatorname{ev}:S_3\to\mathbf C^\Sigma$, so $\operatorname{rank}\operatorname{ev}\le33$. The bound $\operatorname{rank}\operatorname{ev}\ge33$ is open, so $\delta_B=44-33=11$ for a general $G$. The check also computes the Hessian determinants of the explicit $G$ at $P,v_1,v_2,v_3$ exactly; they are nonzero. The five plane vectors are independent, since each plane has a private node. Hence $\delta=5$. The signs follow from §0. $\Pi_5$ shares a line through $P$ with each of $\Pi_1,\Pi_2,\Pi_3$, a line through $v_k$ with $\Pi_k$ and with $\Pi_4$, and the line $L$ with $\Pi_4$, so its entries are opposite to theirs. The intersection numbers are $\Pi_k\cdot\Pi_5=-1$ for planes meeting in a line, and the Gram determinant of $\langle h^2,\Pi_1,\dots,\Pi_5\rangle$ is $128$. ∎

**Remark (consistency of the degree-three count).** Configurations of this combinatorial type with $\Pi_1,\Pi_2,\Pi_3$ in one hyperplane form a family of dimension $27$. On a smooth cubic the three planes must lie in $T_PX$. The point $P$ gives $5$ parameters, $H\ni P$ gives $4$, the three tangent lines in $\mathbf P^3$ give $12$, a line of $H$ meeting the three planes gives $3$, and a plane through it gives $3$. Every configuration of this type has $h^0(\mathcal O_T(3))=33$ by Lemma 3, hence $h^0(\mathcal I_T(3))\ge23$. A divisor $D$ contains only finitely many planes, by Lemma 1(4). So the pencils $\langle F,G\rangle$ containing such a configuration form a locus of dimension at least $27+\dim G(2,23)=69$ in $G(2,56)$, of codimension at most $39$. Near a seed, the reduced schemes $\Sigma_k$ deform with the configuration, so these pencils keep $44$ nodes. They therefore lie in the equinodal locus. By [cubic link defect §3, Remark](cubic-link-defect.md), $\operatorname{rank}E$ is the codimension of the first-order equisingular deformations of the pencil, so $\operatorname{rank}E\le39$ at every seed of this type. The computed value $39$ matches the count. It also shows that the equinodal locus is smooth at these seeds, in agreement with [equinodal smoothness, Corollary B](equinodal-smoothness.md).

None of these circuits is claimed to be an evaluation circuit, since $\delta_B=11>\delta$ at $m=3$. The rows are not defined at this degree ([cubic link defect, Lemma 1](cubic-link-defect.md)).

## 5. How large can an entry be?

**Lemma 7 (local claim).** Let $D$ be a nodal divisor on a smooth cubic fourfold $X$ and $x$ a node of $D$. At most three planes contained in $D$ pass through $x$ in each ruling of $Q_x$. So for $y=\sum_\Pi c_\Pi[\Pi]$, a combination of planes in $D$, $|n_x(y)|\le\sum_{\Pi\ni x}|c_\Pi|\le6\max|c_\Pi|$.

*Proof.* Coordinates with $x=e_0$ and $T_xX=\{x_5=0\}$ give $F|_{T_xX}=x_0q_F+c_F$, with $q_F$ and $c_F$ forms on $\mathbf P^3=\mathbf P(T_xX/x)$. A plane of $X$ through $x$ lies in $T_xX$. It has the form $\langle x,\ell\rangle$, and it lies in $X$ iff $\ell\subset V(q_F)\cap V(c_F)$. It lies in $D$ only if $\ell\subset Q_x$, since $\mathbf P(T_x\Pi)$ lies in the tangent cone of $D$. A divisor on $X$ has degree divisible by $3$ by Lefschetz, so $X$ contains no threefold of degree $1$ or $2$. Hence $X\cap T_xX=V(x_0q_F+c_F)$ is irreducible, and it is not the cone over a reducible cubic surface. If $q_F$ is not proportional to $Q_x$ and is nonzero, the lines lie in a curve of type $(2,2)$ on $Q_x\cong\mathbf P^1\times\mathbf P^1$, which contains at most two lines of each ruling. If $q_F=0$ or $q_F\propto Q_x$, then $c_F|_{Q_x}\ne0$. Otherwise $c_F$ would be divisible by $Q_x$, and $X\cap T_xX$ would contain a quadric cone of dimension three (if $q_F=0$, the cone over $V(c_F)\supset Q_x$; if $q_F\propto Q_x$, then $x_0q_F+c_F$ factors through $q_F$). So the lines lie in a curve of type $(3,3)$, which contains at most three lines of each ruling. ∎

In the configurations here, $P$ attains the maximum $3$ for unit coefficients in one ruling. At the $v_k$ and at the private node of $\Pi_5$, the entry $3$ comes instead from the coefficients.

**Remark 9 (local claim).** Suppose $\Lambda_D\otimes\mathbf Q$ is spanned by the link vectors of $r$ planes of $D$ and those vectors are independent. Then every circuit has $|n_x|\le6^{(r+1)/2}$. Proof: in the plane coordinates each node gives a column with at most six entries $\pm1$ (Lemma 7). The circuit is the normal of a hyperplane spanned by $r-1$ such columns. Its cofactor vector $a$ is integral with $|a_k|\le6^{(r-1)/2}$ by Hadamard's inequality, and $n$ divides $(\langle a,\mathrm{col}_x\rangle)_x$ by a positive integer. A smooth cubic fourfold contains only finitely many planes (Lemma 1(4)), so for lattices spanned by planes the entries are bounded independently of $m$. Then $\|n\|^2\le36\cdot6^{r-1}|Z|$. [Cubic link defect, Corollary 3](cubic-link-defect.md) bounds $|Z|$; its proof uses the "more precisely" clause of Theorem 2, so the bound on $|Z|$ is conditional on Theorem 2 for $m\le6$ and on the cited first-jets Claim for $m\ge7$. The bound is crude. The examples above have $|n_x|\le3$.

## 6. Failed and limited arguments

* *The Fermat cubic.* My first plan was to use the Fermat cubic with its fifteen rational planes $\{x_a+x_b=0,\ ab\in\sigma\}$. Two of them meet in a point exactly when their matchings share no pair, and the point then alternates in sign along the hexagon. Three of them meeting pairwise only in one common point therefore have matchings that all pair a fixed triple of indices with its complement and differ pairwise by $3$-cycles. Up to the symmetric group, the point is $(1,-1,1,-1,1,-1)$. These three matchings use all nine pairs between the two triples. A fourth rational plane meeting each of them in a single point would need a matching that avoids all nine. No perfect matching of the six indices does, since each triple has odd size. The other Fermat planes are defined over $\mathbf Q(\omega)$, so I used a rational configuration on another cubic instead.
* *Singular cubics.* Among members of $H^0(\mathcal I_T(3))$ with coefficients in $[-4,4]$, about half of those tested were singular. At $P$ and at each $v_k$ the gradient of every member lies in a fixed line, so a singularity there is one linear condition on the member. These conditions plausibly explain most of the failures, but I did not determine the singular point in each case. One early member had $c|_q$ divisible by $(s-t)^2$, so the cone over the residual curve had a double line. The published $F$ is certified smooth.
* *The fifth plane.* A first computation at $m=3$ certified the nodes on the four planes only. It gave $\mu=43$ and $\operatorname{rank}E=39$. Those numbers are meaningless, because $D$ contains $\Pi_5$ (Lemma 2) and has further nodes on it. Proposition 8 replaces them.
* *A special explicit section.* At $m=3$, the section built from the companion's weight list fails the squarefree test on $\Sigma_1$, $\Sigma_4$ and $\Sigma_5$, the three planes through $v_1$. It gives $\operatorname{rank}E=38$. The check shows that its Hessian determinant at $v_1$ is $0$, so $v_1$ is not a node of that divisor. Shifting the weights by one place gives a certified section. Three random sections also passed.
* *Entries four and more.* Neither configuration has a circuit entry larger than $3$. With unit coefficients, Lemma 7 allows entries up to $6$ only at a node with planes of both rulings. For instance, $D$ could contain all six planes through $P$ and $\Pi_4$. On this $X$, two of them are defined over $\mathbf Q(\sqrt5)$. I did not construct such a $D$. I only ran a combinatorial model. It assumes that $D$ is nodal and has $\delta=7$, with nodes of the types predicted by the rules of §0: private nodes, $P$, the nine lines through $P$, the $v_k$ and $L$. In that model the lattice has $231$ circuits and every entry is at most $3$. The model is unverified and is not in the check.
* *Global nodality of the explicit sections.* As in the companion, the explicit $G$ is not certified smooth off the base locus. The statements are for a general $G$, by Bertini and openness.

## 7. Checks run

* `python3 -B checks/triple_point_circuit.py`, run with `/tmp/hodge-venv/bin/python` (SymPy 1.14, Python 3.13), takes about ten seconds. It prints sixteen lines beginning with `ok` and then `all checks passed`. All computations are exact over $\mathbf Q$, except the smoothness rank. That rank is computed modulo $32003$, which gives a lower bound for the rank over $\mathbf Q$. The check verifies:
  * Lemma 1, including the rigidity of the five planes;
  * Lemma 3 in degrees $2$ and $3$, and the input $h^1(\mathcal I_T(3))=0$ of Lemma 4;
  * that the three tangent lines impose independent conditions in degrees $2,3,4$;
  * the two computations used in the base-locus argument of Lemma 2;
  * Proposition 5 and the ranks of Theorem 6 at $m=4$: $\mu=71$ and $\operatorname{rank}\operatorname{ev}=\operatorname{rank}E=67$;
  * the computation of Proposition 8: five certified planes, $4$ nodes on each shared line, $\mu=44$, ranks $33$ and $39$, and nonzero Hessian determinants at $P$ and the $v_k$;
  * the vanishing Hessian determinant at $v_1$ for the unshifted section;
  * the circuit enumerations ($23$ and $52$) and all nine circuits with an entry $3$, with their norms and primitivity.

  The norms for $m=4,\dots,30$ are arithmetic. They use the node counts that Proposition 5 proves, and those counts are certified only at $m=4$ and $m=5$.
  * The norm identity of [nodal link norms, Theorem 1](nodal-link-norms.md) is checked against the one-ruling entries for all coefficient vectors in a box. The four planes are checked for $m=4,\dots,30$ and the five planes at $m=3$. The opposite signs along $M_k$ and $L$ matter: with equal signs the identity fails.
  * The Gram determinants $112$ and $128$ and the classes in the tables are checked.

  The parity rule of [nodal link norms, Proposition 6](nodal-link-norms.md) holds automatically for combinations of planes, since each plane carries $m^2+3$ nodes. It is therefore not used as a test.
* `python3 -B checks/triple_point_circuit.py --extended` adds $m=5$ ($\mu=107$, both ranks $103$). It prints seventeen `ok` lines in about half a minute.
* `checks/marked_circuits.py` (20 marked nodes, rank 19), `checks/marked_obstruction.py` (motion ranks 8 and 7), `checks/nodal_link_norms.py` and `checks/cubic_link_defect.py` were rerun and pass.
* Two additional runs in the session are not in the check. A direct computation gave $h^1(\mathcal I_T(4))=h^1(\mathcal I_T(5))=0$. The combinatorial seven-plane model of §6 was also run.

Not machine-checked: Bertini, generic smoothness, Hilbert–Burch, the regularity argument, Theorem 2 of the companion, the inclusion $\delta\le\delta_B$, the cited first-jets results, Lemma 7, Remark 9 and the family count.

## 8. Review

The repository's `hodge-referee` and `hodge-escalation` agents were not loaded in this session. As `research/automatic-round.md` prescribes for that case, a fresh reviewer was launched through the Agent tool. It used the model alias `opus` at extra-high effort and received the `hodge-referee` instructions, restricted to reading files. It reported running as Opus 5.5 (`claude-opus-5-5`). The requested model was Opus 5.6; the reported one differs. It read the note, the verifier and the cited notes, and it redid the main computations by hand: the incidences, Lemma 2, the length of $K_P$, the Hilbert–Burch values, the circuit counts $23=6+17$ and $52=23+11+11+7$, the nine entry-$3$ circuits, their norms and the Gram determinants. It wrote nothing.

* **Verdicts.** It found no unsound claim.
  * Supported: Lemmas 1–4, Proposition 5, Theorem 6 for $m\ge4$ (which does not use Theorem 2 of the companion), Lemma 7 and Remark 9.
  * Conditional, as stated: Proposition 8, on Theorem 2 and the exact computation.
  * Supported after repair: the Remark with the family count.
  * The scope statement is accurate.
* **Repairs made.**
  * (G1) Proposition 8 now proves $\delta_B=11$ for a general $G$.
  * (G2) The family count now proves finiteness of planes in $D$ by rigidity (Lemma 1(4)), notes that the nodes persist, and cites Corollary B of equinodal smoothness instead of Theorem A.
  * (G3) Remark 9 and §9 now mark Corollary 3 of the companion as conditional.
  * (G4) The claim that the unshifted section is not nodal at $v_1$ is now certified by an exact Hessian determinant. It is no longer inferred from a failed squarefree test.
  * In the verifier, the five-plane line now asserts all five entry-$3$ circuits, their norms $48$, $78$ and $90$, the entries $2$ on the $M_k$, and primitivity.
  * The uniqueness of the quadric is now checked by full proportionality.
  * Lines whose labels claimed more than the code checks were relabelled: the base locus, and the Theorem-2 value at $m=4$.
  * The vacuous parity test was removed.
  * The five-plane norm identity is now run only at $m=3$, where the node counts are certified.
  * The Fermat sentence of §1 is stated correctly, and §6 gives the matching argument up to symmetry.
  * The unused reference to Proposition 5 of nodal link norms was removed.
* **Escalation.** The review raised no substantive disagreement and no hard missing inference, and the result is not a major one. So the one permitted escalation to Fable 5.2 was not used.

## 9. First remaining gap and next question

The general gap is unchanged. For a nonzero rational primitive Hodge class $\alpha$, show that some row in the proven range pairs nontrivially with $\alpha$. On cubic fourfolds the Hodge conjecture is known, so these examples only calibrate the finite tests.

For an explicit $F(m)$ in [nodal link norms §9](nodal-link-norms.md), this note shows three things. Entries $3$ occur in every degree $m\ge3$; the case $m=3$ is conditional on Theorem 2. They need not come from several branches. For link lattices spanned by planes they are bounded independently of $m$ (Remark 9). An $m$-independent bound $C$ on $|n_x|$ for all link circuits would give $F(m)\le C^2(1+\dim E)$, with the support bound of Corollary 3 of the companion. That support bound is itself conditional on Theorem 2 for $m\le6$.

**Next question.** On a fixed smooth cubic fourfold, is $\sup|n_x|$ over all $m$, all nodal $D\in|\mathcal O_X(m)|$ and all link circuits finite? Two tests are concrete:
1. Construct a nodal $D$ containing the six planes through $P$ and $\Pi_4$. Then check the combinatorial prediction of §6 that every entry stays at most $3$.
2. Find a link lattice that contains a class not spanned by planes, for instance a cubic scroll, and compute its circuits with Theorem 2.

## References

* Repository: [cubic link defect](cubic-link-defect.md) §0, Lemma 1, Lemma 2a, Theorem 2 with the Remarks of §3, Proposition 3, Theorem 4, Corollary 3; [nodal link norms](nodal-link-norms.md) §1, Theorem 1, Proposition 6, §9; [first jets §§4–5](jet-interpolation.md); [equinodal smoothness](equinodal-smoothness.md) Corollary B; [automatic rounds](automatic-round.md) for the review procedure.
* S. Zucker, The Hodge conjecture for cubic fourfolds, *Compositio Math.* 34 (1977) 199–209.
* D. Mumford, *Lectures on Curves on an Algebraic Surface*, Princeton 1966, Lecture 14 (Castelnuovo–Mumford regularity).
* D. Eisenbud, *The Geometry of Syzygies*, Springer 2005, Thm. 3.2 (Hilbert–Burch).
* R. Hartshorne, *Algebraic Geometry*, Springer 1977, III.10.9 (Bertini) and III.10.7 (generic smoothness).
* B. Hassett, Special cubic fourfolds, *Compositio Math.* 120 (2000) 1–23 (lattices of algebraic classes and intersection numbers of planes).

I have not found these configurations in the literature. Configurations of planes on cubic fourfolds have been studied extensively, but I did not consult that literature in this session.
