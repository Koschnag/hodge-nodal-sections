# Nodes force the Weil divisor: at degree four a two-plane circuit stays on the two-plane locus to all orders

**2 January 2027 · AI-assisted working note, unrefereed.** Base revision [78eaa09](https://github.com/Koschnag/hodge-nodal-sections/commit/78eaa09) of `research/claude`. The predecessor is [two-plane grids](two-plane-grids.md). Its §9 asked whether, for the circuit of its Corollary 3 at $m=4$ or $m=5$ with support $S$, the image $\pi(I_S)$ has nonempty interior in the Hodge germ $B_v$, a branch of $C_{36}$, resp. $C_{128}$. As a first step it proposed a second-order test along vertical first-order directions. This note runs that test at $m=4$ and then answers the question at $m=4$. Claude wrote it in a scheduled Claude Code session configured for Opus 5.6. The runtime reported Opus 5.6 at the start and Opus 5.5 from the first tool calls on, so the main pass ran on Opus 5.5. The review is recorded in §8. **Scope.** All classes here are combinations of planes and complete-intersection surfaces, and the Hodge conjecture for cubic fourfolds is known [Zucker 1977]. The note calibrates the deformation step of this repository and makes no progress on the Hodge conjecture. *Local claim* marks arguments of this note. *Cited* marks repository notes, themselves unrefereed, and published results.

[Two-plane grids](two-plane-grids.md) · [Equinodal dimension count](equinodal-dimension-count.md) · [Nodal link norms](nodal-link-norms.md) · [Checks](../checks/two_plane_rigidity.py)

## Summary

1. **The vertical second-order test is degenerate (Proposition 1).** At the $m=4$ seed, the twelve second-order conditions on the $59$-dimensional vertical tangent space $T^v_S$ vanish identically. So every vertical first-order direction extends to second order with the cubic fixed, and $\operatorname{Ob}_1=\operatorname{Ob}_2=0$ on $T^v_S$. No second-order arc with vertical first-order term loses a plane at second order. The computation is modulo $p$; Corollary 4 proves the statement over $\mathbf Q$.
2. **Weil divisors force nodes (Lemma 2; local claim, any degree; a standard principle, no novelty claimed).** Let an integral combination $y=\sum c_iY_i$ of surfaces on $D$ deform along an arc of pairs $(X_t,D_t)$, with each $Y_i$ moving in a flat Cohen–Macaulay family inside the total space. Then every node $x$ with $n_x(y)\ne0$ persists along the arc. The proof uses Grothendieck's factoriality theorem for the total space.
3. **The answer at $m=4$ is negative (Theorem 3; local claim with exact certificates).** For the $m=4$ circuit with $(t_1,t_2)=(2,1)$ and support $S$ of $79$ nodes, the germ $I_S$ is smooth of dimension $113$. It equals an explicit family $\mathcal F_y$ of pairs $(X',D')$. In every member, $X'$ contains two disjoint planes $P_1',P_2'$, and $D'$ contains the cycle $2P_1'+P_2'+T'+S_{21}'$ with $T'$ a complete intersection of type $(1,2)$. Hence $\pi(I_S)=B_\Gamma$, the two-plane locus, which has empty interior in $B_v$. The first-order pinning of [two-plane grids, Corollary 5](two-plane-grids.md) is therefore exact for this circuit.
4. **Consequences (Corollary 4).** The fibre of $I_S$ over the seed cubic is smooth of dimension $59$, which explains Proposition 1. The $79$ nodes of $S$ force all $38$ nodes on $P_1\cup P_2$, so $I_S=I_{S\cup\Sigma_P}$ with $84$ nodes.
5. **The representative matters (Remark 5).** The family of sections carrying independent deformations of the five surfaces $P_1,P_2,S_{12},S_{13},S_{21}$ has only $108$ tangent dimensions. One must first merge $S_{12}+S_{13}=X\cap V(f_1,g_2g_3)$ into a single complete intersection, which can then deform.
6. **$m=5$ (§5; computation modulo $p$, not a proof).** For the $(1,4)$ circuit, $\dim T_S\le126=54+72$. The best of nine tested merged families reaches $54+71$. Whether $I_S$ is again a family over $B_\Gamma$ is open.
7. **Checks.** [checks/two_plane_rigidity.py](../checks/two_plane_rigidity.py) prints $10$ `ok` lines in about $20$ seconds.

## 0. Conventions

As in the predecessor, whose §0 is cited throughout. $X=V(F)\subset\mathbf P^5$ is a smooth cubic fourfold with disjoint planes $P_1,P_2$, $W_k=H^0(\mathcal I_{P_k}(1))$, $S_k=H^0(\mathcal O_{\mathbf P^5}(k))$. $D=X\cap V(G)$ with
$$G=f_0f_1f_2f_3+g_0g_1g_2g_3,\qquad f_1,g_1\in W_1,\quad f_2,g_2\in W_2,$$
and the other forms general. Indices are those of the verifiers: rows and columns $0,\dots,3$, border index $0$, the plane cells $(1,1)\to P_1$ and $(2,2)\to P_2$. $S_{ij}=X\cap V(f_i,g_j)$ for the other cells, $\Lambda_k=V(f_k,g_k)$ and $X\cap\Lambda_k=P_k\cup Q_k$. $\Sigma$ is the set of $128$ nodes, with the conic nodes $K_k\subset P_k\cap Q_k$, $|K_k|=10$.

**The circuit.** [Two-plane grids, Corollary 3](two-plane-grids.md) (cited) gives at $m=4$ a link circuit with $(t_1,t_2)=(2,1)$. Its border-zero coefficients are rows $(2_{P_1},1,1)$, $(1,1_{P_2},0)$, $(0,0,0)$ and $c_{Q_1}=c_{Q_2}=0$. So it is the link vector $n=n(y)$ of
$$y=2P_1+P_2+S_{12}+S_{13}+S_{21},\qquad [y]=3h^2+2[P_1]+[P_2],$$
with saturated discriminant $36$. $S=\operatorname{supp}n$ has $79$ nodes, including $K_1\cup K_2$. For a Weil divisor $z$ on $D$, $n_x(z)\in\mathbf Z$ is its local class in $\operatorname{Cl}(\mathcal O^{\rm an}_{D,x})\cong\mathbf Z$, the class group of the analytic (or complete) local ring. A Cartier divisor has $n_x=0$, and a smooth surface through $x$ has $n_x=\pm1$ (cited: [nodal link norms §1 and Example 4.1](nodal-link-norms.md)).

**Incidences.** For $S'\subseteq\Sigma$, $I_{S'}\subset S_3\times S_4$ is the germ at $(F,G)$ cut out by the critical values $v_x$, $x\in S'$, with $dv_x(F',G')=G'(\hat x)-c_xF'(\hat x)$. Its Zariski tangent space $T_{S'}$ is the common kernel of these differentials, $\pi:I_{S'}\to S_3$ is the projection, and $\Phi=\pi^{-1}(F)\cap I_S$ is the fibre. $T^v_S=\{H\in S_4:H|_S=0\}$ is the vertical tangent space. All of this is cited from [equinodal dimension count, Proposition 1(b),(d) and §6](equinodal-dimension-count.md), where §6 gives the term $-c_xF'(\hat x)$, and [two-plane grids §0](two-plane-grids.md). $B_\Gamma\subset S_3$ is the smooth codimension-$2$ germ of cubics with two disjoint planes near $P_1,P_2$. $B_v$ is the smooth codimension-$1$ Hodge germ of $[y]$, and $B_\Gamma\subseteq\pi(I_S)\subseteq B_v$ by [two-plane grids, Lemma 6](two-plane-grids.md) (cited).

**The seed.** The verifier uses the integral seed of [two-plane grids, Part C](../checks/two_plane_grids.py), with the same random seeds. It certifies $128$ distinct ordinary nodes modulo $p$, as there. Global nodality is not certified, exactly as in the predecessor.

## 1. The vertical second-order test

For $H\in T^v_S$ and a node $x$, $Q_x(H)=w^{\mathsf T}B^{-1}w$ is the second-order term of the critical value, with $B$ the Hessian of $g-c_xf$ on $T_xX$ and $w$ the gradient of $h$ on $T_xX$ ([two-plane grids, Proposition 8(b)](two-plane-grids.md), cited, including its homogeneous normalization). A vertical second-order arc $(F,G+\varepsilon H+\varepsilon^2G_2)$ keeps the nodes of $S$ to order two if and only if $G_2|_S=\tfrac12Q(H)|_S$. This is solvable if and only if $\sum_{x\in S}\beta_xQ_x(H)=0$ for every relation $\beta$ of $\operatorname{ev}_S(S_4)$. There are $12$ relations modulo $p$: $10$ relations of $E_S$ and the two conic relations, which give $\operatorname{Ob}_1,\operatorname{Ob}_2$. If $F_2$ may also vary, only the $10$ relations of $E_S$ constrain $H$, and then $\lambda_k(F_2)=-\tfrac12\operatorname{Ob}_k(H)$, as in the predecessor's §9.

**Proposition 1 (computation modulo $p$; Part D of the verifier).** At the $m=4$ seed:

(a) $\dim T^v_S=59$, $\dim T^v_\Sigma=36$, and $\operatorname{ev}_S(S_4)$ has $12$ relations;

(b) all $12$ quadratic forms $H\mapsto\sum_x\beta_xQ_x(H)$ vanish identically on $T^v_S$, and so do $\operatorname{Ob}_1,\operatorname{Ob}_2$.

$\operatorname{Ob}_1$ is nonzero on the larger space $T^v_{K_1}$, as in the predecessor's Proposition 8(c). So the predecessor's test has the trivial answer: $Q(H)|_S\in\operatorname{ev}_S(S_4)$ for every $H\in T^v_S$, and no vertical arc loses a plane at second order. Before Theorem 3 this was only a computation over $\mathbf F_p$. Corollary 4(a) proves it over $\mathbf Q$.

A first diagnostic was the Jacobian of the $12$ quadrics at points of $T^v_\Sigma$. It vanishes identically. This is expected once $\dim T^v_S$ is constant along the smooth fibre of the grid family, and it already suggested the smooth fibre of Corollary 4.

## 2. Weil divisors force nodes

**Lemma 2 (local claim).** Let $\gamma:(\Delta,0)\to S_3\times S_m$, $t\mapsto(F_t,G_t)$, be a holomorphic arc with $\gamma(0)=(F,G)$, $X_t=V(F_t)$ smooth and $D_t=X_t\cap V(G_t)$. Put $\mathcal D=\{(p,t):p\in D_t\}$. Let $\mathcal Y_1,\dots,\mathcal Y_r\subset\mathcal D$ be closed subschemes, flat over $\Delta$ and Cohen–Macaulay of pure dimension $3$, and $y_t=\sum_ic_i[\mathcal Y_{i,t}]$. If $x$ is an ordinary node of $D_0$ with $n_x(y_0)\ne0$, then $v_x(\gamma(t))=0$ for all small $t$, so $D_t$ has a node near $x$.

*Proof.* $\mathcal X=\bigcup_tX_t\times\{t\}$ is smooth near $(x,0)$, and $G_t|_{X_t}$ has a nondegenerate critical point near $x$ with critical value $v_x(t)$. By the Morse lemma with parameters there are coordinates $(u_1,\dots,u_4,t)$ on $\mathcal X$ near $(x,0)$ with $\mathcal D=\{u_1^2+\dots+u_4^2+v_x(t)=0\}$. Suppose $v_x\not\equiv0$, say $v_x(t)=t^k\cdot(\text{unit})$. If $k=1$, $\mathcal D$ is smooth at $(x,0)$. If $k\ge2$, it has an isolated singularity there, a hypersurface singularity of dimension $4$. It is factorial by Grothendieck's theorem [SGA 2, Exp. XI, Cor. 3.14]: a complete intersection that is factorial in codimension $\le3$ is factorial. In both cases the analytic local ring $R=\mathcal O_{\mathcal D,(x,0)}$ is a UFD; its localizations at primes of height $\le3$ are regular. Each $\mathcal Y_i$ is Cohen–Macaulay of pure codimension $1$ in $\mathcal D$, so its ideal is unmixed of height one. In a UFD the primary ideals of the principal height-one primes are their powers, so the ideal is principal, $(h_i)$. Flatness makes $t$ a nonzerodivisor on $R/(h_i)$. Since $R$ is a domain, $(h_i,t)$ is a regular sequence, and in a Noetherian local ring it can be permuted. So $h_i|_{D_0}$ is a nonzerodivisor on $\mathcal O_{D_0,x}$ and cuts out the fibre $\mathcal Y_{i,0}$. Hence $y_0=\sum_ic_i\operatorname{div}(h_i|_{D_0})$ is Cartier at $x$, and $n_x(y_0)=0$. This is a contradiction. ∎

Lemma 2 gives only the inclusion of such families into $I_S$. [Two-plane grids, Proposition 8](two-plane-grids.md) shows that it can be strict. There the conic nodes $K$ persist over a neighbourhood of $F$ in $S_3$, while $P_1$ does not.

## 3. The answer at degree four

**The family $\mathcal F_y$.** The parameters are $g\in GL_6$ near $1$, a cubic $F''\in(W_1W_2)_3$ near $F$, and
$$a,c\in W_1,\quad b\in W_2,\quad q\in(W_2)_2,\quad A\in S_2,\quad B\in(W_2)_2,\quad C\in W_1,\quad E,L\in S_1 .$$
They map to
$$\mu=\bigl(g\cdot F'',\ g\cdot(abA+acB+qbC+qcE+F''L)\bigr)\in S_3\times S_4 .$$
$(W_2)_2$ denotes the quadrics vanishing on $P_2$. The seed parameter is $g=1$, $F''=F$, $a=f_1$, $b=f_2$, $c=g_1$, $q=g_2g_3$, $A=f_0f_3$, $E=g_0$ and $B=C=L=0$. Indeed $G=(f_1f_2)(f_0f_3)+(g_2g_3)g_1g_0$, checked over $\mathbf Z$.

Each term lies in $(W_1)$, in $(W_2)$, in $(a,q)$ and in $(b,c)$, up to the multiple $F''L$ of $F''$. So every member $D'$ contains the planes $P_1'=g(V(W_1))$, $P_2'=g(V(W_2))$, the surface $T'=X'\cap V(a,q)$ and $S_{21}'=X'\cap V(b,c)$, all moved by $g$. At the seed, $T=X\cap V(f_1,g_2g_3)=S_{12}+S_{13}$, a reduced complete intersection, and $S_{21}'=S_{21}$. So the cycle $y'=2P_1'+P_2'+T'+S_{21}'$ specializes to $y$.

**Theorem 3 (local claim; exact certificates at the seed).** At the $m=4$ seed, the germ $I_S$ is smooth of dimension $113$ and equals the image of a neighbourhood of the seed parameter under $\mu$. Every cubic in it contains two disjoint planes, so $\pi(I_S)=B_\Gamma$. In particular $\pi(I_S)$ has empty interior in $B_v$. The same holds for data in a dense open subset of the irreducible parameter space of two-plane grid sections of degree $4$.

*Proof.* (i) *$\mu$ maps into $I_S$.* Let $s$ be a parameter near the seed $s_0$. The segment $s_0+\tau(s-s_0)$ gives an arc of pairs. Along it, the total spaces of $P_1',P_2',T',S_{21}'$ are complete intersections of codimension $3$ in $\mathbf P^5\times\Delta$. They are cut out by three linear forms, by $(F_\tau,a_\tau,q_\tau)$ and by $(F_\tau,b_\tau,c_\tau)$, all moved by $g_\tau$. So they are Cohen–Macaulay of pure dimension $3$. They are flat over $\Delta$ because every fibre has the expected dimension $2$ [Matsumura, Thm. 23.1]. They lie in $\mathcal D$. Their fibre cycle at $\tau=0$ is $y$, and $n_x(y)\ne0$ for $x\in S$ by the definition of $S$. Lemma 2 gives $v_x\circ\mu=0$ near $\tau=0$ on the segment. By analytic continuation along the segment, $v_x(\mu(s))=0$.

(ii) *Tangent bounds.* The rows of $E_S$ have rank $69$ modulo $p$. Ranks of reductions of $p$-integral data bound the ranks over $\mathbf Q$ from below. So $\dim_{\mathbf C}T_S\le182-69=113$ (Part B). The explicit tangent vectors of $\mu$ at $s_0$ are integral polynomials and have rank $113$ modulo $p$ (Part C). So $\operatorname{rank}d\mu_{s_0}\ge113$.

(iii) *Smoothness.* For $s$ near $s_0$, $\operatorname{rank}d\mu_s\ge113$ by lower semicontinuity. Also $\operatorname{rank}d\mu_s\le\dim T_{\mu(s)}I_S\le\dim T_{\mu(s_0)}I_S\le113$, by (i) and upper semicontinuity of the Zariski tangent dimension. So $\mu$ has constant rank $113$, and by the rank theorem the image of a small neighbourhood contains a smooth $113$-dimensional germ $M\ni(F,G)$, with $M\subseteq I_S$. The germ $I_S$ embeds in a smooth germ $N$ of dimension $\le113$, and $M\subseteq I_S\subseteq N$. Hence $M=N$, and $I_S=M$ as complex spaces.

(iv) Every cubic $g\cdot F''$ contains the disjoint planes $g(P_1),g(P_2)$, so $\pi(I_S)\subseteq B_\Gamma$. Equality holds because the image of $d\pi$ has rank $54=\dim B_\Gamma$ (Part C), or because the grid family of the predecessor lies in $I_S$. $B_\Gamma\subsetneq B_v$ has codimension $1$.

For general data: the argument applies to every datum at which the node certificates and the two rank bounds hold. These rank and node conditions are Zariski-open in the irreducible parameter space and nonempty, since they hold at the seed. ∎

The conclusions about $I_S$ use only the cycle $y$ and $S=\operatorname{supp}n(y)$. They do not use that $n$ is a circuit. That $n$ is a circuit of the link lattice of $D$ rests on [two-plane grids, Theorem 1(d)](two-plane-grids.md), which at $m=4$ holds on a dense open set of data, and on global nodality of $D$, which is not certified at the seed.

**Corollary 4 (local claim).** In the situation of Theorem 3:

(a) $\pi|_{I_S}$ is a submersion onto $B_\Gamma$ at the seed, and $\Phi$ is smooth of dimension $59$ with tangent space $T^v_S$. So every $H\in T^v_S$ is the velocity of an arc in $\Phi$, and Proposition 1(b) holds over $\mathbf Q$: the second-order fibre conditions vanish on $T^v_S$.

(b) Let $\Sigma_P=\Sigma\cap(P_1\cup P_2)$, with $19$ nodes on each plane. Then $I_S=I_{S\cup\Sigma_P}$. The $5$ nodes of $\Sigma_P\setminus S$ are forced by $S$.

*Proof.* (a) Smoothness and the rank $54$ of $d\pi$. (b) Apply Lemma 2 to each of the flat families $P_1',P_2'$ separately, with $n_x(P_k)=\pm1$ at every node on $P_k$. This gives $I_S=\mathcal F_y\subseteq I_{S\cup\Sigma_P}\subseteq I_S$. ∎

Part E of the verifier is consistent with (b). Every $H\in T^v_S$ vanishes at the $5$ plane points outside $S$. On every other block of nodes outside $S$, some $H\in T^v_S$ is nonzero, so no further node is forced to first order.

**Remark 5 (the unmerged cycle).** Deform $P_1,P_2,S_{12},S_{13},S_{21}$ independently: planes are rigid in $X$, and $S_{ij}$ moves as a complete intersection $X\cap V(f_i+\varepsilon f',g_j+\varepsilon g')$. The first-order deformations of $D$ that carry all five have vertical dimension $54$, and $54+54=108<113$ (Part E, `info`). The five missing directions smooth exactly the $8$ nodes on the cubic curve $S_{12}\cap S_{13}=X\cap V(f_1,g_2,g_3)$ off $P_2$. There $n_x(S_{12})=-n_x(S_{13})$, because the two surfaces lie in opposite rulings. Merging $S_{12}+S_{13}$ into $T$ makes the cycle Cartier there and lets $T'$ move off these nodes. This is how $\mathcal F_y$ was found.

## 4. What this says about the predecessor's question

* *$m=4$.* The answer is negative. $\pi(I_S)=B_\Gamma$, so the $(2,1)$ circuit does not reach a general point of $C_{36}$ near $F$, to any order. The first-order obstruction of [two-plane grids, Corollary 5](two-plane-grids.md) is an all-order obstruction here. The conic nodes alone do not pin the planes [two-plane grids, Proposition 8](two-plane-grids.md). Together with the line nodes of $S$ they do, and $I_S$ is the family in which the merged cycle deforms.
* *Mechanism.* Let $D'\in I_S$ near the seed, and transport the class of $y$ to the blowup $\hat Y'$ of $D'$ at its nodes. The transported integral class is of type $(1,1)$ because $h^{2,0}(\hat Y')=0$ [equinodal dimension count, Proposition 1(a)](equinodal-dimension-count.md), so by Lefschetz $(1,1)$ it is the class of a divisor. Its pushforward to $D'$ is a Weil divisor with link vector $n$ at the nodes near $S$. So every $D'\in I_S$ carries such a Weil divisor. Lemma 2 gives the converse inclusion for any flat family of representatives. At $m=4$ near the seed, all of $I_S$ comes from one representative, and that representative contains both planes. A two-plane grid representative $\sum c_{ij}S_{ij}+\sum_k(c_{P_k}P_k+c_{Q_k}Q_k)$ of $n$ has $c_{P_k}=t_k+c_{Q_k}$. If it is effective, it contains $P_k$ whenever $t_k>0$. So a transport of such a circuit off $B_\Gamma$ needs a representative outside the grid surfaces, such as a member of $|y+kh|$ on $D$ without the planes as components, that deforms with $X'$.
* *For the test itself.* The first-order criterion, smoothness of $I_S$ with $\rho_S=c$ ([equinodal dimension count, Proposition 1(c)–(d) and §6](equinodal-dimension-count.md)), says "fail" for these circuits, and that verdict was correct at $m=4$. The second-order test of the predecessor's §9 is degenerate, because the fibre is smooth. A second-order test cannot distinguish $B_\Gamma$ from $B_v$ when the family of the merged representative already fills $T_S$.

