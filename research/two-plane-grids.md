# Two planes in a grid: link circuits with saturated discriminant $2^{\Omega(m^2)}$, and conic nodes that pin a plane only to first order

**1 January 2027 · AI-assisted working note, unrefereed.** Base revision [bc78253](https://github.com/Koschnag/hodge-nodal-sections/commit/bc78253) of `research/claude`. The predecessor is [plane grids](plane-grid-circuits.md). Its §8 asked whether the saturated discriminant of the class of a link circuit is bounded by a polynomial in $m$. It proposed two disjoint planes in the cells $(1,1)$ and $(2,2)$ of a grid as a test, followed by an equinodal deformation over the corresponding $C_d$. This note carries out both steps. Claude wrote it in a scheduled Claude Code session configured for Opus 5.6. The runtime reported Opus 5.6 at the start and Opus 5.5 from the first tool calls on, so the main pass ran on Opus 5.5. The review is recorded in §8. **Scope.** All classes here are combinations of planes and complete-intersection surfaces, and the Hodge conjecture for cubic fourfolds is known [Zucker 1977]. The note calibrates the finite tests and the deformation criterion of this repository and makes no progress on the Hodge conjecture. *Local claim* marks arguments of this note. *Cited* marks repository notes, themselves unrefereed, and published results.

[Plane grids](plane-grid-circuits.md) · [Product grids](product-grid-circuits.md) · [Equinodal dimension count](equinodal-dimension-count.md) · [Equinodal smoothness](equinodal-smoothness.md) · [Checks](../checks/two_plane_grids.py)

## Summary

1. **Two-plane grids (Theorem 1; local claim modulo cited inputs).** Let $X$ be a smooth cubic fourfold with disjoint planes $P_1,P_2$, and $m\ge3$. Put $f_1,g_1$ in $W_1=H^0(\mathcal I_{P_1}(1))$, $f_2,g_2$ in $W_2=H^0(\mathcal I_{P_2}(1))$ and take the other forms general. Then $D=X\cap V(f_1\cdots f_m+g_1\cdots g_m)$ is nodal with $\mu=3\binom m2^2+4m+4$ nodes. For $m\ge6$, $\delta=\delta_B=(m-1)^2+2$, and the link lattice is spanned over $\mathbf Q$ by $P_1,Q_1,P_2,Q_2$ and the other grid surfaces. For $m=4,5$ the same holds on a dense open set of data, by an exact certificate.
2. **Saturated discriminants (Theorem 2, Corollary 3).** For every $m\ge5$ (for $m=5$ on that dense open set), the stacked circuit of [product grids, Theorem 3](product-grid-circuits.md) transfers to a link circuit of class $Ah^2+[P_1]+2^{k}[P_2]$ with $k=\lfloor\frac{m-1}2\rfloor\lfloor\frac{m-1}3\rfloor$. The lattice $\langle h^2,[P_1]+2^k[P_2]\rangle$ is saturated, with discriminant $8\cdot4^k-2^{k+1}+8$. This answers the first part of the predecessor's question. On every smooth cubic fourfold with two disjoint planes, some link circuit of a general two-plane grid section of degree $m$ has saturated discriminant $2^{\Omega(m^2)}$. For the one-plane grids of the predecessor it is always $8$.
3. **Conic nodes pin a plane to first order (Theorem 4; local claim, every $m\ge1$).** Let $D\in|\mathcal O_X(m)|$ contain $P\cup Q=X\cap\Lambda$ for a $3$-space $\Lambda\supset P$, with its $2m+2$ singular points on the conic $C=P\cap Q$. Then every first-order deformation of the pair $(F,G)$ that keeps these $2m+2$ nodes keeps $P$ to first order. The proof is a residue identity on $C\cong\mathbf P^1$.
4. **The first-order criterion fails for every two-plane circuit (Corollary 5).** Let $n$ be any link circuit of a two-plane grid with $t_1t_2\ne0$, and $S$ its support. The differential of the partial equinodal incidence $I_S\to S_3$ has image the tangent space of the two-plane locus $B_\Gamma$, of codimension $2$. So $\rho_S=2=c_\Gamma$, while the Hodge locus $B_v$ of the class is a branch of $C_d$ of codimension $1$. The first-order test of [equinodal dimension count, Proposition 6](equinodal-dimension-count.md) and [equinodal smoothness, Corollary B](equinodal-smoothness.md) cannot transport such a circuit to $C_d$. By topology, $\pi(I_S)\subset B_v$ (Lemma 6).
5. **The pinning is only first order (Propositions 7 and 8).** For $m=4,5$ the full incidence $I_\Sigma$ is smooth and equals the family of two-plane grid sections. At $m=4$ the circuit's incidence $I_S$ is strictly larger, by Krull's bound, so its nodes do not force all nodes. For the $2m+2$ conic nodes alone, $I_K$ is a smooth complete intersection for every $m$, when these points are ordinary nodes. A second-order obstruction computed exactly over $\mathbf F_p$ shows that $I_K\to S_3$ is open at the explicit seeds with $m=2,3,4,5$, and for both conics together at $m=4$. At $m=1$ the obstruction vanishes identically and $I_K$ is the $C_8$-family. So Theorem 4 is not an all-order obstruction. Whether $I_S\to B_v$ is open, or at least has image with nonempty interior in $B_v$, is open (§9).
6. **Checks.** [checks/two_plane_grids.py](../checks/two_plane_grids.py) verifies the extended lattice, the transferred circuits for $4\le m\le20$, explicit sections on an integral cubic with two planes for $m=4,5$, and the second-order obstructions for $m=1,\dots,5$. It prints $52$ `ok` lines. An independent referee pass is recorded in §8.

## 0. Conventions

As in the predecessor and [cubic link defect §0](cubic-link-defect.md). $X=V(F)\subset\mathbf P^5$ is a smooth cubic fourfold, $S_k=H^0(\mathcal O_{\mathbf P^5}(k))$, and $D=X\cap V(G)\in|\mathcal O_X(m)|$ is nodal with node set $\Sigma$, $\mu=|\Sigma|$, $\nabla G(\hat x)=c_x\nabla F(\hat x)$ at a node and $\delta_B=h^1(\mathcal I_\Sigma(2m-3))$. The link lattice $\Lambda_D$ has rank $\delta\le\delta_B$ (cited: [first jets §4](jet-interpolation.md), first inclusion of the Claim). A smooth surface of $D$ through a node has entry $\pm1$ there, with the sign of the ruling of its tangent line (cited: [nodal link norms, Example 4.1](nodal-link-norms.md)).

**Two planes.** $P_1,P_2\subset X$ are disjoint planes and $W_k=H^0(\mathcal I_{P_k}(1))$. Then $W_1\oplus W_2=S_1$. For a basis $l_1,l_2,l_3$ of $W_k$ write $F=\sum_il_iq^{(k)}_i$ as in the predecessor's §0, with $\gamma_k=(q^{(k)}_i|_{P_k})_i:P_k\to\mathbf P^2$ finite. For $f_k,g_k\in W_k$ independent, $\Lambda_k=V(f_k,g_k)$ and $X\cap\Lambda_k=P_k\cup Q_k$ with $C_k=P_k\cap Q_k$. Along $C_k$, $dF=a_k\,df_k+b_k\,dg_k$ with $a_k,b_k$ without common zero. The *join map* $\varphi:\mathbf P^5\setminus(P_1\cup P_2)\to\mathbf P(W_1^\vee)\times\mathbf P(W_2^\vee)$ evaluates the forms of $W_1$ and of $W_2$. For $f\in W_1$, $V(f)\setminus(P_1\cup P_2)$ is the preimage of a line times $\mathbf P^2$, and similarly for $W_2$.

**Indices.** Grid rows and columns are $1,\dots,m$, the planes sit in the cells $(1,1)$ and $(2,2)$, and the sweep of §1 uses the border index $m$. The verifier uses the border index $0$ and free cells $1,\dots,m-1$; relabelling rows and columns does not change the matroid.

**Extended forms.** Coordinates $(c,c_{Q_1},c_{Q_2})$ with $c\in\mathbf Q^{m\times m}$; the cells $c_{11},c_{22}$ are also written $c_{P_1},c_{P_2}$. The forms are:
* $R_{ii'jj'}$ for rectangles with neither $(1,1)$ nor $(2,2)$ as a corner (three nodes);
* for rectangles with exactly one special corner $(k,k)$: $R^{P_k}=R$ (one node) and $R^{Q_k}$, with $c_{kk}$ replaced by $c_{Q_k}$ (two nodes);
* for the one rectangle $\{1,2\}\times\{1,2\}$ with both special corners: the versions $(P_1,Q_2)$, $(Q_1,P_2)$ and $(Q_1,Q_2)$, one node each. The version $(P_1,P_2)$ is **not** a node form;
* the conic forms $\kappa_k=c_{P_k}-c_{Q_k}$ ($2m+2$ nodes each).

Vectors annihilated by all forms are additive matrices with $c_{P_k}=c_{Q_k}$. So the quotient $V_m$ has dimension $m^2+2-(2m-1)=(m-1)^2+2$, with border-zero coordinates as in the predecessor.

**Incidences.** For $S\subseteq\Sigma$ let $I_S\subset S_3\times S_m$ be the germ at $(F,G)$ of pairs whose divisor has a node near each $x\in S$. It is cut out by the critical values $v_x$, $x\in S$, and $dv_x(F',G')=G'(\hat x)-c_xF'(\hat x)$. This is cited from [equinodal dimension count, Proposition 1(b),(d)](equinodal-dimension-count.md) and [equinodal smoothness §0](equinodal-smoothness.md). Put $E_S=\operatorname{ev}_S(S_m)+c\cdot\operatorname{ev}_S(S_3)\subset\mathbf C^S$. The Zariski tangent space $T_S$ has dimension $56+\dim S_m-\dim E_S$, and $\pi:I_S\to S_3$ is the projection. Its differential has image of codimension $\rho_S=\dim E_S-\dim\operatorname{ev}_S(S_m)$. $B_\Gamma\subset S_3$ is the germ of cubics containing two disjoint planes near $P_1,P_2$, smooth of codimension $2$. Its tangent space is the intersection of the first-order Hodge conditions $T_{[P_1]}$ and $T_{[P_2]}$, which are independent because the derivative of the period map is an isomorphism ([equinodal dimension count §2](equinodal-dimension-count.md), cited). For a class $v$ with nonzero primitive part, $B_v$ is its Hodge germ, smooth of codimension $1$ ([equinodal dimension count §2](equinodal-dimension-count.md)).

## 1. The two-plane grid section

**Theorem 1 (local claim; uses the cited inputs of §0).** Let $X$ be a smooth cubic fourfold with disjoint planes $P_1,P_2$, and $m\ge3$. Let $(f_1,g_1)\in W_1^2$, $(f_2,g_2)\in W_2^2$ and $f_3,\dots,f_m,g_3,\dots,g_m\in S_1$ be general. Put $G=f_1\cdots f_m+g_1\cdots g_m$, $D=X\cap V(G)$, $S_{ij}=X\cap V(f_i,g_j)$ for $(i,j)\ne(1,1),(2,2)$, $L_{ii'jj'}=V(f_i,f_{i'},g_j,g_{j'})$, $U_k=\prod_{i\ne k}f_i$ and $V_k=\prod_{j\ne k}g_j$.

(a) $Q_k$ is a smooth quadric surface and $C_k$ a smooth conic. $D$ is nodal. Its nodes are the three reduced points of $X\cap L_{ii'jj'}$ on each line, and the $2m+2$ zeros $\Sigma_{C_k}$ of $\rho_k=U_kb_k-V_ka_k$ on $C_k$, for $k=1,2$. A line in $\Lambda_k$ other than $L_{1212}$ has one node on $P_k\setminus C_k$ and two on $Q_k\setminus C_k$. The line $L_{1212}=\Lambda_1\cap\Lambda_2$ meets $X$ in a point $a\in P_1\cap Q_2$, a point $b\in Q_1\cap P_2$ and a point $c\in Q_1\cap Q_2$. So $\mu=3\binom m2^2+4m+4$.

(b) $D$ contains $P_k,Q_k$ and the smooth cubic surfaces $S_{ij}$. $S_{12}$ contains the disjoint lines $P_1\cap V(g_2)$ and $P_2\cap V(f_1)$, and similarly for $S_{21}$. At the nodes of lines other than $L_{1212}$ the surfaces and rulings are as in the predecessor's Theorem 1(b). At $a$ exactly $P_1,Q_2,S_{12},S_{21}$ pass, with $P_1,Q_2$ in one ruling. At $b$ the surfaces are $Q_1,P_2,S_{12},S_{21}$, and at $c$ they are $Q_1,Q_2,S_{12},S_{21}$, in the same pattern. At a node of $\Sigma_{C_k}$ exactly $P_k,Q_k$ pass, in opposite rulings.

(c) For $y=\sum c_{ij}S_{ij}+\sum_k(c_{P_k}P_k+c_{Q_k}Q_k)$ the link vector is, up to ruling signs, the value of the extended form of each node.

(d) For $m\ge6$, $\delta=\delta_B=(m-1)^2+2$, and $\Lambda_D\otimes\mathbf Q$ is spanned by the link vectors of the surfaces in (b). For $m=4,5$ the same conclusion holds for data in a dense open subset of the irreducible parameter space of $(X,P_1,P_2,\text{forms})$.

(e) $[y]=Ah^2+t_1[P_1]+t_2[P_2]$ with $A=\sum_{(i,j)\ne(1,1),(2,2)}c_{ij}+c_{Q_1}+c_{Q_2}$ and $t_k=c_{P_k}-c_{Q_k}$. $\langle h^2,P_1,P_2\rangle$ has Gram matrix $\left(\begin{smallmatrix}3&1&1\\1&3&0\\1&0&3\end{smallmatrix}\right)$ of determinant $21$, and $\operatorname{disc}\langle h^2,t_1P_1+t_2P_2\rangle=8t_1^2+8t_2^2-2t_1t_2$.

*Proof.* The argument of the predecessor's Theorem 1 carries over once the new strata are controlled. Only the changes are given.

*Step 0: the planes.* Steps 0(i)–(iii) of the predecessor apply to each plane. Let $E_k\subset P_k$ be the finite set of singular points of $X\cap V(f_k)$ and of $X\cap V(g_k)$, and $E=E_1\cup E_2$. A form of $W_2$ restricts to a general linear form on $P_1$, since $W_2\to H^0(\mathcal O_{P_1}(1))$ is an isomorphism. So general $f_2,g_2$ vanish at no point of $E_1$, and symmetrically for $E_2$.

*Step 1: general forms.* Put $X^\circ=X\setminus(P_1\cup P_2)$. For $A\subseteq\{f_1,g_1,f_2,g_2\}$, $X^\circ\cap V(A)=(\varphi|_{X^\circ})^{-1}(Z_A)$, where $Z_A$ is a product of intersections of lines in the two factors. Pairs of distinct lines form one orbit of $PGL_3$. By Kleiman's transversality theorem for the transitive action of $PGL_3\times PGL_3$ on $\mathbf P^2\times\mathbf P^2$ [Hartshorne III.10.8], every $X^\circ\cap V(A)$ is smooth of dimension $4-|A|$ for general special forms. On $P_k$ the strata are $P_k\setminus C_k$ and $C_k$, cut by the restrictions of the forms of $W_{3-k}$, which are general. The strata of the predecessor's Step 1 are replaced by all these sets. Conditions (T) and (E) are imposed for $f_3,\dots,g_m$ as there, and (E) also for $f_{3-k},g_{3-k}$ on $E_k$.

*Step 2: singular points on the grid surfaces.* Let $x\in D\cap B$ and $I,J$ be the index sets of the vanishing forms.
* $x\in X^\circ$: the differentials of $F$ and of all vanishing forms are independent, by Kleiman for the special ones and by (T) for the others. The predecessor's analysis gives a node exactly when $|I|=|J|=2$, with local coordinates the four forms. This includes $c\in Q_1\cap Q_2$ and the quadric nodes of lines in $\Lambda_k$.
* $x\in P_1$, so $1\in I\cap J$; the case $x\in P_2$ is symmetric. At $x$ the differentials of the forms of $W_2$ lie in $W_2$, which is independent of $W_1\ni dF_x,df_1,dg_1$. If $x\notin C_1$, the predecessor's case "$1\in I\cap J$, $x\notin C$" applies verbatim, with $f_2,g_2$ among the forms of $I',J'$. If $x\in C_1$, its case "$x\in C$" applies and gives the nodes $\Sigma_{C_1}$. The point $a$ is the node with $I=J=\{1,2\}$ on $P_1$.

Each line $L_{ii'jj'}$ meets $X$ in three reduced points. For lines in $\Lambda_k$ other than $L_{1212}$ this is the predecessor's count. For $L_{1212}$, the line meets $P_1$ in one point $a\notin C_1$, transversally inside $\Lambda_1$, since the two forms $f_2,g_2$ are general on $P_1$. Symmetrically it meets $P_2$ in $b$. The third point $c$ lies in the $0$-dimensional smooth stratum $X^\circ\cap V(f_1,g_1,f_2,g_2)$.

*Step 3.* The local computation at the conic nodes is the predecessor's Step 3 for each plane.

*Step 4: genericity.* Rescale $g_1\mapsto\lambda_1g_1$ and $g_2\mapsto\lambda_2g_2$, which preserves $W_1,W_2$ and all zero loci of Steps 0–2. Then $G$ becomes $\prod f+\lambda\prod g$ with $\lambda=\lambda_1\lambda_2$, and $\rho_k$ becomes $U_kb_k-\lambda V_ka_k$. The pencils $\langle U_kb_k,V_ka_k\rangle$ on $C_k$ are base-point free by (T) and (E). As in the predecessor, for all but finitely many $\lambda$ both $\rho_k$ are squarefree and $D\setminus B$ is smooth. This proves (a).

*(b)* $S_{12}$ is smooth: off the planes by Kleiman, and at $x\in P_2\cap V(f_1)$ because $dF_x\in\langle f_1,g_2\rangle\cap W_2=\langle g_2\rangle$ only on $E_2$, where $f_1\ne0$ by Step 0. At $a$, in the coordinates $u=(f_1,f_2,g_1,g_2)$ the tangent cone is $U'u_1u_2+V'u_3u_4$ with units $U',V'$. Near $a$, $X\cap\Lambda_1=P_1$ and $X\cap\Lambda_2=Q_2$. The tangent lines of $P_1,Q_2,S_{12},S_{21}$ are $\{u_1=u_3=0\}$, $\{u_2=u_4=0\}$, $\{u_1=u_4=0\}$ and $\{u_2=u_3=0\}$. The first two are disjoint and so are the last two. The points $b$ and $c$ are treated in the same way.

*(c)* As in the predecessor.

*(d) Lower bound.* By (c) the link map factors through $V_m$, with rank $\dim V_m=(m-1)^2+2$ (Part A of the verifier, for $3\le m\le9$). For general $m$, the border-zero coordinates are node values: $c_{ij}=R_{imjm}$ for non-special cells, $c_{P_k}=R^{P_k}_{kmkm}$ and $c_{Q_k}=R^{Q_k}_{kmkm}$. So the forms span $V_m^\vee$. Hence $\delta\ge(m-1)^2+2$.

*(d) Upper bound, $m\ge6$.* Run the predecessor's sweep, along $X\cap V(f_i)$ for $i=1,\dots,m-1$ and inside along $V(g_j)$ for $j=1,\dots,m-1$. The pieces $(i,j)\ne(1,1),(2,2)$ are reduced complete intersections of type $(m-i,m-j)$ on the cubic surfaces $S_{ij}$, with $h^1=1$ in degree $(m-i)+(m-j)-1$. This includes $S_{12},S_{21}$: for instance the piece $(2,1)$ contains the nodes of the lines $L_{2i12}$, which lie on the reduced curve $S_{21}\cap V(g_2)=(P_2\cup Q_2)\cap V(g_1)$. The piece $(1,1)$ is the predecessor's. It contains $a,b,c$ among the nodes $\{U_1=V_1=0\}$ on $P_1\cup Q_1$. For $m\ge4$ it contributes at most $2$, by Hilbert–Burch on $P_1$ and Koszul on $Q_1$.

*The piece $(2,2)$.* It consists of the nodes on $P_2\cup Q_2$ off $V(f_1)\cup V(g_1)$, in degree $e=2m-5$. These are:
* $\Gamma_P$, the $(m-2)^2$ nodes on $P_2\setminus C_2$ of the lines $L_{2i2j}$ with $i,j\ge3$;
* $\Gamma_Q$, their $2(m-2)^2$ nodes on $Q_2\setminus C_2$;
* $\Sigma_{C_2}$, which meets neither $V(f_1)$ nor $V(g_1)$ by (E).

Apply the residual inequality on $\Lambda_2\cong\mathbf P^3$ first with the plane $P_2$, then on $P_2$ with the conic $C_2$:
$$h^1(\mathcal I_\Gamma(e))\le h^1(\mathcal I_{\Gamma_Q\subset\Lambda_2}(e-1))+h^1(\mathcal I_{\Gamma_P\subset P_2}(e-2))+h^1(\mathcal I_{\Sigma_{C_2}\subset C_2}(e)).$$
$\Gamma_Q=Q_2\cap V(\prod_{i\ge3}f_i)\cap V(\prod_{j\ge3}g_j)$ is a reduced complete intersection of type $(2,m-2,m-2)$ in $\mathbf P^3$. Its $h^1$ in degree $2m-6=\sum d_i-4$ is $1$. $\Gamma_P$ is a reduced complete intersection of type $(m-2,m-2)$ in $\mathbf P^2$, and its $h^1$ in degree $2m-7$ is $1$. On $C_2\cong\mathbf P^1$, $2m+2$ points in degree $2e=4m-10$ give $h^1=h^1(\mathcal O_{\mathbf P^1}(2m-12))$, which is $0$ for $m\ge6$. So the piece contributes at most $2$, and $\delta_B\le(m-1)^2-2+2+2$.

*(d), $m=4,5$.* The conic term is $3$, resp. $1$, so the sweep gives only $\delta_B\le(m-1)^2+5$, resp. $+3$. The verifier constructs an integral example for each $m$. It certifies the $\mu$ points as distinct ordinary nodes modulo $p$, with node polynomials whose leading coefficients are units, as in the predecessor's Proposition 6. It computes $\mu-\operatorname{rank}\operatorname{ev}(S_{2m-3})\le(m-1)^2+2$. These certificates lift to characteristic $0$. The parameter space is irreducible: a bundle of linear spaces of forms over an open subset of the bundle of cubics containing two given disjoint planes, which lies over an open set of $G(3,6)^2$. On the open set where the $\mu$ points are distinct nodes, $h^1\le(m-1)^2+2$ is an open condition, and it holds at the example. Intersecting with the dense open set where (a)–(c) hold gives (d).

*(e)* $[S_{ij}]=h^2$, $[Q_k]=h^2-[P_k]$, $P_k\cdot h^2=1$, $P_k^2=3$ and $P_1\cdot P_2=0$. ∎

## 2. Circuits and saturated discriminants

As in the predecessor's Proposition 2: if $\delta=\dim V_m$, the circuit vectors are the vectors $n(\hat c)$ for primitive integral border-zero $\hat c\in V_m$ whose vanishing forms span a hyperplane of $V_m^\vee$.

**Theorem 2 (local claim; transfer with two special cells).** Let $\delta=\dim V_m$. Let $c$ be a circuit of the rectangle matroid of [product grids, Proposition 2](product-grid-circuits.md), relabelled so that $c_{11}c_{22}\ne0$. Suppose that the rectangle forms vanishing at $c$, other than $R_{1212}$, still span a hyperplane of the dual of the grid quotient. Put $\hat c=(c;c_{Q_1}=0,c_{Q_2}=0)$ in border-zero coordinates. Then $\hat c$ is a link circuit with $t_1=c_{11}$ and $t_2=c_{22}$. Every value of a rectangle form at $c$ is an entry of $n(\hat c)$, except possibly $R_{1212}(c)$.

*Proof.* The $P$-versions of the rectangle forms other than $R_{1212}$ factor through the projection $V_m\to\mathbf Q^{(m-1)\times(m-1)}$ that forgets $c_{Q_1},c_{Q_2}$. By hypothesis $(m-1)^2-1$ independent ones vanish at $\hat c$. The border forms $R^{Q_k}_{kmkm}$ take the values $c_{Q_k}=0$, and they are independent of the others on the kernel of the projection. So $(m-1)^2+1=\dim V_m-1$ independent forms vanish. The gcd of the entries is $1$ because the border values are the coordinates of the primitive $c$. ∎

**Corollary 3 (local claim).** Let $m\ge5$, $a=m-1$, $r=\lfloor a/2\rfloor$, $s=\lfloor a/3\rfloor$ and $k=rs$. Assume $\delta=\dim V_m$, which holds for general data when $m\ge6$ and on a dense open set when $m=5$ (Theorem 1(d)). Then $D$ has a link circuit of class $Ah^2+[P_1]+2^k[P_2]$, $A\in\mathbf Z$. The lattice $\langle h^2,[P_1]+2^k[P_2]\rangle$ is saturated in $H^4(X,\mathbf Z)$, with discriminant
$$d=8\cdot4^{k}-2^{k+1}+8\ \ge\ 2^{2k+2},\qquad 2k\ge\tfrac{(m-2)(m-3)}3 .$$
For $m\ge7$ its nodal row is nonzero and is proportional to pairing with $[P_1]_0+2^k[P_2]_0$, modulo the cited identification of rows ([first jets §§4–5](jet-interpolation.md), [nodal link norms, Corollary 2](nodal-link-norms.md)). For $m=4$ there is a link circuit with $(t_1,t_2)=(2,1)$ and $d=36$, on the dense open set of Theorem 1(d).

*Proof.* In the stacked scheme of [product grids, Theorem 3](product-grid-circuits.md), the first row holds the value $1$ at the cells of pass positions $1$ and $2$, the seed and a row copy. The first pass runs forward, so these are the columns $1$ and $2$. The final value $2^k$ sits in the first row $2r-1$ of the last pass, at some column $j^*$; for $a\ge4$, $r\ge2$. Choose $j_0\in\{1,2\}$ different from $j^*$. Relabel the rows $1\mapsto1$, $2r-1\mapsto2$ and the columns $j_0\mapsto1$, $j^*\mapsto2$. The scheme's $a^2-1$ independent forms are border forms and forms $R_{ii'jj'}$ whose rows $\{i,i'\}=\{2r'-1,2r'\}$ are a pass pair. The rectangle on the rows $\{1,2r-1\}$ without border index is none of them. So Theorem 2 applies with $t_1=1$ and $t_2=2^k$. Saturation: $21$ is squarefree, so $\langle h^2,P_1,P_2\rangle$ is saturated, and $\gcd(t_1,t_2)=1$. The discriminant is Theorem 1(e). The row statement is the predecessor's Corollary 4(3) with $\gamma_n=t_1P_{1,0}+t_2P_{2,0}$. For $m=4$, with one pass, the verifier finds the circuit by a search over relabellings. ∎

