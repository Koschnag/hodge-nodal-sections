# Product grids: link circuit entries at least $2^{(1/6-o(1))m^2}$ on every smooth cubic fourfold

**30 December 2026 · AI-assisted working note, unrefereed.** Base revision [70d945c](https://github.com/Koschnag/hodge-nodal-sections/commit/70d945c) of `research/claude`. The predecessor is [degenerate interpolation](degenerate-interpolation.md). Its §8 asked whether a nodal section can carry $t\gg m$ cones, because entries $e^{cm^2}$ would need about $m^2/\log m$ cones. The question behind it is the one in §10 of [quadric-cone residuals](quadric-cone-residuals.md): is $\log E_X(m)=O(m\log m)$, or do link circuits with entries $2^{cm^2}$ exist? Claude wrote this note in a scheduled Claude Code session configured for Opus 5.6. The runtime reported Opus 5.6 at the start and Opus 5.5 from the first tool call on, so the main pass ran on Opus 5.5. The review is recorded in §7. **Scope.** All classes here are combinations of complete-intersection cubic surfaces, and the Hodge conjecture for cubic fourfolds is known [Zucker 1977]. The note calibrates a finite test of this repository and makes no progress on the Hodge conjecture. *Local claim* marks arguments of this note. *Cited* marks repository notes, themselves unrefereed, and published results.

[Degenerate interpolation](degenerate-interpolation.md) · [Quadric-cone residuals](quadric-cone-residuals.md) · [Cubic link defect](cubic-link-defect.md) · [Nodal link norms](nodal-link-norms.md) · [Checks](../checks/grid_sections.py)

## Summary

1. **Grid sections (Theorem 1; local claim modulo cited inputs).** Let $X$ be any smooth cubic fourfold, $m\ge2$, and $f_1,\dots,f_m,g_1,\dots,g_m$ general linear forms. Then $D=X\cap V(f_1\cdots f_m+g_1\cdots g_m)$ is nodal. Its $3\binom m2^2$ nodes are the points of $X$ on the lines $V(f_i,f_{i'},g_j,g_{j'})$. It contains the $m^2$ cubic surfaces $S_{ij}=X\cap V(f_i,g_j)$, and $\delta=\delta_B=(m-1)^2$. The link vector of $\sum c_{ij}S_{ij}$ has the value $\pm(c_{ij}-c_{i'j}-c_{ij'}+c_{i'j'})$ at the three nodes on $V(f_i,f_{i'},g_j,g_{j'})$. No cones, no plane and no interpolation lemma are needed. The defect bound is a residual sweep along hyperplanes. Every step ends in a complete intersection on a cubic surface in its Cayley–Bacharach degree.
2. **Circuits are rectangle hyperplanes (Proposition 2, Theorem 3; local claim).** The link circuits of $D$ correspond to the hyperplanes spanned by the forms $c\mapsto c_{ij}-c_{i'j}-c_{ij'}+c_{i'j'}$ on $m\times m$ matrices modulo $r_i+s_j$. Let $E(m)$ be their largest entry. An explicit stacked doubling scheme gives
$$2^{\lfloor(m-1)/2\rfloor\lfloor(m-1)/3\rfloor}\ \le\ E(m)\ \le\ 2^{(m-1)^2}.$$
Exhaustive enumeration gives $E(3)=1$ and $E(4)=3$. Certified search records give $E(5)\ge7$ and $E(6)\ge22$.
3. **Answer (Corollary 4).** For every smooth cubic fourfold $X$ and every $m\ge2$,
$$\log_2E_X(m)\ \ge\ \Bigl\lfloor\frac{m-1}2\Bigr\rfloor\Bigl\lfloor\frac{m-1}3\Bigr\rfloor\ \ge\ \frac{(m-2)(m-3)}6 .$$
So link circuits with entries $2^{cm^2}$ exist, and $\log E_X(m)=O(m\log m)$ fails. This improves the predecessor's bounds for every smooth cubic fourfold (its Corollary 9) at every $m\ge10$, where they start. For instance $m=21$ gives $2^{60}$ instead of $80$. It also gives $E_X(4)\ge3$, $E_X(5)\ge7$, $E_X(6)\ge22$ and $E_X(7)\ge64$ on every smooth cubic fourfold. The circuits have class in $\mathbf Zh^2$, so their rows vanish. They bear on $E_X(m)$, not on degree bounds. Within this family $\log E=\Theta(m^2)$. Whether $\log E_X(m)=O(m^2)$ in general is open.
4. **A general upper-bound lemma (Lemma 5; elementary).** If integral link vectors $v_1,\dots,v_\delta$ span $\Lambda_D\otimes\mathbf Q$, then every circuit vector satisfies $\|n\|^2\le\det(v_i\cdot v_j)\le\prod\|v_i\|^2$.
5. **Checks.** The verifier [checks/grid_sections.py](../checks/grid_sections.py) certifies the stacked circuits exactly for $m\le14$, the enumerations for $m=3$ and $m=4$, and the records. It also checks the sign pattern against the polarized norm identity of [nodal link norms, Theorem 1](nodal-link-norms.md). On the Fermat cubic with random integral forms it computes $h^1(\mathcal I_\Sigma(2m-3))\le(m-1)^2$ for $m=3,4,5$ from the node scheme. It does not check the nodality of $D$ off the lines.

## 0. Conventions

As in the predecessor and [cubic link defect §0](cubic-link-defect.md). $X=V(F)\subset\mathbf P^5$ is a smooth cubic fourfold and $D=X\cap V(G)\in|\mathcal O_X(m)|$ is nodal with node set $\Sigma$, $\mu=|\Sigma|$. Put $d=2m-3$ and $\delta_B=h^1(X,\mathcal I_\Sigma(d))$. The rank $\delta$ of the link lattice $\Lambda_D\subset\mathbf Z^\Sigma$ satisfies $\delta\le\delta_B$ (cited: the first inclusion of the Claim in [first jets §4](jet-interpolation.md), as used in [cubic link defect §0](cubic-link-defect.md)). A link circuit is the support of a nonzero vector of $\Lambda_D\otimes\mathbf Q$ of minimal support. Its circuit vector is the primitive integral vector on it. $E_X(m)$ is the largest entry of a circuit vector of a nodal $D\in|\mathcal O_X(m)|$. A surface of $D$ that is smooth at a node $x$ has entry $\pm1$ there, the sign being the ruling of the exceptional quadric $Q_x$ that contains the line $\mathbf P(T_xS)$. This is cited from [nodal link norms §1, Example 4.1](nodal-link-norms.md). Two lines on a smooth quadric surface lie in the same ruling if and only if they are equal or disjoint, which is elementary. I reread the proof of [nodal link norms, Theorem 1](nodal-link-norms.md) and use it only as a cross-check of signs in §6.

For $m\times m$ matrices $c$ and $i\ne i'$, $j\ne j'$ write
$$R_{ii'jj'}(c)=c_{ij}-c_{i'j}-c_{ij'}+c_{i'j'} .$$
These *rectangle forms* vanish exactly on the *additive* matrices $c_{ij}=r_i+s_j$ when all of them vanish. The quotient by additive matrices has dimension $(m-1)^2$. Every class has a unique *border-zero* representative with $c_{mj}=c_{im}=0$. For it $R_{imjm}(c)=c_{ij}$.

## 1. The grid section

**Theorem 1 (local claim; uses the cited inputs of §0).** Let $X$ be a smooth cubic fourfold, $m\ge2$, and $(f_1,\dots,f_m,g_1,\dots,g_m)$ a general tuple of linear forms. Put $G=f_1\cdots f_m+g_1\cdots g_m$, $D=X\cap V(G)$, $S_{ij}=X\cap V(f_i,g_j)$ and $L_{ii'jj'}=V(f_i,f_{i'},g_j,g_{j'})$ for $i\ne i'$, $j\ne j'$.

(a) $D$ is nodal. Its singular set $\Sigma$ is the union of the sets $X\cap L_{ii'jj'}$, each of three reduced points. So $\mu=3\binom m2^2$.

(b) The $S_{ij}$ are smooth cubic surfaces contained in $D$. Through a node on $L_{ii'jj'}$ pass exactly $S_{ij},S_{i'j'},S_{ij'},S_{i'j}$. The first two lie in one ruling of $Q_x$ and the last two in the other.

(c) For $c\in\mathbf Z^{m\times m}$ the link vector of $\sum c_{ij}[S_{ij}]$ is $\pm R_{ii'jj'}(c)$ at each node on $L_{ii'jj'}$. The sign depends only on the labelling of the rulings at that node.

(d) $\delta=\delta_B=(m-1)^2$, and $\Lambda_D\otimes\mathbf Q$ is spanned by the link vectors $n(S_{ij})$.

(e) The class of $\sum c_{ij}S_{ij}$ in $H_4(X,\mathbf Z)$ is $(\sum c_{ij})h^2$. Its primitive part is $0$, so every row of $D$ vanishes.

*Proof.* *Genericity.* For general forms the following hold. For $I,J\subset\{1,\dots,m\}$ with $|I|+|J|\le4$, the scheme $X\cap V(f_I,g_J)$ is smooth of dimension $4-|I|-|J|$. For $|I|+|J|\ge5$ it is empty. Both follow from Bertini's theorem for general linear sections of the smooth $X$. Let $B=X\cap V(\prod f_i)\cap V(\prod g_j)=\bigcup S_{ij}$.

*(a) Off $B$.* If $x\in D$ and $\prod f_i(x)=0$, then $\prod g_j(x)=0$, so $x\in B$. Hence $D\setminus B$ lies in $U=X\setminus V(\prod f_i\prod g_j)$. On $U$ put $\psi=\prod f_i/\prod g_j$. Replacing $g_1$ by $\lambda g_1$ turns $D\setminus B$ into $\psi^{-1}(-\lambda)$. By generic smoothness, applied to the morphism $\psi:U\to\mathbf A^1\setminus0$, this fibre is smooth for all but finitely many $\lambda$. The tuples satisfying the genericity conditions above form a dense open set $A_0$. Inside $A_0$, those for which $D\setminus B$ is singular form a constructible set. It meets the rescaling curve $\lambda\mapsto(f,\lambda g_1,g_2,\dots)$ of each point of $A_0$ in finitely many points. So it contains no nonempty open set, and for a general tuple $D$ is smooth off $B$.

*(a) On $B$.* Let $x\in B$ and let $I$ and $J$ be the sets of $f_i$ and $g_j$ vanishing at $x$. Then $|I|,|J|\ge1$ and $|I|+|J|\le4$. Write $U_I=\prod_{i\notin I}f_i(x)$ and $V_J=\prod_{j\notin J}g_j(x)$, both nonzero.
* If $|I|=|J|=1$, then $dG_x=U_Idf_i+V_Jdg_j$. Since $df_i,dg_j,dF$ are independent at $x$, $D$ is smooth at $x$.
* If $|I|=1$ and $|J|\ge2$, then $dG_x=U_Idf_i\ne0$ modulo $dF$, and $D$ is smooth at $x$. The case $|I|\ge2$, $|J|=1$ is symmetric.
* If $|I|=|J|=2$, then $x\in L_{ii'jj'}$, and $u=(f_i,f_{i'},g_j,g_{j'})$ are local coordinates of $X$ at $x$ by transversality. In them $G=u_1u_2\,U+u_3u_4\,V$ with units $U,V$, $U(x)=U_I$ and $V(x)=V_J$. This is a node.

The other cases have $|I|+|J|\ge5$ and do not occur. The line $L_{ii'jj'}$ meets $X$ transversally in three points, and the sets for different lines are disjoint, because a common point would lie on five of the forms.

*(b)* $G\in(f_i,g_j)$, so $S_{ij}\subset D$, and $S_{ij}$ is smooth by genericity. A node $x$ on $L_{ii'jj'}$ lies on $S_{kl}$ exactly when $k\in\{i,i'\}$ and $l\in\{j,j'\}$. In the coordinates $u$ the tangent cone is the smooth quadric $Uu_1u_2+Vu_3u_4=0$ in $\mathbf P^3$. The four surfaces give the lines $\{u_1=u_3=0\}$, $\{u_2=u_4=0\}$, $\{u_1=u_4=0\}$ and $\{u_2=u_3=0\}$. The first two are disjoint and so are the last two, while the first meets the third. This gives the ruling assignment.

*(c)* $n_x$ is linear in the class and $n_x(S_{kl})=\pm1$ for the four surfaces through $x$, with the signs of (b).

*(d) Lower bound.* The map $c\mapsto(R_{ii'jj'}(c))$ has kernel the additive matrices, so by (c) the $n(S_{ij})$ span a space of rank $(m-1)^2$ inside $\Lambda_D\otimes\mathbf Q$. Hence $\delta\ge(m-1)^2$.

*(d) Upper bound.* For a Cartier divisor $Y$ on a projective scheme and a finite reduced set $\Gamma$ there is an exact sequence
$$0\to\mathcal I_{\Gamma\setminus Y}(e-\deg Y)\to\mathcal I_\Gamma(e)\to\mathcal I_{\Gamma\cap Y\subset Y}(e)\to0 .$$
At a point of $\Gamma\cap Y$ the image of $\mathfrak m_x$ in $\mathcal O_Y$ is the maximal ideal of $Y$. The kernel is $\mathcal I_\Gamma\cap\mathcal I_Y=\mathcal I_Y\cdot\mathcal I_{\Gamma\setminus Y}$. So $h^1(\mathcal I_\Gamma(e))\le h^1(\mathcal I_{\Gamma\setminus Y}(e-\deg Y))+h^1(\mathcal I_{\Gamma\cap Y\subset Y}(e))$.

Apply this on $X$ with $Y_i=X\cap V(f_i)$ for $i=1,\dots,m-1$, in this order, starting in degree $d=2m-3$. Every node has two vanishing $f$'s, one of them with index below $m$. So the final residual set is empty, and its term is $h^1(\mathcal O_X(d-m+1))=0$. The term for $Y_i$ is in degree $d-(i-1)$, with the nodes on $Y_i$ but not on $Y_1,\dots,Y_{i-1}$. Inside the cubic threefold $Y_i$ apply the same inequality with the hyperplane sections $S_{ij}=Y_i\cap V(g_j)$ for $j=1,\dots,m-1$. The final residual set is again empty, and $h^1(\mathcal O_{Y_i}(k))=0$ for all $k$. So
$$\delta_B\ \le\ \sum_{i,j=1}^{m-1}h^1\bigl(S_{ij},\mathcal I_{\Gamma_{ij}}(e_{ij})\bigr),\qquad e_{ij}=2m-3-(i-1)-(j-1)=(m-i)+(m-j)-1 .$$
Here $\Gamma_{ij}$ is the set of nodes on $S_{ij}$ that lie on no $V(f_{i'})$ with $i'<i$ and on no $V(g_{j'})$ with $j'<j$. On $S=S_{ij}$, $dG|_S=(\prod_{i'\ne i}f_{i'})df_i+(\prod_{j'\ne j}g_{j'})dg_j$. So the nodes on $S$ are the zeros of $(\prod_{i'\ne i}f_{i'},\prod_{j'\ne j}g_{j'})|_S$, and
$$\Gamma_{ij}=Z\Bigl(\prod_{i'>i}f_{i'},\ \prod_{j'>j}g_{j'}\Bigr)\subset S .$$
This is a reduced complete intersection of type $(p,q)=(m-i,m-j)$ on the cubic surface $S$, with $p,q\ge1$. The Koszul sequence $0\to\mathcal O_S(-1)\to\mathcal O_S(q-1)\oplus\mathcal O_S(p-1)\to\mathcal I_\Gamma(p+q-1)\to0$, together with $h^1(\mathcal O_S(k))=0$ for all $k$ and $\omega_S=\mathcal O_S(-1)$, gives $h^1(\mathcal I_\Gamma(p+q-1))=h^2(\mathcal O_S(-1))=1$. So $\delta_B\le(m-1)^2$. Together with $\delta\le\delta_B$ and the lower bound this gives $\delta=\delta_B=(m-1)^2$, and the $n(S_{ij})$ span.

*(e)* Each $S_{ij}$ is a complete intersection of two hyperplanes in $X$, with class $h^2$. The rows are pairings with the primitive part of the class (cited: [first jets §§4–5](jet-interpolation.md), [nodal link norms, Corollary 2](nodal-link-norms.md)). ∎

*Remarks.* For $m=2$, $D$ is the section of $X$ by a quadric of rank four, with the three nodes on its vertex line and $\delta=1$. The relations $\sum_jS_{ij}=h|_D$ and $\sum_iS_{ij}=h|_D$ are the additive matrices. In degree $m$ one may also take $G=f_1\cdots f_{m-k}P+g_1\cdots g_{m-k}Q$ with general forms $P,Q$ of degree $k$. Then the surfaces form an $(m-k+1)\times(m-k+1)$ grid, whose last row and column are $X\cap V(f_i,Q)$, $X\cap V(P,g_j)$ and $X\cap V(P,Q)$, and $\delta=(m-k)^2$; the proof is the same. Only $k=1$ is used, and it gives the largest grid. Nodal hypersurfaces $f_1\cdots f_m+g_1\cdots g_m$ in $\mathbf P^4$ are a familiar source of large defect. I recalled this and did not search the literature for the statements on cubic fourfolds, so I make no novelty claim for Theorem 1.

## 2. Circuits of the grid

Put $a=m-1$ and identify the quotient by additive matrices with the border-zero matrices, that is, with $\mathbf Q^{a\times a}$. Each rectangle form is then a vector with at most four entries $\pm1$.

**Proposition 2 (local claim).** In the situation of Theorem 1 the circuit vectors of $D$ are, up to the signs of (c), the vectors $(R_{ii'jj'}(c))$ repeated on the three nodes of each line. Here $c$ is a primitive integral border-zero matrix whose vanishing rectangle forms span a hyperplane of the dual of $\mathbf Q^{a\times a}$. The largest entry of the circuit is the largest $|R_{ii'jj'}(c)|$.

*Proof.* By Theorem 1(d), $c\mapsto n(c)$ is an isomorphism from $\mathbf Q^{a\times a}$ onto $\Lambda_D\otimes\mathbf Q$, and the support of $n(c)$ is the union of the lines with $R(c)\ne0$. Let $Z(c)$ be the set of vanishing forms. If $Z(c)$ spans a hyperplane, every $c'$ with $Z(c')\supseteq Z(c)$ lies on the line through $c$, so the support is minimal. Otherwise the annihilator of $Z(c)$ contains some $c'\notin\mathbf Qc$. A suitable $c+\tau c'$ then has strictly smaller support. The entries $R_{imjm}(c)=c_{ij}$ occur, so the gcd of all entries is the gcd of $c$. ∎

**Theorem 3 (local claim; elementary).** Let $E(m)$ be the largest entry of a circuit in Proposition 2. Then
$$2^{\lfloor a/2\rfloor\lfloor a/3\rfloor}\ \le\ E(m)\ \le\ 2^{a^2},\qquad a=m-1 .$$
Moreover $E(3)=1$, $E(4)=3$, $E(5)\ge7$ and $E(6)\ge22$.

*Proof of the upper bound.* Let $c$ be the circuit and $\varphi_1,\dots,\varphi_{a^2-1}$ independent forms in $Z(c)$. The cofactor vector of the $\varphi_k$ is an integral multiple of $c$. For every form $\psi$, $\psi$ of the cofactor vector is $\pm\det[\varphi_1;\dots;\varphi_{a^2-1};\psi]$. By Hadamard this is at most $\prod\|\varphi_k\|\cdot\|\psi\|\le2^{a^2}$, since each form has norm at most $2$.

*The stacked doubling scheme (lower bound).* Relabel so that the border is the index $0$: write the border-zero matrix as $C_{rj}$ with rows and columns $0,\dots,a$ and $C_{0j}=C_{r0}=0$. The rectangle forms with a border index give three kinds of conditions: $C_{rj}=0$, *row copies* $C_{rj}=C_{rj'}$ and *column copies* $C_{rj}=C_{r'j}$. For a pair of rows $r<r'$ write $w_j=C_{rj}-C_{r'j}$. The form $R_{rr'jj'}$ says $w_j=w_{j'}$. Process the row pairs $(1,2),(3,4),\dots$ in passes, forward through the columns $1,\dots,a$ in odd passes and backward in even passes. In each pass let $r<r'$ be its rows and let the columns in pass order be $j_1,\dots,j_a$. Write $y=C_{r\cdot}$ and $z=C_{r'\cdot}$.
* Position $1$ (seed). In the first pass $C_{11}=1$ is the free parameter. Later, $y_{j_1}$ is a column copy of the first row of the previous pass, which holds that pass's final value. Then $z_{j_1}=0$. So the seed has $(y,z,w)=(V,0,V)$ with $V$ the incoming value.
* For $q=1,\dots,\lfloor a/3\rfloor$, at positions $3q-2,3q-1,3q$ (the seed is position $1$):
  * position $3q-2$, for $q\ge2$: $y$ is a row copy of the previous position and $z=0$, so $w=V$;
  * position $3q-1$: $y$ is a row copy and $w=0$, a column copy, so $z=V$;
  * position $3q$: $z$ is a row copy from position $3q-1$ and $w$ is copied from position $3q-2$, so $y=V+V=2V$.
* Remaining positions: $y$ is a row copy and $z=0$.
* If $a$ is odd, the last row is set to $0$ cell by cell.

Here $V$ denotes the current value of $y$. Every cell except $C_{11}$ is fixed by exactly one form, and each form involves only earlier cells besides its new one, with coefficient $\pm1$ at the new cell. So the $a^2-1$ forms are independent and the solution space is the line through the computed matrix $c$. The matrix is primitive because $c_{11}=1$, so by Proposition 2 it is a circuit. Each pass multiplies the value by $2^{\lfloor a/3\rfloor}$, and there are $\lfloor a/2\rfloor$ passes. The last value is a cell $c_{rj}=R_{r0j0}(c)$, an entry.

*Small values.* For $m=3$ there are $15$ circuits, all with entries in $\{0,\pm1\}$. For $m=4$ there are $4501$, with largest entries $1$, $2$ and $3$ for $337$, $2868$ and $1296$ of them. The enumerations close flats modulo $p$. This is exact: by the upper-bound argument every maximal minor of the forms has absolute value at most $2^{a^2}$, which is $16$ for $m=3$ and $512$ for $m=4$, below $p$. So the matroids over $\mathbf F_p$ and over $\mathbf Q$ coincide. Simulated annealing found circuits with entries $7$ for $m=5$ and $22$ for $m=6$. The verifier lists and checks them. ∎

*Remark (why passes are needed).* Suppose instead that each column is fixed from earlier columns, as in a single pass through all $a$ rows. A column has $a$ unknowns, and its conditions copy differences $C_{r'j'}-C_{rj'}$ from earlier columns $j'$ along a spanning tree on the rows $\{0,\dots,a\}$. So its entries are at most $2a$ times the previous maximum, and such schemes give entries at most $4(2a)^{a-1}$. The stacked scheme revisits every column $\lfloor a/2\rfloor$ times. A beam search over forward schemes on strips of two and three rows found growth rates of about $2^{0.40}$ and $2^{0.66}$ per column. Stacked as above, this suggests $\log_2E(m)\gtrsim0.22\,m^2$. That is a numerical observation and is not used.

## 3. Consequences

**Corollary 4.** For every smooth cubic fourfold $X$ and every $m\ge2$,
$$E_X(m)\ \ge\ E(m)\ \ge\ 2^{\lfloor(m-1)/2\rfloor\lfloor(m-1)/3\rfloor},\qquad \log_2E_X(m)\ \ge\ \frac{(m-2)(m-3)}6 .$$
Also $E_X(4)\ge3$, $E_X(5)\ge7$, $E_X(6)\ge22$ and $E_X(7)\ge64$. The maximum of $\|n\|^2$ over the link circuits of degree $m$ is at least $3E(m)^2$, since each entry occurs at three nodes.

*Proof.* Theorem 1 and Proposition 2 for a general tuple, and Theorem 3. Use $\lfloor(m-1)/2\rfloor\ge(m-2)/2$ and $\lfloor(m-1)/3\rfloor\ge(m-3)/3$. ∎

The table compares $\log_2$ of the bounds on every smooth cubic fourfold. The predecessor column is the larger of its Corollary 9(1) and 9(2).

| $m$ | $10$ | $21$ | $40$ | $100$ | $1000$ |
| --- | --- | --- | --- | --- | --- |
| this note | $12$ | $60$ | $247$ | $1617$ | $166167$ |
| [degenerate interpolation, Cor. 9](degenerate-interpolation.md) | $3.9$ | $6.3$ | $13.4$ | $50.5$ | $987.8$ |

*Relation to the earlier notes.* The answer to the question of [quadric-cone residuals §10](quadric-cone-residuals.md) is that entries $2^{cm^2}$ exist on every smooth cubic fourfold, with $c\ge1/6-o(1)$. The predecessor's Proposition 11 bounds cone-pair lattices by $m^{t+1}$. It does not apply here: every node of the grid lies on four components, two in each ruling. The question of its §8 about $t\gg m$ cones is therefore not needed for growth $e^{cm^2}$; it remains open as stated. The grid also gives entry $3$ in degree four on every smooth cubic fourfold. Before, the smallest degree with a local-claim proof of an entry $\ge2$ on every smooth cubic fourfold was $m=10$ (predecessor, Theorem 8 with $t=2$, $b=5$, or Corollary 9(1)). The plane-free remarks in [chained cones](chained-cone-circuits.md) and [ruling-cone circuits](ruling-cone-circuits.md) are unproved sketches. Entry $3$ in degree four was a local claim on every smooth cubic fourfold containing a plane ([ruling-cone circuits, Theorem 4](ruling-cone-circuits.md) with $a=3$, $m=4$) and on one explicit fourfold with four planes ([triple-point circuit, Theorem 6](triple-point-circuit.md)). It does not reach the degree-three question of [nodal link norms §9](nodal-link-norms.md): in degree three the grid has only unit entries.

## 4. An upper-bound lemma

**Lemma 5 (elementary).** Let $\Lambda\subset\mathbf Z^N$ be a lattice of rank $\delta$ and let $v_1,\dots,v_\delta\in\Lambda$ be linearly independent. Then every primitive integral vector $n$ of minimal support in $\Lambda\otimes\mathbf Q$ satisfies
$$\|n\|^2\ \le\ \det(v_i\cdot v_j)\ \le\ \prod_i\|v_i\|^2,\qquad\text{and}\qquad |n_x|\le\max_J|\det M_J| ,$$
where $M$ is the $\delta\times N$ matrix with rows $v_i$ and $J$ runs over the $\delta$-subsets of columns.

*Proof.* Let $Z$ be the zero set of $n$. The vectors of $\Lambda\otimes\mathbf Q$ vanishing on $Z$ form the line $\mathbf Qn$, so $M_Z$ has rank $\delta-1$. Choose $I\subset Z$ with $|I|=\delta-1$ and $\operatorname{rank}M_I=\delta-1$. Let $\gamma$ be the vector of signed $(\delta-1)$-minors of $M_I$. Then $v=\gamma^TM$ is integral and lies in $\Lambda$. Its $k$-th entry is $\pm\det M_{I\cup\{k\}}$ by cofactor expansion. It vanishes on $I$ and is nonzero, so $v=\kappa n$ with $\kappa\in\mathbf Z\setminus\{0\}$. By Cauchy–Binet, $\|v\|^2=\sum_k\det M_{I\cup\{k\}}^2\le\sum_J\det M_J^2=\det(MM^T)$. Hadamard gives the last inequality. ∎

So an explicit bound $\log E_X(m)=O(g(m))$ would follow from a $\mathbf Q$-basis of $\Lambda_D$ by link vectors with $\sum_i\log\|v_i\|^2=O(g(m))$. For the grid the basis $n(S_{ij})$ has $\|n(S_{ij})\|^2=3(m-1)^2$, and the lemma gives only $\log E=O(m^2\log m)$. The direct bound of Theorem 3 is sharper. The lemma is the Hadamard argument of [quadric-cone residuals §10](quadric-cone-residuals.md) and of the predecessor's Proposition 11, without the hypothesis that the spanning vectors come from components smooth at the nodes.

## 5. Failed and limited arguments

* *Random hyperplanes.* Spanning hyperplanes chosen by random greedy selection of rectangle forms had largest entries $1,2,3,2,2$ for $m=3,\dots,7$ in a few hundred trials each. Large circuits are rare, and a search alone would have suggested bounded entries. The stacked scheme was found by hand.
* *Forward column schemes.* As in the Remark after Theorem 3, any scheme that fixes the columns one at a time gives entries at most $4(2a)^{a-1}$, which is $e^{O(m\log m)}$. This rules out the simplest designs. The stacked scheme avoids the bound by revisiting every column.
* *Degree three.* The grid in degree three has $\delta=4$ and only unit entries, by exhaustive enumeration. So it does not answer the degree-three question of [nodal link norms §9](nodal-link-norms.md).
* *Cones.* I did not pursue the predecessor's chain of $t\gg m$ cones. Its two missing maximal-rank statements are not needed for the growth question.

## 6. Checks run

* `/tmp/hodge-venv/bin/python -B checks/grid_sections.py` (Python 3.13, no third-party packages). It runs in about ten seconds and prints five part headers, twenty-nine lines beginning with `ok`, eight informational lines and then `all checks passed`. With `--exhaustive4` it also enumerates all $4501$ circuits for $m=4$ in about seven to eight minutes and prints one more `ok` line and one more informational line. Ranks are computed modulo $p=2147483629$. A rank modulo $p$ of an integral matrix is a lower bound for its rank over $\mathbf Q$. Every corank-one claim is certified together with an explicit integral kernel vector.
  * *Part A, exact.* For $2\le m\le8$ the rectangle map has rank $(m-1)^2$. The lower bound is a rank modulo $p$, and the upper bound comes from $2m-1$ independent additive matrices in the kernel. The counts of Theorem 1 are checked as arithmetic identities only: $m^2\cdot3(m-1)^2=4\mu$, $\sum_{i,j<m}3(m-i)(m-j)=\mu$ for the sweep, and $e_{ij}=(m-i)+(m-j)-1$. The Koszul count gives $h^1=1$ for complete intersections of type $(p,q)$ on a cubic surface for $p,q<30$. A cross-check of the ruling signs uses the polarized norm identity of [nodal link norms, Theorem 1](nodal-link-norms.md). For $y=\sum c_{ij}S_{ij}$ it reads $\|n\|^2=3(\sum c)^2-\sum c_{ij}c_{kl}\,C_{ij}\cdot C_{kl}$ on $B_s=D\cap D'$. Here $C_{ij}^2=6m-3m^2$, $C_{ij}\cdot C_{kl}=3m$ if the surfaces share a curve and $0$ otherwise. The identity holds for random integral $c$ and $m\le8$. Without the opposite signs for surfaces sharing a curve it would fail. The parity rule of [nodal link norms, Proposition 6](nodal-link-norms.md) also holds, but it holds for any signs and tests nothing about them.
  * *Part B, exact.* For $3\le m\le14$ the stacked scheme consists of $a^2-1$ triangular forms of rank $a^2-1$. Its matrix is primitive and vanishes on them. Its zero set has rank $a^2-1$, and its largest cell is $2^{\lfloor a/2\rfloor\lfloor a/3\rfloor}$. For $m=13$ and $14$ this is $2^{24}$.
  * *Part C, exact.* All $15$ circuits for $m=3$, with largest entry $1$. The records for $m=4,5,6$ are primitive circuits with largest entries $3$, $7$ and $22$.
  * *Part D, modulo $p$, over integral data.* On the Fermat cubic $\sum x_k^3$ with random integral forms, any five independent and any six spanning, for $m=3,4,5$. On each line $L_{ii'jj'}$ the cubic $F|_L$ has nonzero discriminant. The remaining $f$'s and $g$'s have nonzero resultant with $F|_L$. The conditions $G'|_L\in(F|_L)$ for $G'\in S_{2m-3}$ have rank $\mu-(m-1)^2$ modulo $p$. The matrices lie in $\mathbf Z_{(p)}$ because $F(P_0)$ is a unit modulo $p$. So $h^1(\mathcal I_\Sigma(2m-3))\le(m-1)^2$ for the scheme $\Sigma=\bigcup X\cap L_{ii'jj'}$, with $\mu=27,108,300$.
  * *Part E.* Both inequalities of Lemma 5 on random integral lattices, and the table of §3.
* The controls `checks/marked_circuits.py` (20 marked nodes, rank 19) and `checks/marked_obstruction.py` (motion ranks 8 and 7) were rerun and pass.

Not machine-checked: the genericity and generic-smoothness arguments of Theorem 1(a), the residual inequality in general, Proposition 2 beyond the cases enumerated, and the cited inputs. In Part D, smoothness of $D$ off the lines is not checked. A SymPy Gröbner basis of the singular scheme for $m=3$, which would have settled that case, did not finish in ten minutes, and I stopped it.

## 7. Review

One fresh read-only referee reviewed the draft and the verifier. The repository's `hodge-referee` agent was not available as a subagent type in this session. As [automatic rounds](automatic-round.md) prescribes, I launched the review through the Agent tool with the model alias `opus`, extra-high effort and the referee's instructions. The requested model was Opus 5.6. The referee reported running as Opus 5.5 (`claude-opus-5-5`), and I did not retry. It changed no repository file and wrote throwaway scripts only in a scratch directory outside the repository.

* **What the referee ran.**
  * The verifier, with the counts of §6, and `--exhaustive4`, which took about eight minutes.
  * An independent enumerator, a depth-first search with canonical augmentation, the border at the last index and exact normals. It found $15$ circuits for $m=3$. For $m=4$ it found $4501$ with the split $337/2868/1296$, and it confirmed that every closure modulo $p$ equals the exact zero set.
  * An exact SymPy check of the records ($3$, $7$, $22$). It also implemented the stacked scheme from the prose of §2 alone and checked it exactly for $a\le10$.
  * The node-scheme computation of Part D on a random integral cubic instead of the Fermat cubic, with $h^1=4$ and $9$ for $m=3$ and $4$.
  * The controls, and primality of $p$.
* **Verdicts.** Supported, as local claims modulo the cited inputs $\delta\le\delta_B$ and the $\pm1$ ruling rule: Theorem 1, including the rescaling argument for smoothness off $B$ and the residual sweep; Proposition 2; Theorem 3; Corollary 4; and Lemma 5. Smoothness of the $S_{ij}$ or the $Y_i$ is not needed for the defect bound, only for the unit entries, where transversality gives it. The predecessor's Proposition 11 correctly does not apply. Betti rationality is neither used nor claimed. The only algebraic classes are the complete-intersection surfaces, whose primitive parts vanish. As a sanity check, the referee recalled that the classical quintic $f_1\cdots f_5+g_1\cdots g_5$ in $\mathbf P^4$ has $100$ nodes and defect $16$, matching the pattern.
* **Repairs made.**
  * The remark on forms $P,Q$ of degree $k$ was wrong. As first written, $\deg G$ would be $m+k-1$, and the grid size was off by one. It now uses $f_1\cdots f_{m-k}P+g_1\cdots g_{m-k}Q$, an $(m-k+1)\times(m-k+1)$ grid and $\delta=(m-k)^2$. It is not used.
  * The exactness of the enumerations modulo $p$ is now justified: all maximal minors are at most $2^{a^2}<p$.
  * The parity rule is no longer described as a test of the signs; only the norm identity tests them. The bookkeeping in Part A is described as arithmetic only. The vacuous rank test in Part A is replaced by a certified upper bound from $2m-1$ independent additive matrices. Part E now also tests $|n_x|\le\max_J|\det M_J|$. The verifier states its expected output and runtime.
  * The earlier results are attributed precisely. Plane-free entries $\ge2$ below $m=10$ were sketched, not proved. Entry $3$ in degree four comes from [ruling-cone circuits, Theorem 4](ruling-cone-circuits.md) on fourfolds with a plane and from [triple-point circuit, Theorem 6](triple-point-circuit.md) on one fourfold.
  * The quantifier in §8 now reads “some link circuit of some nodal $D$”. The constant is stated as $c\ge1/6-o(1)$, and the title says “at least”.
  * An uncited bound $\delta\le h^0(\mathcal O_X(2m-3))$ in §8 was removed, since $\delta_B\le\mu$ is all that holds in general. An over-broad citation in §0 was narrowed.
* **Escalation.** The referee found no gap and no substantive disagreement, only the repairs above. The result calibrates a case where the Hodge conjecture is known. So, as in the predecessor, the one permitted escalation to Fable 5.2 was not used. The weakest points are the cited unrefereed inputs: the inequality $\delta\le\delta_B$ from [first jets §4](jet-interpolation.md) and the ruling rule of [nodal link norms, Example 4.1](nodal-link-norms.md). No explicit nodal section is certified to have no singular points off the lines.

## 8. First remaining gap and next question

The general gap is unchanged. For a nonzero rational primitive Hodge class $\alpha$, one must show that some row in the proven range pairs nontrivially with $\alpha$. Cubic fourfolds satisfy the Hodge conjecture [Zucker], so these examples only calibrate the finite tests. For those tests the note establishes the following. On every smooth cubic fourfold and for every $m\ge2$, some link circuit of some nodal $D\in|\mathcal O_X(m)|$ has an entry at least $2^{\lfloor(m-1)/2\rfloor\lfloor(m-1)/3\rfloor}$. The section is built from $2m$ general linear forms. Within that family the growth is $2^{\Theta(m^2)}$. These circuits have zero rows.

**Next question.** Is $\log E_X(m)=O(m^2)$ for every nodal $D\in|\mathcal O_X(m)|$, or can the defect be used for more? By Lemma 5, a bound $e^{O(m^2)}$ would follow from a basis of $\Lambda_D\otimes\mathbf Q$ by link vectors with $\sum\log\|v_i\|^2=O(m^2)$. Two tests are concrete. First, find the largest defect of a nodal $D\in|\mathcal O_X(m)|$: the grid has $\delta=(m-1)^2$, while the only general bound used here is $\delta\le\delta_B\le\mu$. Second, find nodal sections with circuits whose rows are nonzero and whose entries grow like $2^{cm^2}$. For instance, on an $X$ containing a plane, ask whether the plane can be added to a grid section without destroying nodality.

## References

* Repository: [degenerate interpolation](degenerate-interpolation.md) Theorem 8, Corollary 9, Propositions 10 and 11, §8; [quadric-cone residuals](quadric-cone-residuals.md) Lemma 3, §10; [triple-point circuit](triple-point-circuit.md) Theorem 6; [ruling-cone circuits](ruling-cone-circuits.md) Theorem 4 and the Remark after Corollary 5; [chained cones](chained-cone-circuits.md), first Remark after Corollary 7; [cubic link defect](cubic-link-defect.md) §0; [nodal link norms](nodal-link-norms.md) §1, Theorem 1, Corollary 2, Example 4.1, Proposition 6, §9; [first jets](jet-interpolation.md) §§4–5; [automatic rounds](automatic-round.md) for the review procedure.
* R. Hartshorne, *Algebraic Geometry*, Springer 1977: III.10.7 (generic smoothness), III.10.9 (Bertini), III.7 (Serre duality). Recalled, not consulted.
* S. Zucker, The Hodge conjecture for cubic fourfolds, *Compositio Math.* 34 (1977) 199–209.