## 5. Degree five (computation modulo $p$, not a proof)

For the $(1,4)$ circuit of [two-plane grids, Corollary 3](two-plane-grids.md) at $m=5$, the border-zero coefficients are rows $(1_{P_1},1,2,2)$, $(4,4_{P_2},2,2)$, $(1,0,1,0)$, $(2,0,2,0)$. The support has $248$ of $324$ nodes. Modulo $p$, at the verifier's $m=5$ seed, $\dim T^v_\Sigma=61$, $\dim T^v_S=72$ and $\dim T_S=126=54+72$. These are upper bounds over $\mathbf Q$. These computations are exploratory and not in the verifier. For several decompositions of $y$ into reduced complete intersections $X\cap V(\prod_{i\in I}f_i,\prod_{j\in J}g_j)$ plus the planes, I computed the first-order deformations of $D$ that carry independent deformations of all pieces:

| decomposition (multiplicities in front; $I\times J$ rows $\times$ columns) | vertical dimension |
| --- | --- |
| cells, no merging | $68$ |
| $2(12\times34)+(34\times13)+(4\times13)+(1\times2)+4(2\times1)$ | $71$ |
| rows: $(1\times234)+(1\times34)+2(2\times134)+2(2\times1)+(34\times13)+(4\times13)$ | $70$ |
| columns: $2(12\times34)+(234\times1)+(24\times1)+2(2\times1)+(34\times3)+(4\times3)+(1\times2)$ | $70$ |
| $2(124\times3)+(3\times13)+2(4\times1)+2(12\times4)+4(2\times1)+(1\times2)$ | $70$ |
| $2(124\times3)+(3\times13)+2(24\times1)+2(2\times1)+2(12\times4)+(1\times2)$ | $70$ |
| $2(124\times3)+(3\times3)+2(12\times4)+(234\times1)+(24\times1)+2(2\times1)+(1\times2)$ | $70$ |
| $(12\times34)+(124\times3)+(12\times4)+(3\times13)+(4\times13)+(4\times1)+4(2\times1)+(1\times2)$ | $69$ |
| $(12\times34)+(124\times3)+(12\times4)+(34\times13)+(4\times1)+4(2\times1)+(1\times2)$ | $69$ |

