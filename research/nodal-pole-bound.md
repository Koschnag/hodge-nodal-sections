# A finite test for a prescribed nodal divisor

**Proposed argument · 21 December 2026 · AI-assisted, unrefereed.** [Four exact tests](../checks/nodal_pole_bound.py) · [Explicit central primitive](sextic-primitive.md) · [Why support matters](rational-primitive.md)

We fix a **reduced divisor with only ordinary double points**, allowing the smooth case. Two bounds below concern this hypothesis. They give no bound on the degree of a divisor that will support a given Hodge class, or even a reason that such a nodal divisor has to exist.

## 1. The local calculation

Let $X$ be smooth of dimension $n=2p\ge2$ over $\mathbf C$. Write $D=(q=0)$ on a smooth affine open. Suppose $\beta=\eta/q^k$ is a meromorphic $j$-form there with $\eta$ regular, $0\le j<n$, and $d\beta$ has pole order at most $k$. Then
$$
q\,d\eta-k\,dq\wedge\eta=q^{k+1}d\beta. \tag{1}
$$
For $k>0$ the leading coefficient of $\eta$ is closed for $dq\wedge-$ modulo $q$.

The latter Koszul complex is exact on the smooth part of $D$. At a node take completed Morse coordinates with $q=\sum u_i^2$. Over the regular completed local ring the cochain Koszul complex has cohomology only in degree $n$, the residue field. The short exact sequence given by multiplication by $q$ then gives cohomology modulo $q$ only in degrees $n-1,n$, one copy of the residue field in each. In degree $n-1$ a generator is
$$
 \rho=\iota_{\sum u_i\partial_i}\,\mathrm{vol},\qquad
 dq\wedge\rho=2q\,\mathrm{vol},\qquad d\rho=n\,\mathrm{vol}.
$$
Indeed the connecting map sends it to twice the volume generator.

If $j=n-1$, write $\eta=a\rho+dq\wedge\gamma+q\eta_1$ formally at the node, with $a$ constant. Divide (1) by $q$ and evaluate the coefficient of the volume form at the node. This gives
$$
 (n-2k)a\,\mathrm{vol}=(q^k d\beta)|_{\rm node}. \tag{2}
$$
Thus the leading class vanishes when $k>p$ and the right side vanishes. For $j<n-1$ the Koszul class vanishes without this extra test. Faithful flatness of completion and exactness of coherent global sections on the affine open give $\eta=dq\wedge\gamma+q\eta_1$ algebraically whenever these local classes vanish. For $j\ge1$ and $k>1$ replace
$$
 \beta\ \longmapsto\ \beta+\frac1{k-1}d(\gamma/q^{k-1})
 =\frac{\eta_1+d\gamma/(k-1)}{q^{k-1}} .
