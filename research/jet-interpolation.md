# Can first jets detect a prescribed Hodge class?

**Working log, 21 December 2026. AI-assisted argument for scrutiny.** This is an attempt at the general problem on an arbitrary smooth projective variety. The existence step in §6 remains open. This log makes no claim of priority or a proof of the Hodge conjecture.

[Calculations and examples](jet-tests.md) · [Earlier nodal formulation](../papers/simultaneous-equivalence.md) · [What to try next](next-run.md)

**Literature and follow-up.** [Green and Griffiths, §4.4.2, equations (4.23)–(4.29)](https://publications.ias.edu/sites/default/files/acycles1%28609%29.pdf#page=31) already discuss the prolongation bundle, Koszul quotient, Hessian normalization and the global-to-fiber obstruction. The [marked-node log](marked-circuits.md) studies a sufficient test allowing arbitrary additional singularities and a finiteness consequence. The equivalence below retains its global nodality hypothesis.

## 1. Input and output

Let $X$ be smooth, connected and projective over $\mathbf C$, of dimension $2p$ with $p\ge2$. Fix a very ample bundle $H$ and set $L=H^m$ for $m$ sufficiently large. Write $K=K_X$, $V=H^0(X,L)$, $M=K\otimes L^p$ and $B=H^0(X,M)$. Let

$$
0\longrightarrow R\longrightarrow V\otimes\mathcal O_X
\xrightarrow{j^1} J^1L\longrightarrow 0
$$

be the first jet sequence of the linear system. Thus $s\in R_x$ means that the value and first derivatives of $s$ vanish at $x$. Very ampleness gives surjectivity. Put $E=J^1L\otimes L^{-1}$ and $n=2p$.

Start with $\alpha\in H^{p,p}(X)_{\rm prim}$, initially complex. The construction in §§2–3 gives a polynomial assignment

$$
(x,s)\longmapsto P_\alpha(x,s)\in M_x,\qquad s\in R_x ,
$$

of degree $p$ in $s$. It is defined up to adding the restriction of a global degree-$p$ polynomial in $s$ with coefficients in $B$. The input does not require an algebraic representative of $\alpha$. For a given section $s$ with nodal divisor $D$ write $\Sigma=\operatorname{Sing}D$ and

$$
C_s=\operatorname{coker}\left(B\longrightarrow\bigoplus_{x\in\Sigma}M_x\right).
$$

**Proposed test.** The evaluation of $P_\alpha$ defines a class in $C_s$, independent of the choices, and

$$
\boxed{[P_\alpha(\cdot,s)]=0\text{ in } C_s\quad\Longleftrightarrow\quad
\alpha|_D=0\text{ in }H^{2p}(D,\mathbf C).}
$$

This tests a pairing with the homology carried by $D$. It need not put $\alpha$ itself in the image from this particular $D$. The geometric proof is given below. For comparison, [AJ](../papers/nodal-rank.md) uses an ambient hypersurface equation and two blocks of evaluations at potentially small degrees. Here sufficiently large $m$ and the intrinsic first jets on $X$ replace that presentation.

**How positive must $L$ be?** We use the vanishing of higher cohomology for both $\bigwedge^{p+1+j}E\otimes L^j$ and $\Omega_X^{p+j}\otimes L^j$ for $1\le j\le p$. We may take $m\ge3$ as well. These are finitely many Serre vanishings independent of the chosen $s$. Indeed $E$ is an extension of $\mathcal O_X$ by $\Omega_X^1$ with extension class $\pm c_1(L)$. Scaling a nonzero extension class by $m$ gives an isomorphic middle bundle. Equivalently filter its exterior powers by exterior powers of $\Omega^1_X$.

## 2. A global polynomial class from a cohomology class

We have a natural isomorphism up to uniform conventions for signs

$$
\mathcal Q_L=
\frac{H^0(X,M\otimes\operatorname{Sym}^p R^\vee)}
{\operatorname{im}(B\otimes\operatorname{Sym}^p V^\vee)}
\ \simeq\ H^{p,p}(X)_{\rm prim}.
$$

Indeed resolve $\operatorname{Sym}^p R^\vee$ by the degree-$p$ Koszul complex of the subbundle $(J^1L)^\vee\subset V^\vee\otimes\mathcal O_X$ and tensor with $M$. The terms, in order from the left, are

$$
C_j=\bigwedge^{p+1+j}E\otimes L^j\otimes\operatorname{Sym}^j V^\vee,\qquad 0\le j\le p .
$$

This uses $\det E=K$ and duality of exterior powers. The differential evaluated at $s$ is exterior multiplication by its first jet, up to the Koszul sign. As $C_j$ is acyclic in positive degrees for $j>0$, the iterated connecting map identifies $\mathcal Q_L$ with $H^p(X,\bigwedge^{p+1}E)$. For the exact sequence

$$
0\to\Omega_X^{p+1}\to\bigwedge^{p+1}E\to\Omega_X^p\to0,
$$

the connecting maps are cup product by $\pm c_1(L)$. The one from $H^{p-1}(\Omega_X^p)$ is an isomorphism by hard Lefschetz. The kernel of the next one is the primitive subspace. This proves the isomorphism. Use its inverse for $P_\alpha$. The quotient ambiguity evaluates on a fixed $s$ to a member of $B$.

## 3. A primitive on the complement, with prescribed leading value

We give details linking the algebraic quotient to the actual period. Take the punctured total space of $L^{-1}$ with Euler field $T$ along its fibers. Invariant holomorphic one-forms on it, expressed on the base, form $E$. Locally they are spanned by the base differentials and $dw/w$, where $w$ is a fiber coordinate. Weight-$j$ forms correspond to the extra twist $L^j$. A section $s$ gives the weight-one function $\tilde s(x,\xi)=\xi(s(x))$ and $d\tilde s$ expresses its first jet. For smooth forms in this description all antiholomorphic differentials come from the base, with coefficients holomorphic and homogeneous in the fiber variable.

Use a positive metric on $L$, its curvature as Kähler form up to normalization, and the primitive harmonic representative of $\alpha$. Set $\theta=\partial\log\|\xi\|^2$ on the punctured dual bundle. Then $b_0=\theta\wedge\alpha$ is $\partial$-closed and $\bar\partial$-closed. Indeed $\bar\partial\theta$ is proportional to the curvature and the harmonic representative is pointwise primitive. Contraction with $T$ sends $b_0$ to $\alpha$.

Construct, successively, forms $b_j$ of bidegree $(p+1+j,p-j)$, weight $j$ and polynomial degree $j$ in $s$, satisfying

$$
\bar\partial b_j=d\tilde s\wedge b_{j-1},\qquad \partial b_j=0,\qquad 1\le j\le p.
$$

The right side is closed for both differentials, by the previous equations and $d\tilde s\wedge d\tilde s=0$. Solve the first equation coefficientwise by the vanishing in §1. For a solution $b$ use $j^{-1}\partial\iota_T b$ instead. Indeed $\partial\iota_T+\iota_T\partial$ acts by $j$ on forms of weight $j$, and $\bar\partial$ commutes with $\partial\iota_T$. This establishes both equations. At $j=p$ the contraction $\iota_T b_p$ is a smooth polynomial with values in $M$. Its restriction to $R$ is holomorphic because $d\tilde s=0$ there. The recursion is the Dolbeault computation of the iterated connecting map in §2. Hence this restriction represents $P_\alpha$, up to a common nonzero sign.

Put $U=X\setminus D$ and restrict to the holomorphic section of the dual bundle given by $\tilde s=1$. Denote pullback to it by brackets. Then

$$
\beta_j=[\iota_T b_j],\qquad \beta=\sum_{j=1}^p(j-1)!\,\beta_j,\qquad
d\beta=\partial\log\|s\|^2\wedge\alpha=:\Xi .
$$

In fact $\bar\partial\beta_j=-[b_{j-1}]$ and $\partial\beta_j=j[b_j]$. The terms cancel successively, $[b_p]=0$ by degree and $[\theta]=-\partial\log\|s\|^2$. Locally $\beta_j$ has a smooth numerator divided by the $j$th power of a local equation of $D$. At a node the numerator of $\beta_p$ is exactly the value of the symbol in compatible frames.

## 4. Which combinations of local periods occur?

Write $D^\circ=D\setminus\Sigma$ and let $L_x$ denote the topological link of a node here. Trivialize $L$ and take Morse coordinates $z$ with $s=f=\sum_{i=1}^{2p}z_i^2$ locally. Fix the parametrized cycle

$$
T_x:\quad z=\rho e^{i\theta}u,\qquad (\theta,u)\in S^1\times S^{2p-1}.
$$

It is a nonzero rational generator in degree $2p$ of the local complement, as seen by integrating $d^{2p}z/f^p$. It uses the full circle. The local tube from $H_{2p-1}(L_x)$ is an isomorphism by Thom in a punctured ball. Use the preimage of $T_x$ as basis. All rank statements are unaffected by its multiplicity.

Let $\mathcal R$ be the space of relations among these local cycles in $H_{2p}(U,\mathbf C)$. It is precisely the image of the link boundary map on $H_{2p}(D,\mathbf C)$. To see this, the sequence of $(D,D^\circ)$ identifies that image with the kernel of the map from link homology into $H_{2p-1}(D^\circ)$. The global tube on this latter group can have a kernel. By Thom this kernel comes from intersecting $H_{2p+1}(X\setminus\Sigma)$ with $D^\circ$. After pushing back to $X\setminus\Sigma$ the composite is cap product with $c_1(L)$, an isomorphism by hard Lefschetz. Removing a finite set changes neither of these two homology groups for $p\ge2$. Link classes push to zero in the punctured ambient balls. Thus no nonzero class from the links is lost in taking tubes.

**Claim.** In the chosen coordinates $\mathcal R$ is exactly the bilinear annihilator of the evaluations of $B$ at the nodes, recording the coefficient in the Morse volume frame of $M$.

For a section $a\in B$, the form $a/s^p$ on $U$ is closed and its integral on $T_x$ is $2\pi i\,\operatorname{vol}(S^{2p-1})a(x)$ in that frame. Angular integration retains the constant Taylor coefficient. This proves one inclusion.

For the other inclusion, blow up $X$ at the nodes. Let $Z$ be the strict transform and $E_x^\circ$ the exceptional projective space with the quadric $D_x=Z\cap E_x$ removed. The residue map for the disjoint smooth divisors $E_x^\circ$ in the blowup minus $Z$ is a morphism of mixed Hodge structures

$$
H^{2p}(U)\longrightarrow \bigoplus_x H^{2p-1}(E_x^\circ)(-1).
$$

Its target has pure type $(p+1,p+1)$. Indeed by the Gysin sequence of the quadric in $\mathbf P^{2p-1}$, the untwisted group is the primitive middle cohomology of the quadric twisted by $(-1)$. The local periods factor through this residue map. In blowup coordinates $T_x$ is a double covering of the normal circle bundle over the real projective space of real directions in $E_x^\circ$. Integration along the normal circle is the residue, up to the fixed normalization. Morse coordinates may be taken analytically, since the divisor pair defining the residue is algebraic.

Strictness of morphisms of mixed Hodge structures therefore gives the entire image from $F^{p+1}H^{2p}(U)$. Use the inclusion of Hodge filtration in pole-order filtration, as reviewed in [Mustață and Popa, §7, pp. 18–19](https://arxiv.org/pdf/1605.08088#page=19). In decreasing convention the relevant pole complex begins in degree $p+1$ and has term $\Omega_X^{p+j}(jD)$ in degree $p+j$, $1\le j\le p$. All these sheaves have vanishing higher cohomology by §1. Its degree-$2p$ hypercohomology is thus represented by global top forms $a/s^p$. Every functional on the local cycles obtained from $H^{2p}(U)$ has the same values there as such a top form. The universal coefficient pairing now proves the claim.

## 5. The pairing

For $\sigma\in H_{2p}(D)$ let $(c_x)$ be its link vector. With the choices above we claim, up to a common orientation sign,

$$
\int_\sigma\alpha=(p-1)!\operatorname{vol}(S^{2p-1})
\sum_x c_x P_\alpha(x,s).
$$

One can work with piecewise smooth chains after truncating at small links and filling by cones. Take the normal circle bundle over the exterior chain in $D^\circ$. For fixed cuts, let the tube radius tend to zero. The integral of $\Xi$ over this tube tends to $2\pi i$ times the integral of $\alpha$ over the exterior, by the logarithmic normal factor. By Stokes the same integral is that of $\beta$ on the tubes over the boundary links. The integrals of the smooth form $\alpha$ over the cone caps tend to zero when the cuts shrink.

There is a point to check here. The form $\beta$ is generally not closed. In a node ball write $\Xi=df/f\wedge\alpha+\psi$ where $\psi$ is smooth and closed, since $d\Xi=0$ on $U$ and $d\alpha=0$. Choose smooth local primitives $du=\alpha$, $dv=\psi$ by radial contraction, with coefficients $O(|z|)$. Then

$$
\beta_{\rm loc}=-df/f\wedge u+v,\qquad d\beta_{\rm loc}=\Xi .
$$

Replace $\beta$ locally by $\beta-\beta_{\rm loc}$ when passing to homologous link tubes. This form is closed. For a link scaled to radius $\rho$ the vanishing-radius tube integral of $\beta_{\rm loc}$ is, up to sign, $2\pi i$ times the link integral of $u$, hence $O(\rho^{2p})$. Its integral over $T_x$ is also $O(\rho^{2p})$ since $df/f$ pulls back to $2i\,d\theta$. The replacement has no effect in the limit.

On $T_x$ the contribution from $\beta_j$ is $O(\rho^{2p-2j})$ for $j<p$. For $j=p$ the constant term of the smooth numerator survives, with integral $2\pi i\,\operatorname{vol}(S^{2p-1})P_\alpha(x,s)$ in the chosen frame. This proves the claimed pairing. Together with §4 and ordinary duality for $H_{2p}(D)$ it proves the test in §1. No preferred orientation of a ruling is needed for the zero test.

## 6. The open existence problem in finite-dimensional terms

Let $Z$ be a set of distinct points where the evaluations of $B$ are minimally linearly dependent. Such a set is called a circuit. Choose the unique relation up to scale, written $\ell_x\in M_x^\vee$ with $\sum_{x\in Z}\ell_x a(x)=0$ for all $a\in B$. Define

$$
W_Z=\bigcap_{x\in Z} R_x\subset V,\qquad
f_{\alpha,Z}(s)=\sum_{x\in Z}\ell_x P_\alpha(x,s)
\quad(s\in W_Z).
$$

The polynomial $f_{\alpha,Z}$ is independent of the representative of the symbol. A circuit has size at most $1+\dim B$. Call $Z$ admissible here if $W_Z$ contains a nonzero section whose divisor has only ordinary double points, allowing additional nodes away from $Z$.

**Fixed-degree statement.** Some nodal $D\in|L|$ detects $\alpha$ if and only if there is an admissible circuit $Z$ with $f_{\alpha,Z}$ a nonzero polynomial on $W_Z$.

Indeed every relation on a finite set is a sum of circuit relations, by subtracting a multiple of a minimal relation to eliminate one entry and inducting. Thus detection implies the circuit condition by §5. Conversely, having only nodes is open on $\mathbf P(W_Z)$ since the incidence of a singular point with degenerate Hessian projects properly. Intersect this nonempty open set with the complement of the polynomial zero set. The circuit relation, extended by zeros at other nodes, proves detection there. This reduces the fixed-degree test to a bounded number of points and polynomial rank conditions, given the complex symbol. Determining exact Betti rationality from numerical periods is a separate issue.

**What would suffice for the general conjecture?** For every $X,H,p$ as in §1 and every nonzero *rational* primitive Hodge class, prove existence of such a circuit for some sufficiently large $m$. The degree and the section may depend on the class. This assertion is open.

Here is why detection would suffice, even without specifying the whole supported class. Induct on the codimension $p$, starting with Lefschetz $(1,1)$. In dimension $2p$, a detected rational class restricts nontrivially to the resolution of $D$ because the exceptional quadrics have zero $H^{2p-1}$, by the pair sequences for the contraction. On that smooth resolution of dimension $2p-1$, duality gives a rational Hodge class in degree $2p-2$ pairing nontrivially with the restriction. For instance, take the orthogonal complement of the kernel of this nonzero Hodge functional under a rational polarization, with the appropriate Tate twist. By the induction hypothesis the dual class is algebraic. Its pushforward pairs nontrivially with the original primitive class on $X$.

The primitive projection of an algebraic middle class is then algebraic, because the removed term is the hyperplane class times a rational Hodge class of codimension $p-1$. The pairing is definite up to sign on primitive rational Hodge classes. A proper subspace of primitive algebraic classes would therefore have a nonzero rational Hodge orthogonal complement, contradicting detection. This proves the entire middle case conditionally.

For clarity, the codimension induction must cover other dimensions too. For dimension below $2p$ hard Lefschetz reduces to a smaller codimension. For dimension $d>2p$, induct upward in $d$ at fixed $p$. Restrict the given Hodge class to smooth members of a general hyperplane pencil. They are algebraic by dimension induction. The countable collection of relative products of Hilbert schemes for differences of cycles with rational coefficients supplies one component dominating the pencil with the desired fiber class. Indeed an uncountable set of smooth fibers is covered, and the cycle class is locally constant in the pulled-back local system on each connected component over the smooth locus. Take a multisection, close its cycles on the blown-up pencil and divide by the multisection degree. This gives an algebraic class on the blowup agreeing with the desired pullback on a general fiber. By the codimension-two blowup formula its exceptional component comes from a rational Hodge class of codimension $p-1$ on the base locus, hence is algebraic by induction. Subtract it after accounting for its restriction as follows. The difference between the desired class on $X$ and the pushed-down class restricts on a general hyperplane to the Gysin image of that base-locus class, up to sign. This restriction alone does not automatically give an algebraic lift on $X$.

More explicitly, on the pencil base $B_0$ of dimension $d-2$ write the exceptional coefficient as $b\in H^{2p-2}(B_0)$. For $d>2p$, weak Lefschetz gives a unique lift from $X$ since $2p-2<d-2$. This lift is Hodge and is algebraic by the smaller-codimension induction. The Gysin image on the general fiber is its restriction times the hyperplane class. Correct the pushed-down class on $X$ by the same product. The remaining difference restricts to zero on a general fiber, so weak Lefschetz injectivity proves equality. Compare the pencil argument of [Thomas, Proposition 2.1](https://arxiv.org/pdf/math/0212216#page=3).

In the other direction the Hodge conjecture, together with the construction for algebraic inputs in [Supplement B](../papers/simultaneous-equivalence.md), gives such sections at all sufficiently large degrees. Thus the missing existence assertion has the full force of the conjecture.

## 7. A weaker existence result and a counterexample to removing rationality

For every nonzero complex primitive $\alpha$ there is always a finite witness **allowing different sections at different points**. Put $D_0=\dim\operatorname{im}(B\otimes\operatorname{Sym}^p V^\vee)$ in the numerator of §2. There exist at most $D_0+1$ pairs $(x_i,s_i)$ with $s_i\in R_{x_i}$ and fiber functionals $\ell_i$ such that

$$
\sum_i \ell_i a(x_i)\,s_i^{\otimes p}=0\quad\text{for all }a\in B,
\qquad \sum_i\ell_i P_\alpha(x_i,s_i)\ne0.
$$

Indeed restrict point evaluations to the span of the denominator and one representative of $P_\alpha$. This span has dimension $D_0+1$ by §2. Evaluations on the total space of $R$ separate these sections, hence a basis of evaluations in the dual suffices. They may even be taken on the dense open of pairs with a single ordinary node. For each fixed point, third and higher powers of a very ample bundle allow an arbitrary quadratic term at that point and give a base-point-free system off it after a double vanishing condition. Apply Bertini. The argument does not force the sections $s_i$ to agree.

**Why a purely complex argument merging all such witnesses cannot work.** A very general smooth sextic fourfold has nonzero complex primitive $(2,2)$ space but zero rational primitive Hodge space. One way to see the second assertion is to work on countably many simply connected charts of the smooth parameter space. A nonzero rational flat primitive class cannot remain of type $(2,2)$ on an open set. Differentiating its pairings with the pole-two residues would annihilate every product of two sextics in the degree-twelve Jacobian piece. These products span it and the primitive pairing is nondegenerate, a contradiction. Avoid the countably many proper Hodge loci. The complex dimension is the coefficient of $t^{12}$ in $(1+t+\cdots+t^4)^6$, namely $1751$. See [Carlson and Griffiths](https://publications.ias.edu/sites/default/files/infinitesimalvariations_0.pdf) for the residue description.

On this fourfold every nodal divisor in $|H^m|$ has zero primitive image. In fact its resolution has $H^2(\mathcal O)=0$ by the hypersurface sequence and the blowup calculation in [AJ, §2](../papers/nodal-rank.md), applied on the smooth sextic. Here $H^2(X,\mathcal O_X)=0$ and $H^1(X,K_X(mH))=0$ by the projective hypersurface sequence. No vanishing of $H^2(\mathcal O)$ on an arbitrary smooth ambient fourfold is presumed. Thus the image is algebraic and the primitive part must vanish. Every nonzero complex primitive $(2,2)$ class here has witnesses with varying $s_i$ but none using a common $s$ at any sufficiently high degree. This illustrates exactly where the Betti rationality assumption must enter a future proof.