Multiplicities do not enter these first-order computations. The referee reproduced the first five rows; the last four are mine only.

None reaches $72$. The best family is exactly the subspace of $T^v_S$ that vanishes at the six nodes of the lines $L_{1403}$ and $L_{2403}$, where the evaluation of $T^v_S$ has rank $1$ (referee's computation). These nodes lie on the curves $X\cap V(f_i,f_4,g_3)$, $i=1,2$, in column $3$. Merging along column $3$ frees them but freezes others. Assume that the ranks modulo $p$ are the ranks over $\mathbf Q$. Then either another representative is needed, from an untested grid decomposition or from outside the grid forms, or $I_S$ is singular or non-reduced at the seed. If instead $\dim_{\mathbf Q}T^v_S=71$, the best family could fill $I_S$. The vertical second-order test of §1 is again degenerate at $m=5$. Modulo $p$, $\operatorname{ev}_S(S_5)$ has $68$ relations, and all $68$ fibre quadrics vanish on $T^v_S$ (exploratory script). So the missing direction, if obstructed, is obstructed only at order $\ge3$.

## 6. Failed and limited arguments

* *A dimension criterion for openness.* Before Theorem 3 I derived the following. If the fibre $\Phi$ had dimension $\le48$, then Krull's bound $\dim I_S\ge182-79=103$, upper semicontinuity of fibre dimension and $\pi(I_S)\subseteq B_v$ would force every component to map onto an open subset of $B_v$. It was to be tested through the cone of the $12$ fibre quadrics in $T^v_S$. The criterion is sound but empty here: the quadrics vanish and $\dim\Phi=59$.
* *Local analysis at points of $T^v_\Sigma$.* I planned to bound the components of that cone through the Jacobian of the quadrics at general points of $T^v_\Sigma$. The Jacobian is zero, because $T^v_\Sigma$ lies in the radical of every quadric. After Proposition 1(b) the whole of $T^v_S$ does.
* *The first family.* Sections $f_1f_2A+f_1g_1B+g_1g_2g_3C+f_2g_2g_3E+FL$ keep the five original surfaces with shared forms. They give $54+54=108$, like the independent deformations of Remark 5. The merged complete intersection $T$ was needed.
* *Other grid representatives at $m=4$.* I began to enumerate effective representatives $y+\sum_ir_i(\text{row }i)+\sum_js_j(\text{column }j)$. I stopped once the merged family filled $T_S$. Every such representative contains $2P_1+P_2$.

## 7. Checks run

* `/tmp/hodge-venv/bin/python -B checks/two_plane_rigidity.py` (Python 3.13, no third-party packages; imports `grid_sections.py`, `plane_grid_sections.py` and `two_plane_grids.py`). It runs in about $20$ seconds and prints five part headers, $10$ lines beginning with `ok`, $2$ `info` lines and `all checks passed`. Ranks are computed modulo $p=2147483629$.
  * *Part A.* The seed's $128$ certified ordinary nodes, the circuit $(t_1,t_2)=(2,1)$ with cycle $y$ and $|S|=79$.
  * *Part B (certificate).* $\operatorname{rank}E_S=69$, hence $\dim T_S\le113$; $\operatorname{rank}\operatorname{ev}_S(S_4)=67$.
  * *Part C (certificate and exact identities).* The seed identity over $\mathbf Z$; random integral members of $\mathcal F_y$ vanish on $P_1$ and $P_2$ over $\mathbf Z$; the vertical family vectors span $T^v_S$; the $113$ family vectors have rank $113$; consistency: they lie in $T_S$ and their image in $S_3$ has rank $54$.
  * *Part D (consistency).* Proposition 1(b), and $\operatorname{Ob}_1\ne0$ at a random vector of $T^v_{K_1}$ but $=0$ at one of $T^v_S$, by the predecessor's routine. The draft drew these two vectors incorrectly (§8). The check now draws one coefficient per basis vector and verifies that the vectors lie in these spaces.
  * *Part E (consistency).* The forced plane points of Corollary 4(b); Remark 5 as `info`.
* The §5 computations at $m=5$ were run with throwaway scripts based on the same routines. They are not in the repository.
* The controls `checks/marked_circuits.py` (20 marked nodes, rank 19) and `checks/marked_obstruction.py` (motion ranks 8 and 7) were rerun and pass. The predecessor's `checks/two_plane_grids.py` was rerun: $52$ `ok`, `all checks passed`.

Not machine-checked: Lemma 2, the semicontinuity and rank-theorem steps of Theorem 3, and the cited inputs. Global nodality of the seed is not certified.

## 8. Review

One fresh referee reviewed the draft and the verifier, reading them without changing the repository. The repository's `hodge-referee` agent was not available as a subagent type in this session. As [automatic rounds](automatic-round.md) prescribes, I launched the review through the Agent tool with the model alias `opus`, extra-high effort and the referee's instructions. The requested model was Opus 5.6. The referee reported running as Opus 5.5, and I did not retry. It wrote throwaway scripts only in a scratch directory outside the repository.

* **What the referee ran.**
  * The verifier (10 `ok`, 2 `info`, about 20 seconds) and the two controls.
  * All $128$ nodes from scratch at $90$ digits. Line nodes came from exact kernels, plane nodes from resultants of $2\times2$ minors, then Newton refinement and nondegeneracy checks.
  * Node persistence by Newton's method on $F'=0$, $\nabla G'=\lambda\nabla F'$, independent of Lemma 2 and of the ruling signs.
    * Along members of $\mathcal F_y$ at $\varepsilon=10^{-12}$ and $10^{-6}$, the critical values are below $2\cdot10^{-83}$ at the $84$ nodes of $S\cup\Sigma_P$. At the other $44$ nodes they are of order $\varepsilon$.
    * A random quartic added to $G$ destroys every node.
    * A random cubic added to $F$ destroys the conic nodes and keeps the line nodes, where $\nabla G=0$.
  * The family tangent vectors built independently by symbolic differentiation of $\mu$. They have rank $113$ exactly over $\mathbf Q$ and modulo three further primes, image rank $54$ in $S_3$ and vertical rank $59$.
  * Numerical ranks over $\mathbf C$: $E_S$ has rank $69$, with a singular-value gap from $3\cdot10^{-4}$ to $2\cdot10^{-20}$; $\operatorname{ev}_S(S_4)$ has rank $67$.
  * The fibre quadrics at correctly drawn random points of $T^v_S$ for $m=4$ and $m=5$, all zero, with the positive control on $T^v_{K_1}$.
  * Remark 5, and the $m=5$ numbers of §5 (the first five rows of the table).
* **Verdicts.** Supported: Proposition 1, Lemma 2, Theorem 3 as a local claim, Corollary 4 and Remark 5. Theorem 3 depends on the cited ruling and sign rule of [two-plane grids, Theorem 1(b),(c)](two-plane-grids.md), which determines $S$, and on [equinodal dimension count §2](equinodal-dimension-count.md) for the codimensions of $B_\Gamma$ and $B_v$. The Newton check confirms step (i) without the sign rule. Betti rationality is neither used nor claimed. The family is built from the known algebraic cycle, as is appropriate for a calibration. The results are consistent with the predecessor's Lemma 6, Proposition 7(c) ($113-90=23$) and Proposition 8, since $I_S\subset I_K$.
* **Error found and repaired.** The verifier's random vectors in the second Part D line drew a new coefficient for every monomial. So they did not lie in $T^v_{K_1}$, resp. $T^v_S$. The outcome is unchanged with correct vectors, and the main Part D line, which uses all basis pairs, was unaffected. The line now draws one coefficient per basis vector and checks membership. An exploratory script of mine had the same pattern. The conclusions of §1 rest on the basis computation, not on it.
* **§5 errors repaired.** The rows decomposition needed the multiplicities $2(2\times134)+2(2\times1)$. The missing direction at $m=5$ lies only at the nodes of $L_{1403}$ and $L_{2403}$. It does not involve $L_{1203}$: the best family does not vanish there, because $n(S_{13})+n(S_{23})=0$. The dichotomy at $m=5$ overclaimed. It is now conditional on the ranks modulo $p$ being the ranks over $\mathbf Q$, and it allows untested decompositions.
* **Wording repaired.** "Vertical arc" in Summary 1 is now an arc with vertical first-order term. Summary 2 is aligned with the hypotheses of Lemma 2. The analytic local ring is named in §0 and Lemma 2. Lemma 2 now states the permutation of the regular sequence, and Theorem 3(i) justifies flatness by miracle flatness. The open-set statement uses Zariski-open rank conditions. The note now says that the conclusions about $I_S$ do not use the circuit property. The mechanism paragraph of §4 now goes through Lefschetz $(1,1)$. The citations of the equinodal dimension count were corrected, because Proposition 6 there concerns $m=3$ and $\S6$ gives the $c_x$ term. Lemma 2 is marked as a standard principle, with literature pointers suggested in review and not consulted.
* **Escalation.** The referee found no substantive disagreement and recommended against escalation. Each point was repairable and is repaired above. The result calibrates a case where the Hodge conjecture is known. So the one permitted escalation to Fable 5.2 was not used. The weakest points are the cited unrefereed inputs: the ruling rule and the circuit structure of [two-plane grids, Theorem 1](two-plane-grids.md), and global nodality of the seed, which is not certified.

## 9. First remaining gap and next question

The general gap is unchanged: for a nonzero rational primitive Hodge class, some row in the proven range must pair nontrivially with it. For the calibration question, the first-order criterion is now exact for the $m=4$ two-plane circuit. The remaining question concerns representatives.

**Next question.** At $m=5$, for the $(1,4)$ circuit with $\dim T_S=126$, is $I_S$ again the family of one representative of $y$, and is $\pi(I_S)=B_\Gamma$? If no representative built from grid forms fills $T_S$, find the missing first-order direction geometrically. Then decide whether it is obstructed, which can happen only at order $\ge3$ because the second-order fibre test is degenerate (§5), or tangent to sections carrying a Weil divisor without the planes. Computing $\dim_{\mathbf Q}T^v_S$ exactly is the first step. More generally: is there any degree $m$ and any two-plane grid circuit with $t_1t_2\ne0$ such that some member of $|y+kh|$ on $D$, with no plane among its components, deforms with $D$ over a general point of $B_v$?

## References

* Repository: [two-plane grids](two-plane-grids.md) §0, Theorem 1, Corollary 3, Corollary 5, Lemma 6, Propositions 7 and 8, §9; [equinodal dimension count](equinodal-dimension-count.md) Proposition 1, §2, §6; [nodal link norms](nodal-link-norms.md) §1, Example 4.1; [automatic rounds](automatic-round.md).
* A. Grothendieck, *Cohomologie locale des faisceaux cohérents et théorèmes de Lefschetz locaux et globaux (SGA 2)*, Exp. XI, Cor. 3.14 (a complete intersection local ring that is factorial in codimension $\le3$ is factorial). Recalled, not consulted.
* H. Matsumura, *Commutative Ring Theory*, Cambridge 1986: Thm. 23.1 (miracle flatness), §16 (permuting regular sequences in local rings). Recalled, not consulted.
* For Lemma 2 as a principle: a Weil divisor that is not $\mathbf Q$-Cartier at a node of a threefold obstructs smoothing that node in a family carrying the divisor. This is familiar from the deformation theory of nodal threefolds, for example R. Friedman, Simultaneous resolution of threefold double points, *Math. Ann.* 274 (1986) 671–689, and Y. Namikawa and J. Steenbrink, Global smoothing of Calabi–Yau threefolds, *Invent. Math.* 122 (1995) 403–419. These pointers were suggested in review and not consulted; no novelty is claimed for Lemma 2.
* S. Zucker, The Hodge conjecture for cubic fourfolds, *Compositio Math.* 34 (1977) 199–209.