| $m$ | $5$ | $7$ | $10$ | $13$ | $16$ | $19$ |
| --- | --- | --- | --- | --- | --- | --- |
| $k$ | $2$ | $6$ | $12$ | $24$ | $35$ | $54$ |
| $d$ | $128$ | $32648$ | $134209544$ | $\approx2^{51}$ | $\approx2^{73}$ | $\approx2^{111}$ |

In the one-plane grids of the predecessor every circuit class with nonzero primitive part spans a saturated lattice of discriminant $8$ (predecessor, Remark 5). There the bound $d_v\le3\|n\|^2$ of [nodal link norms, Theorem 4](nodal-link-norms.md) loses a factor $2^{\Omega(m^2)}$. For the circuits of Corollary 3 the verifier (Part B, an `info` line) gives $26.6\le3\|n\|^2/d\le810.7$ for $5\le m\le20$. This is a computation in that range, not a bound.

## 3. Conic nodes pin a plane to first order

**Theorem 4 (local claim).** Let $X=V(F)$ be a smooth cubic fourfold, $P\subset X$ a plane, $W=H^0(\mathcal I_P(1))$ and $f,g\in W$ independent, with $X\cap V(f,g)=P\cup Q$, $Q$ a smooth quadric surface and $C=P\cap Q$ a smooth conic. Let $m\ge1$ and $G=fU+gV+FH$ with $U,V\in S_{m-1}$ and $H\in S_{m-3}$ ($H=0$ if $m<3$). On $C$ write $dF=a\,df+b\,dg$ and $\rho=Ub-Va\in H^0(\mathcal O_C(m+1))$. Assume that $\rho$ has $2m+2$ simple zeros, the set $\Sigma_C$, none of them a zero of $a$. Then:

(i) $D=X\cap V(G)$ is singular at each $x\in\Sigma_C$, with $c_x=U(\hat x)/a(\hat x)+H(\hat x)$. If moreover $U(\hat x)\ne0$, the point is an ordinary node: this is the predecessor's Theorem 1, Step 3, whose Hessian is nondegenerate exactly when $V(\hat x)\ne0$, and $V=Ub/a$ at $x$. Without it the point need not be a node. If $U=V=0$ at a point of $C$, then $\nabla G=0$ there and the Hessian degenerates.

(ii) If $(F',G')\in S_3\times S_m$ satisfies $G'(\hat x)=c_xF'(\hat x)$ for all $x\in\Sigma_C$, then $P$ lifts to the first-order deformation $V(F+\varepsilon F')$: $F'|_P$ lies in the degree-$3$ part of the ideal of the three quadrics $q_l|_P$. Equivalently $F'\in T_{[P]}$, the tangent space of the Hodge germ of $[P]$.

(iii) In other words, $\Sigma_{C}$ imposes on $S_m$ exactly $2m+1$ conditions, and the functional $\lambda(F')=\sum_{x\in\Sigma_C}c_xF'(\hat x)/\rho'(x)$ is a nonzero multiple of the first-order Hodge condition of $[P]$.

*Proof.* Parametrize $C$ by a degree-$2$ map $\psi:\mathbf P^1\to C$, choose an affine coordinate $u$ with no zero of $\rho$ or $a$ at infinity, and lift $\hat x=\psi(u,1)$. Pulled back, $a,b$ are binary forms of degree $4$, $U,V$ of degree $2m-2$, $H$ of degree $2m-6$, $\rho$ of degree $2m+2$, $F'|_C$ of degree $6$ and $G'|_C$ of degree $2m$.

(i) On $C$, $dG=U\,df+V\,dg+H\,dF$. At a zero of $\rho$, $V=Ub/a$, so $dG=(U/a+H)\,dF$.

*Residues.* For binary forms $h,\sigma$ with $\deg h=\deg\sigma-2$, the rational form $h\,du/\sigma$ has no pole at $u=\infty$. The residue theorem on $\mathbf P^1$ gives $\sum_{\sigma=0}\operatorname{Res}=0$.

(ii) First, $\sum_{x\in\Sigma_C}G'(\hat x)/\rho'(x)=0$, since $\deg G'|_C=2m=\deg\rho-2$. Second, $\sum HF'/\rho'=0$, since $\deg HF'|_C=2m$. Third, take $\omega=UF'\,du/(a\rho)$, of degree $(2m+4)-(2m+6)=-2$. Its poles are the zeros of $\rho$ and of $a$. At a zero of $a$, $\rho=Ub$ with $U\ne0$, since $\rho(x)\ne0$ there and $b(x)\ne0$. So $UF'/(a\rho)=F'/(ab)+VF'/(b\rho)$, and the second term is regular there. Hence
$$\sum_{x\in\Sigma_C}\frac{c_xF'(\hat x)}{\rho'(x)}=\sum_{\rho=0}\operatorname{Res}\omega=-\theta(F'|_C),\qquad\theta(h)=\sum_{a(u_0)=0}\operatorname{Res}_{u_0}\frac{h\,du}{ab}.$$
The hypothesis gives $\sum c_xF'/\rho'=\sum G'/\rho'=0$, so $\theta(F'|_C)=0$.

$\theta$ vanishes on $(a,b)_6=a\,S_2+b\,S_2$. Indeed $\theta(as)$ has no poles at the zeros of $a$, and $\theta(bt)=\sum_{a=0}\operatorname{Res}(t\,du/a)=0$ since $\deg t=2=\deg a-2$. $(a,b)_6$ has dimension $6$: $a,b$ are coprime quartics, whose first syzygy has degree $8$. $\theta$ is not zero. Let $h$ be the remainder of $bu^3$ modulo $a$, of degree at most $3$, so $h=bu^3+ar$. Then $h/(ab)=u^3/a+r/b$, and $\theta(h)=\sum_{a=0}\operatorname{Res}(u^3du/a)=1/\operatorname{lc}(a)$, with multiple zeros of $a$ allowed (this argument is the referee's). So $\ker\theta=(a,b)_6$.

Finally, $F'|_C\in(a,b)_6$ if and only if $F'|_P\in(q'_1,q'_2,q'_3)_3$, where $dF=q'_1df+q'_2dg+q'_3dl$ on $P$ for a basis $f,g,l$ of $W$. For "if", restrict to $C=V(q'_3)$. For "only if", write $F'|_C=as+bt$ and lift $s,t$ to linear forms. Then $F'-sq'_1-tq'_2$ vanishes on the smooth conic $C$, so it is $q'_3$ times a linear form on $P$. The condition $F'|_P\in(q)_3$ is the first-order lifting condition for $P$. The germ of cubics containing a plane near $P$ is smooth of codimension $1$ with this tangent space, because $h^0(N_{P/X})=0$: three quadrics without common zero have no linear syzygy. It is contained in the Hodge germ of $[P]$, which is smooth of codimension $1$. So the two germs and their tangent spaces coincide.

(iii) $S_m\to H^0(\mathcal O_C(m))=H^0(\mathcal O_{\mathbf P^1}(2m))$ is onto, and $2m+2$ distinct points impose $2m+1$ conditions on binary forms of degree $2m$. The unique relation is $(1/\rho'(x))_x$. So $\lambda=-\theta\circ\mathrm{res}_C$, which is nonzero since $S_3\to H^0(\mathcal O_{\mathbf P^1}(6))$ is onto. ∎

The numerical check confirms (iii) on the seeds of §4. For $m=4,5$ and both planes, $\lambda_k$ is nonzero and vanishes on the $55$-dimensional tangent space of cubics containing a plane near $P_k$.

## 4. The deformation step for two-plane circuits

**Corollary 5 (local claim).** In the situation of Theorem 1, let $n$ be a link circuit with $t_1t_2\ne0$, and $S$ its support. Then $S\supseteq\Sigma_{C_1}\cup\Sigma_{C_2}$, and $d\pi(T_S)=T_{B_\Gamma}$. So $\rho_S=2$. More generally, $d\pi(T_S)\subseteq T_{[P_k]}$ whenever $S\supseteq\Sigma_{C_k}$, for every nodal $D$ containing $P_k\cup Q_k$ as in Theorem 4.

*Proof.* The conic form $\kappa_k$ takes the value $t_k$ at the $2m+2$ nodes of $\Sigma_{C_k}$. If $(F',G')\in T_S$, then Theorem 4(ii) applies to both planes, with $U=U_k$, $V=V_k$, $H=0$. So $d\pi(T_S)\subseteq T_{[P_1]}\cap T_{[P_2]}$, which is $T_{B_\Gamma}$ by §0. Conversely, the family of two-plane grid sections lies in $I_\Sigma\subseteq I_S$ and maps onto $B_\Gamma$. ∎

So the first-order criterion — smoothness of $I_S$ and $\rho_S=c$ — applied to a two-plane circuit can certify at most dominance onto $B_\Gamma$, never onto $B_v$. The criterion is [equinodal dimension count, Proposition 1(c)–(d) and Proposition 6](equinodal-dimension-count.md), with [equinodal smoothness, Corollary B](equinodal-smoothness.md) in degree $3$. Within two-plane grids, circuits with $t_1t_2=0$ have classes in $\langle h^2,P_k\rangle$, of discriminant $8$. So no two-plane circuit reaches any $C_d$ with $d\ne8$ by the first-order test.

**Lemma 6 (local claim; topology).** Let $y\in H_4(D)$ have link vector supported in $S$ and class $v$. Then $\pi(I_S)\subseteq B_v$.

*Proof.* Near a node $x\notin S$ the chain $y$ meets the link $L_x\cong S^2\times S^3$ in a cycle that is zero in $H_3(L_x)$. So it bounds in $L_x$, and $y$ is homologous to a cycle supported off a ball around $x$. For $(F',G')\in I_S$ near the seed, the complement of small balls around the nodes outside $S$ deforms locally trivially, including near the persisting nodes, by the Morse lemma with parameters. Transport the modified cycle along it. Its image in $H_4(X')$ is the flat transport of $v$. It is a class on the nodal $D'$, hence algebraic, by the argument of [equinodal dimension count, Proposition 1(a)](equinodal-dimension-count.md). The argument uses the blowup $\hat Y'$ of $D'$ at its nodes, which is smooth and projective with $h^{2,0}(\hat Y')=0$, and $H_4(\hat Y')\to H_4(D')$ is onto. Small resolutions are avoided because they may be non-Kähler. So $v$ stays Hodge. With $S=\emptyset$ the same argument shows that the primitive part of the class of $y$ depends only on its link vector. ∎

Thus $B_\Gamma\subseteq\pi(I_S)\subseteq B_v$, and the first-order image is $T_{B_\Gamma}$. The open question is whether $\pi(I_S)$ has nonempty interior in $B_v$, for instance whether $I_S\to B_v$ is open at the seed. It is not whether $\pi(I_S)$ equals one of the two germs. The first-order data cannot decide it.

**Proposition 7 (exact certificate at $m=4,5$; Part C of the verifier).** For the integral seeds of the verifier:

(a) $\operatorname{rank}\operatorname{ev}_\Sigma(S_m)=h^0(\mathcal O_X(m))-(10m-10)$, which is $90$, resp. $191$, and $\rho_\Sigma=2$. The family of two-plane grid sections has a tangent space of dimension $90$, resp. $115$, in $S_3\times S_m$, with $54$-dimensional image in $S_3$. This equals $\dim T_\Sigma$. Hence $I_\Sigma$ is smooth at the seed and is the family germ, which maps onto $B_\Gamma$.

(b) Take the circuits of Corollary 3 ($m=5$, $(t_1,t_2)=(1,4)$) and of the $m=4$ search ($(2,1)$). Their supports $S$ have $248$, resp. $79$, nodes. Over $\mathbf Q$, $\rho_S=2$ by Corollary 5; the value computed modulo $p$ is a consistency check. Modulo $p$, $\operatorname{rank}\operatorname{ev}_S(S_m)$ is smaller than $\operatorname{rank}\operatorname{ev}_\Sigma(S_m)$ by $11$, resp. $23$, in vertical directions $(0,H)$ with $H|_S=0$. Over $\mathbf Q$ this gives $\dim T_S-\dim T_\Sigma\le11$, resp. $23$.

(c) At $m=4$, $I_S\supsetneq I_\Sigma$ over $\mathbf Q$. Indeed Krull's bound gives $\dim I_S\ge56+126-79=103>90=\dim I_\Sigma$. So $13\le\dim T_S-\dim T_\Sigma\le23$, and the circuit's nodes do not force all nodes.

*Proof of (a).* The family vectors are of four kinds: cubics vanishing on both planes, coordinate changes, moving each $f_i,g_j$ in its space, and multiples of $F$. The verifier checks that they lie in $T_\Sigma$. Their rank modulo $p$ is a lower bound over $\mathbf Q$. So is the rank of $E_\Sigma$, which bounds $\dim T_\Sigma$ from above. Both equal $90$, resp. $115$. A germ containing an immersed smooth germ of its embedding dimension equals it. Then $\rho_\Sigma=2$ and the rank of $\operatorname{ev}_\Sigma(S_m)$ follow over $\mathbf Q$ as well, since the vertical part of the family has dimension $90-54=36$, resp. $115-54=61$. (c) is Krull's height theorem, as in [equinodal dimension count, Proposition 1(b)](equinodal-dimension-count.md). ∎

So the circuit's nodes do not force all nodes at $m=4$, and rigidity to all orders is not certified at $m=5$. Neither observation decides whether $I_S\to B_v$ is open.

**Proposition 8 (local claim, with exact certificates; Part D of the verifier).** In the situation of Theorem 4, let $K=\Sigma_C$.

(a) Assume also $U(\hat x)\ne0$ on $K$, so that $K$ consists of ordinary nodes (Theorem 4(i)). Then for every $m\ge1$, $I_K$ is a smooth complete intersection of codimension $2m+2$ in $S_3\times S_m$, and $d\pi(T_K)=T_{[P]}$.

(b) Let $T^v=\{H\in S_m:H|_K=0\}$. For $H\in T^v$ let $Q_x(H)=w^{\mathsf T}B^{-1}w$, where $B$ is the Hessian of $g-c_xf$ on $T_xX$ and $w$ is the gradient of $h$ on $T_xX$, in an affine chart. Put $\operatorname{Ob}(H)=\sum_{x\in K}\alpha_xQ_x(H)$, where $\alpha$ is the unique relation of $\operatorname{ev}_K(S_m)$ in that chart. If $\operatorname{Ob}\not\equiv0$, then $\pi:I_K\to S_3$ is open at the seed, so $\pi(I_K)$ contains a neighbourhood of $F$ in $S_3$.

(c) $\operatorname{Ob}\not\equiv0$ for the explicit sections $X\cap V(fU+gV)$ with random $U,V$ at $m=2,3$, and for the two-plane grid seeds at $m=4,5$. $\operatorname{Ob}$ vanishes on $(f,g)_m$ and on $H^0(\mathcal I_P(m))$, whose directions are realized by sections that keep $P\cup Q$, resp. $P$. At $m=1$, $\operatorname{Ob}\equiv0$, and $I_K$ is the family of pairs $(X',H')$ with $X'\supset P'$ and $H'\supset P'$. Both have dimension $58$.

(d) For both conics of the two-plane seed at $m=4$, $I_{\Sigma_{C_1}\cup\Sigma_{C_2}}$ is a smooth complete intersection of codimension $20$, and its projection to $S_3$ is open at the seed.

*Proof.* (a) By Theorem 4(iii), $\dim E_K=(2m+1)+1=|K|$.

(b) Fix $F$. The fibre $\pi^{-1}(F)\cap I_K$ is cut out in $S_m$ by the $v_x$, whose differentials $\operatorname{ev}_x$ have rank $2m+1$. So it is the zero set of $\psi=\sum\alpha_xv_x$ on a smooth germ $M$ with $T_M=T^v$. Along $G+\varepsilon H+\varepsilon^2H_2$, the critical value is $v_x=\varepsilon H(x)+\varepsilon^2\bigl(H_2(x)-\tfrac12Q_x(H)\bigr)+O(\varepsilon^3)$. This is the Morse expansion after restricting to $X$, where the Hessian of $g|_X$ is $B$. So $\psi|_M$ has quadratic part $-\tfrac12\operatorname{Ob}$. If $\operatorname{Ob}\ne0$, the fibre is a hypersurface in $M$, of dimension $\dim S_m-2m-2=\dim I_K-56$. A dimension bound alone would not give openness; compare $(x,y)\mapsto(x,xy)$. But $I_K$ and $S_3$ are smooth germs and the fibre has the expected dimension. So $\pi$ is flat at the seed by miracle flatness [Matsumura, Thm. 23.1], and flat maps are open.

(c) This is Part D of the verifier. The forms are computed in $\mathbf F_p[t]/(\rho)$ with a unit Hessian determinant, and they are nonzero at random vectors of $T^v$. The vanishing on $(f,g)_m$ and on $H^0(\mathcal I_P(m))$ holds term by term. For such $H$, $w$ kills the tangent plane of $P$ or of $Q$ at $x$, a maximal isotropic plane of $B$, so $Q_x(H)=0$. These checks therefore test $B$ but not the weights $\alpha_x$. The referee closed this gap independently (§8): on its own seeds the formula for $\operatorname{Ob}$ agreed with critical values computed by Newton's method to $60$ digits. The dimensions of $T^v$ agree over $\mathbf Q$ and $\mathbf F_p$. A nonzero value modulo $p$ of the $p$-integral, Galois-invariant form is nonzero over $\mathbf Q$. At $m=1$, the pairs containing a plane near $P$ form a $55+3=58$-dimensional germ inside the smooth $I_K$, whose dimension is $62-4=58$. So they are equal.

(d) The two obstruction quadrics on the common $108$-dimensional space $T^v$ have rank $\ge3$ on a random $4$-dimensional subspace and are not proportional. So their common zero set has codimension $2$. The fibre's tangent cone lies in it, so the fibre has the expected dimension $\dim S_4-20$, and flatness gives openness as in (b). ∎

So the conic nodes pin a plane to first order in every degree (Theorem 4), to all orders in degree $1$, and not at second order in the tested degrees $2,\dots,5$. The pinning of two-plane circuits in Corollary 5 is therefore not yet an obstruction. It shows that the deformation step, if it succeeds, is invisible to first order.

## 5. What this says about the predecessor's question

* *Saturated discriminants.* Let $X$ be any smooth cubic fourfold with two disjoint planes. For $m\ge6$, and for $m=5$ on a dense open set, some link circuit of a general two-plane grid section of degree $m$ has $\log_2d\ge(m-2)(m-3)/3+2$ (Corollary 3). So saturated discriminants are not polynomially bounded in $m$. For the one-plane grids of the predecessor they are $8$.
* *Deformation over $C_d$.* For every two-plane circuit with $d\ne8$, the first-order criterion fails at the seed (Corollary 5), for an identifiable reason: the $2m+2$ nodes on each conic $P_k\cap Q_k$ (Theorem 4). The pinning does not persist at second order for the conic nodes alone (Proposition 8). So whether the circuit moves over $C_d$ is a question about $I_S$ at order at least $2$. Proposition 8 does not separate the contributions of the conic nodes and the line nodes. Whether any effective bound $d\le F(m)$ for nodal rows, in the sense of the [cubic degree obstruction](cubic-degree-obstruction.md), needs $\log F(m)=\Omega(m^2)$ is not decided here.
* *A constraint on seeds.* Corollary 5 holds for any nodal $D\supseteq P\cup Q$ whose circuit support contains the conic nodes. A seed whose circuits are to detect a class with first-order deformation arguments must avoid this configuration, or the argument must go to second order.

## 6. Failed and limited arguments

* *Full rigidity by tangent spaces.* If $\dim E_S=\dim E_\Sigma$, then $T_S=T_\Sigma$, and Proposition 7(a) gives $I_S=I_\Sigma$, hence rigidity to all orders. This fails at $m=4$ over $\mathbf Q$ (Proposition 7(c)), and at $m=5$ modulo $p$. The vertical excess of Proposition 7(b) is spread over $17$ of the $22$, resp. $22$ of the $29$, node blocks off $S$, not concentrated on one line. This count comes from a separate computation with the verifier's seeds, confirmed by the referee; it is not in the verifier.
* *Krull counts.* The draft claimed that $|S|>h^0(\mathcal O_X(m))$ for these supports, so that the Krull bound $\dim I_S\ge56+\dim S_m-|S|$ is useless. The referee showed this is false at $m=4$: $|S|=79<120$, and the bound $103$ exceeds $\dim I_\Sigma=90$, which gives Proposition 7(c). At $m=5$, $|S|=248>231$ and the bound is $60<115$. In neither case does counting give openness onto $B_v$. At $m=4$ the vertical tangent space has dimension at most $59$, so it only gives $\dim\pi(I_S)\ge44$.
* *First-order pinning as an obstruction.* The first draft treated Corollary 5 as evidence that the circuits do not deform. Proposition 8 shows that the same first-order pinning holds for $I_K$, which does deform off $C_8$ for $m\ge2$ in the tested cases. A map germ can have differential of corank $2$ at a point and still be open onto a hypersurface.
* *A symbol formula.* I first guessed that the first-order Hodge condition of a class $[y]$ is $\sum_xn_x(y)c_x^2F'(x)/\delta_x$. I did not prove it. Theorem 4 avoids it, because $c_x=0$ at every line node: there $\nabla G=0$, since two $f$'s and two $g$'s vanish.
* *Choice of special cells.* The rectangle through both special cells has no $(P_1,P_2)$ node form. The natural choice of a unit cell and a maximal cell gives $R_{1212}(c)=0$ for $m\equiv2,5\pmod{12}$ in the range tested. Corollary 3 avoids the issue structurally: that rectangle is never one of the scheme's independent forms.
* *Seeds.* Two of the first random integral seeds had a degenerate bordered Hessian at a node, and one gave a larger $h^1$. The verifier uses seeds for which every certificate holds.

## 7. Checks run

* `/tmp/hodge-venv/bin/python -B checks/two_plane_grids.py` (Python 3.13, no third-party packages; imports `grid_sections.py` and `plane_grid_sections.py`). It runs in about $50$ seconds and prints four part headers, $52$ lines beginning with `ok`, five `info` lines and `all checks passed`. Ranks are computed modulo $p=2147483629$.
  * *Part A, exact.* For $3\le m\le9$: rank $(m-1)^2+2$ of the extended forms and $\mu=3\binom m2^2+4m+4$. The Gram determinant $21$ and the discriminant formula.
  * *Part B, exact.* For $5\le m\le20$: the transferred stacked circuit is a primitive circuit with $(t_1,t_2)=(1,2^k)$. The rectangle through both special cells is not a scheme form, and the rows are not a pass pair. For $m=4$ a search over relabellings gives $(2,1)$.
  * *Part C, over $\mathbf F_p$ with integral data.* $F=\sum_{i<3\le j}x_ix_j\ell_{ij}$ with small random integral $\ell_{ij}$, and $(J_F)_7=S_7$ modulo $p$, so $X$ is smooth. For $m=4,5$: $128$, resp. $324$, points in blocks matching the forms, pairwise distinct (only the forms of its own line or plane vanish at a node), each an ordinary node; $c_x=0$ at line nodes and $c_x\ne0$ at conic nodes; $h^1(\mathcal I_\Sigma(2m-3))$ and the defect of [cubic link defect, Theorem 2](cubic-link-defect.md) at most $(m-1)^2+2$; the residue relation on each conic; the functionals $\lambda_k$; Proposition 7(a); $\rho_S=2$ for the circuits.
  * *Part D, over $\mathbf F_p$.* Proposition 8(c)–(d).
* The controls `checks/marked_circuits.py` (20 marked nodes, rank 19) and `checks/marked_obstruction.py` (motion ranks 8 and 7) were rerun and pass. The predecessors' `checks/plane_grid_sections.py` and `checks/grid_sections.py` were rerun and pass.

Not machine-checked: the Bertini and Kleiman arguments of Theorem 1, the sweep for general $m$, the residue argument of Theorem 4 beyond the seeds, Lemma 6, and the cited inputs. Global nodality of the explicit sections is not checked.

## 8. Review

One fresh referee reviewed the draft and the verifier, reading them without changing the repository. The repository's `hodge-referee` agent was not available as a subagent type in this session. As [automatic rounds](automatic-round.md) prescribes, I launched the review through the Agent tool with the model alias `opus`, extra-high effort and the referee's instructions. The requested model was Opus 5.6. The referee reported running as Opus 5.5 (`claude-opus-5-5`), and I did not retry. It changed no repository file and wrote throwaway scripts only in a scratch directory outside the repository.

* **What the referee ran.**
  * The verifier (52 `ok`, 5 `info`, 46 seconds), the two controls and both predecessor verifiers.
  * A separate check that the listed nodes of the seeds are pairwise distinct. The draft verifier did not check this; the check is now in it.
  * An independent test of the second-order formula, on its own random two-plane cubic with $m=1,2,3$ and $H\ne0$ at $m=3$. It computed the relation $\alpha$ from the evaluation matrix rather than from residues, and confirmed $c_x=U/a+H$ and that $\lambda$ kills the plane tangent space. It compared $\operatorname{Ob}$ with critical values computed by Newton's method to $60$ digits, and they agreed to $8$ digits. It found $\operatorname{Ob}\ne0$ at $m=2,3$ and $\operatorname{Ob}=0$ at $m=1$. It found the same agreement on its own two-plane grid at $m=4$.
  * The structure behind Corollary 3 for $5\le m\le100$, and exact circuit checks for $m=21,\dots,24$.
  * A counterexample showing that the hypotheses of Theorem 4 alone do not force nodes.
* **Verdicts.** Supported as local claims modulo the cited inputs $\delta\le\delta_B$, the ruling rule and, for rows, the row identification: Theorem 1 (including the join-map strata, the three nodes of $L_{1212}$, the smoothness of $S_{12},S_{21}$ and the new sweep piece), Theorem 2, Corollary 3, Theorem 4, Corollary 5, Lemma 6, Proposition 7 and, at the tested seeds, Proposition 8. Betti rationality is neither used nor claimed, and every detected class lies in $\langle h^2,P_1,P_2\rangle$ by design.
* **Errors found and repaired.**
  * The §6 Krull bullet was false at $m=4$. It is corrected, and the correct count is now Proposition 7(c): at $m=4$, $I_S\supsetneq I_\Sigma$ over $\mathbf Q$.
  * "With one plane they are always $8$" now refers to the one-plane grids. An $X$ with two planes contains a plane.
  * The quantifiers in Summary 2 and §5 now read "some link circuit of a general two-plane grid section, on every $X$ with two disjoint planes".
* **Gaps found and repaired.**
  * Proposition 8(b) and (d) derived only $\dim\pi(I_K)\ge56$. Openness now comes from miracle flatness.
  * Theorem 4(i) and Proposition 8(a) now state $U(\hat x)\ne0$ as the condition for ordinary nodes.
  * Proposition 8(c) now says that the checks on $(f,g)_m$ and $H^0(\mathcal I_P(m))$ vanish term by term, and cites the referee's independent Newton check for the weights.
  * The independence of $\lambda_1,\lambda_2$ in general is now cited from [equinodal dimension count §2](equinodal-dimension-count.md), in §0 and in Corollary 5.
  * Lemma 6 now uses the blowup at the nodes rather than small resolutions.
  * The dichotomy "$\pi(I_S)=B_\Gamma$ or $B_v$" in §4 and §9 is replaced by the question whether $\pi(I_S)$ has nonempty interior in $B_v$.
  * The second-order test of §9 is restricted to vertical arcs. The term needed for non-vertical arcs is named.
  * §5 now says "a question about $I_S$ at order at least $2$".
  * Theorem 1(e) now sums over non-special cells.
  * The verifier's docstring now separates certificates from consistency checks modulo $p$.
* **Escalation.** The referee found errors and gaps but no substantive disagreement, and each was repairable and is repaired above. It recommended against escalation. The results calibrate a case where the Hodge conjecture is known. So the one permitted escalation to Fable 5.2 was not used. The weakest points are the cited unrefereed inputs: $\delta\le\delta_B$ from [first jets §4](jet-interpolation.md), the ruling rule of [nodal link norms, Example 4.1](nodal-link-norms.md), and the row identification for $m\ge7$. Global nodality of the explicit sections is not certified.

## 9. First remaining gap and next question

The general gap is unchanged: for a nonzero rational primitive Hodge class, some row in the proven range must pair nontrivially with it. For the calibration question of the predecessor, the first open step is now precise.

**Next question.** Let $n$ be the circuit of Corollary 3 at $m=5$, or the $m=4$ circuit, with support $S$. Does $\pi(I_S)$ have nonempty interior in $B_v$, a branch of $C_{128}$, resp. $C_{36}$? A second-order test in the style of Part D, restricted to vertical first-order directions, is the first step:
* For $H\in T^v_S=\{H:H|_S=0\}$, compute $q_x(H)=\tfrac12Q_x(H)$ for all $x\in S$.
* Ask whether $q(H)\in E_S$ forces $\operatorname{Ob}_1(H)=\operatorname{Ob}_2(H)=0$, where $\operatorname{Ob}_k=\sum_{\Sigma_{C_k}}\alpha^{(k)}_xQ_x$.

Since $c_x=0$ at the line nodes, the conditions at those nodes do not involve the second-order cubic $F_2$. For such a vertical arc, $\operatorname{Ob}_k(H)$ is a nonzero multiple of $\lambda_k(F_2)$, the second-order Hodge condition of $P_k$. If some vertical arc has $\operatorname{Ob}_1\ne0$, the planes are lost at second order while $v$ stays Hodge, which points to openness onto $B_v$. For arcs with $F_1\ne0$, $\lambda_k(F_2)$ must also be compared with the second fundamental form of $B_{P_k}$ at $F_1$. If all second-order arcs keep both planes, the line nodes of $S$ carry the pinning, and the next step is an all-order argument. At $m=4$, $T^v_S$ has dimension $59$ modulo $p$ and the conditions $q(H)\in E_S$ are $10$ quadrics.

## References

* Repository: [plane grids](plane-grid-circuits.md) Theorems 1 and 3, Proposition 2, Corollary 4, Remark 5, Proposition 6, §8; [product grids](product-grid-circuits.md) Theorem 1 (sweep), Proposition 2, Theorem 3 (stacked scheme); [equinodal dimension count](equinodal-dimension-count.md) Proposition 1, §2, Proposition 6; [equinodal smoothness](equinodal-smoothness.md) §0, Corollary B, Lemma E0, Proposition D; [cubic link defect](cubic-link-defect.md) §0, Theorem 2; [nodal link norms](nodal-link-norms.md) Example 4.1, Corollary 2, Theorem 4; [first jets](jet-interpolation.md) §§4–5; [cubic degree obstruction](cubic-degree-obstruction.md); [automatic rounds](automatic-round.md).
* D. Eisenbud, *Commutative Algebra with a View Toward Algebraic Geometry*, Springer 1995: Thm. 20.15 (Hilbert–Burch). Recalled, not consulted.
* H. Matsumura, *Commutative Ring Theory*, Cambridge 1986: Thm. 23.1 (miracle flatness). Recalled, not consulted.
* R. Hartshorne, *Algebraic Geometry*, Springer 1977: III.10.7 (generic smoothness), III.10.8 (Kleiman's transversality theorem), III.10.9 (Bertini). Recalled, not consulted.
* B. Hassett, Special cubic fourfolds, *Compositio Math.* 120 (2000) 1–23. Recalled, not consulted.
* S. Zucker, The Hodge conjecture for cubic fourfolds, *Compositio Math.* 34 (1977) 199–209.