$$
For $j=0$ vanishing simply means divisibility by $q$. In particular, if a regular top form on the affine open is exact after inverting $q$, it has a primitive with pole order **at most $p$**. Start with any primitive, which exists on the affine complement by algebraic de Rham theory, and repeat the reduction. Compare the general setting of [Dimca and Sticlaru on Koszul complexes and pole order](https://arxiv.org/abs/1108.3976).

## 2. A bounded kernel on a projective variety

For smooth projective $X$ and such a $D$, put $K^j=\Omega_X^j(jD)$ with the exterior differential. Then
$$
\ker\big(H^n_{\rm dR}(X)\to H^n_{\rm dR}(X-D)\big)
=\ker\big(H^n_{\rm dR}(X)\to\mathbb H^n(X,K^\bullet)\big). \tag{3}
$$
Only the kernel on classes from $X$ is asserted.

Take a finite affine cover trivializing $D$, with affine intersections. Represent the input by a regular Čech–de Rham cocycle. If its restriction is exact, use a primitive in the total Čech complex on $X-D$. On each intersection this is a cochain with finite poles along $D$, by localization. Write $\beta_j$ for the part of form degree $j$ and Čech degree $n-1-j$. Its derivative is the corresponding component of the input up to a signed Čech coboundary of $\beta_{j+1}$. The top part therefore has regular derivative. Reduce it to pole order $p\le n-1$ by §1, changing the total primitive by total coboundaries. Such corrections may affect the next lower form degree.

Descend in $j$. If $\beta_{j+1}$ has pole order at most $j+1$, so does $d\beta_j$. For $1\le j\le n-2$, every order $k>j$ can now be lowered by §1. The correction only changes degrees $j$ and $j-1$. Finally a function with differential having at most simple poles has no pole, also by (1). The resulting primitive lies in $K^\bullet$. The other inclusion follows by restriction. In particular there is no assertion here that the bounded complex computes the whole cohomology of the open variety.

## 3. One homogeneous linear system on a hypersurface

Let $X=(F=0)\subset\mathbf P^{n+1}$ be smooth of degree $d\ge2$. Put $D=X\cap(Q=0)$ for a degree-$m$ polynomial with nonzero restriction, subject to the same nodal hypothesis. Assume
$$
 m\ge d,\qquad m>(n+2)(d-2).
$$
Use $\Omega=\iota_E(dX_0\wedge\cdots\wedge dX_{n+1})$ for the Euler field $E$. Suppose the primitive cohomology class under test is
$$
 \alpha=\operatorname{Res}\frac{P\Omega}{F^{p+1}},\qquad \deg P=(p+1)d-n-2.
$$
This includes primitive Hodge classes by the [Griffiths description](https://arxiv.org/pdf/1307.1250#page=8), combining lower poles with powers of $F$. The partials $F_i$ form a regular sequence with socle degree $(n+2)(d-2)$ in the quotient. Choose a polynomial vector $A$ of degree $m-d+1$ satisfying $A(F)=Q$. Define
$$
 T(g)=\operatorname{div}(gA/Q),\qquad
 f=\frac{Q^n}{p!}T^p(P),\qquad D_{ij}=F_j\partial_i-F_i\partial_j.
$$

**Claim.** The restriction $\alpha|_{X-D}$ is zero if and only if there are homogeneous polynomials $C_{ij}$ of degree $(n-1)m-n$ satisfying
$$
\boxed{\quad f=\sum_{i<j}\big(QD_{ij}C_{ij}-(n-1)C_{ij}D_{ij}Q\big)\pmod F.\quad} \tag{4}
$$
The degree on either side is $nm+d-n-2$. All choices of $A$ give the same yes/no answer. The socle inequality may be replaced by the explicit condition $Q\in(F_0,\ldots,F_{n+1})$, still keeping $m\ge d$.

**Top form.** On the complement of $Q$, subtracting exact forms lowers the $F$-pole. In fact for a homogeneous numerator of the required degree and $r\ge1$,
$$
 d\left(\frac{\iota_{gA/Q}\Omega}{F^r}\right)
 =\left(\frac{T(g)}{F^r}-r\frac{g}{F^{r+1}}\right)\Omega .
$$
Consequently $\xi=\operatorname{Res}(f\Omega/(Q^nF))$ represents the restriction. Each application of $T$ adds at most two poles in $Q$. For $g=H/Q^{2l}$ the next numerator is $Q\operatorname{div}(HA)-(2l+1)H A(Q)$. Thus $f$ is polynomial and modulo $Q$ is a constant times $P A(Q)^p$. At every node, $dQ$ is proportional to $dF$ on the affine cone away from its vertex. Hence $A(Q)=0$ there because $A(F)=Q$. In particular the leading coefficient of $\xi$ at order $n$ vanishes there.

**Global primitive.** The open $X-D$ is affine. If $\xi$ is exact there, consider a primitive on it as a meromorphic Čech cochain on $X$. For the top primitive piece every order $k>n$ can be reduced. At $k=n$ equation (2) still permits reduction, by the just-proved vanishing of the leading coefficient. Now use the descent in §2 to obtain a total primitive with $\beta_j$ of order at most $j$. This argument for the specific $\xi$ handles its possible order-$n$ pole, which was absent in (3).

All Čech degrees above zero in the primitive can be eliminated, using
$$
 H^{n-1-j}(X,\Omega_X^j(jm))=0,\qquad 0\le j<n-1 .
$$
For $j=0$ use the hypersurface sequence. For $j>0$ the exterior conormal resolution has terms $\Omega_{\mathbf P}^{j-l}(jm-ld)|_X$, $0\le l\le j$. For $l<j$ the twist is at least $(j-l)d>j-l$. In the restriction sequence the twist before restriction drops by $d$, so it is nonnegative. By the projective space cohomology of differential forms the only possible higher cohomology of that preceding term occurs at twist zero and degree $j-l$. Twist zero here requires $l=j-1$ and $m=d$, hence degree one, which can affect only global sections on $X$. The last term $\mathcal O_X(j(m-d))$ has no intermediate cohomology. Its possible top cohomology would contribute to degree $n-j$, above the degree needed. This proves the displayed vanishing by the resolution. Starting at $j=0$, the lowest remaining Čech component is a cocycle since $\xi$ is a global top form. Subtract a total coboundary lifting it, successively increasing the form degree. The derivative raises pole order by at most one. This produces a **global** primitive of order at most $n-1$.

The leading-coefficient check at order $n$ is essential. On affine space with the quadratic $q$ of §1, $\mathrm{vol}/q^n=d(-\rho/(n q^n))$. A primitive of order $n-1$ would give a numerator vanishing at the origin by (1), which is impossible.

**Polynomial lift.** By adjunction, $\Omega_X^{n-1}((n-1)m)$ is $T_X((n-1)m+d-n-2)$. The Euler sequence restricted to $X$, $H^1(X,\mathcal O_X(t))=0$ for all $t$, and polynomial restriction lift a section to a homogeneous vector $B$ of degree $(n-1)m+d-n-1$. Tangency says $B(F)=LF$. Subtract $(L/d)E$ to make $B(F)=0$ without changing the section. The Koszul syzygies of the partials then give $B=\sum C_{ij}D_{ij}$ of the stated degrees. A primitive with this convention is $-\operatorname{Res}(\iota_B\Omega/(FQ^{n-1}))$. Differentiation gives (4), since the residue anticommutes with $d$ and the $D_{ij}$ have zero divergence. Conversely (4) supplies this primitive directly. Sufficiency uses only that $Q|_X$ is nonzero and the indicated $A$ exists.

## 4. Tests and limits

On the quadric fourfold $F=\sum_{i=0}^5 X_i^2$ take $P=1$, $Q=\sum a_i X_i^2$ and $A_i=a_i X_i/2$. Simple eigenvalues give no singularities. For each double eigenvalue the corresponding coordinate line cuts $X$ in two points. The other four coordinates are local parameters there, and the quadratic part has the four nonzero eigenvalue differences as its coefficients. These are all the nodes.

In (4) each $C_{ij}$ is quadratic. Project to monomials even in every variable. Only $X_iX_j$ contributes in slot $ij$, and those columns have no odd part. With $y_i=X_i^2$ eliminate $y_5$ by $F$. The [checker](../checks/nodal_pole_bound.py) uses the resulting 15 columns, computes both ranks over the rationals and substitutes a solution in the last case.

| $a$ | Nodes | Rank | With target | Exact on the complement |
| --- | ---: | ---: | ---: | --- |
| $1,2,3,4,5,6$ | 0 | 10 | 11 | no |
| $1,1,2,3,4,5$ | 2 | 10 | 11 | no |
| $1,1,2,2,3,4$ | 4 | 10 | 11 | no |
| $1,1,2,2,3,3$ | 6 | 10 | 10 | yes |

In the last case the section contains planes given by choosing one isotropic line in each two-dimensional block, consistent with the positive test. These are four examples, with no proposed general threshold in the number of nodes.

For the mixed sextic at $m=36$, equation (4) has 15 slots of degree **104**, with equality in degree **144** modulo the sextic. This gives a finite, very large test for a proposed nodal section. The known central product of 18 quadrics has positive-dimensional singularities and is outside the necessity argument. Its separate partial fractions are treated [here](sextic-primitive.md). A uniform way to obtain a suitable divisor from Hodge data is still missing.
