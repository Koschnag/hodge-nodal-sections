# Two ways to compute a marked evaluation

**Research log · 21 December 2026 · AI-assisted, unrefereed.** [First jets](jet-interpolation.md) · [Earlier relative argument](marked-circuits.md) · [Rank growth in a family](elliptic-plateaus.md) · [Explicit fourfold calculation](elliptic-symbols.md)

We study a linear functional obtained by evaluating a first-jet symbol on a finite set of critical points. One calculation factors its value on infinitesimal variations through the obstruction to moving those points. A second computes the functional directly when the points are cut out by a normal derivative on a smooth support. Both arguments use the Koszul complex. They avoid the relative-period comparison of the earlier log. Neither supplies a support for an arbitrary rational Hodge class.

For context, the prolongation construction occurs in [Green and Griffiths, §4.4.2](https://publications.ias.edu/sites/default/files/acycles1%28609%29.pdf#page=31). The identification of the infinitesimal period map with Kodaira–Spencer contraction is classical, see [Carlson, Green, Griffiths and Harris, §2(a)](https://publications.ias.edu/sites/default/files/infinitesI.pdf#page=35). We claim no priority.

**Clarification on choices.** In §2 a chosen last term gives a functional on the value cokernel. Varying that representative can change the functional on the full cokernel. The [reduced value spaces](reduced-obstruction.md) give the canonical pairing and explain why it is well defined on actual obstruction vectors.

## 1. The first-jet quotient, with a choice of sign

Let $X$ be smooth complex projective of dimension $2p$, $p\ge2$, and $L$ a very ample line bundle. Write

$$
V=H^0(L),\qquad M=K_X L^p,\qquad B=H^0(M),\qquad
E=J^1 L\otimes L^{-1},\qquad R=\ker(V\otimes\mathcal O_X\to J^1L).
$$

Assume positive cohomology vanishes for $\bigwedge^{p+1+j} E\otimes L^j$ for $1\le j\le p$ and $\bigwedge^{p+2+j} E\otimes L^j$ for $1\le j\le p-1$. These assumptions hold for large powers by filtering $E$ using $0\to\Omega_X^1\to E\to\mathcal O_X\to0$. Use

$$
\mathcal Q_L=
\frac{H^0(M\otimes\operatorname{Sym}^p R^\vee)}
{\operatorname{im}(B\otimes\operatorname{Sym}^p V^\vee)}
\simeq H^p(\textstyle\bigwedge^{p+1} E)
\simeq H^{p,p}_{\rm prim}(X).
$$

The first isomorphism follows from the degree-$p$ Koszul resolution in [the first-jet log, §2](jet-interpolation.md). Its terms before the target are $\bigwedge^{p+1+j}E\otimes L^j\otimes\operatorname{Sym}^j V^\vee$ for $0\le j\le p$. The second is projection to $\Omega^p_X$ followed by the primitive identification. The same projection in the adjacent degree gives

$$
H^{p-1}(\textstyle\bigwedge^{p+2} E)\simeq H^{p+1,p-1}_{\rm prim}(X).
$$

Indeed the preceding connecting map is cup product by $\pm c_1(L)$ from $H^{p-2}(\Omega_X^{p+1})$ to $H^{p-1}(\Omega_X^{p+2})$, an isomorphism by hard Lefschetz. The next connecting map cuts out the primitive kernel.

Fix $s\in V$ with vanishing first jet on a finite reduced set $Z$ and put $T=j^1s\in H^0(E\otimes L)$. A relation $\ell=(\ell_x)$ annihilates evaluation of $B$ on $Z$. With $a$ a class in $H^p(\bigwedge^{p+1}E)$ write

$$
F(a)=\sum_{x\in Z}\ell_x P_a(x,s)
$$

using a representative of its quotient class. The ambiguity evaluates to a member of $B$.

Here is the convention for computing $F$. Start with a closed Dolbeault representative $a_0$. Solve

$$
\bar\partial a_j=T\wedge a_{j-1},\quad
a_j\in A^{0,p-j}(\textstyle\bigwedge^{p+1+j} E\otimes L^j),\quad 1\le j\le p.
$$

Then $F(a)=\sum\ell_x a_p(x)$ up to one choice of Koszul sign, fixed throughout. Solving with polynomial dependence on $s$ gives the quotient representative on $R$ by the iterated connecting map. Solving for one fixed $s$ gives the same answer. In fact, a change by $\bar\partial c_0$ propagates as $T\wedge c_0+\bar\partial c_1$ at the next stage, and recursively by the vanishings. At the top only $T\wedge c_{p-1}$ and a holomorphic section of $M$ remain. These changes are killed by first-jet vanishing and the relation, respectively.

## 2. First-order motion and the marked functional

Let $\xi$ be a closed $(0,1)$-form with values in $E^\vee$. The dual jet sequence identifies $E^\vee$ with first-order differential operators on $L$ with scalar symbol, fitting into $0\to\mathcal O_X\to E^\vee\to T_X\to0$. A first-order variation of $(X,L)$ has such a class. Its projection to $H^1(T_X)$ is the Kodaira–Spencer class. Use the sign convention in which extending $s$ requires solving

$$
\bar\partial b=\langle\xi,T\rangle,\qquad b\in A^{0,0}(L).
$$

This follows by differentiating the holomorphic-section equation in a smooth trivialization of the family. Equivalently, on overlaps the infinitesimal changes of coordinates and frames act on $s$ by first-order operators, and differences of the local derivatives of $s$ are their evaluations on $T$.

Assume $b$ exists, for instance if $H^1(L)=0$ or if the equation already varies in the family. Its value class

$$
o_Z(\xi)= [b|_Z]\in\operatorname{coker}\big(V\to H^0(L|_Z)\big)
$$

is well defined. Changing the representative of $\xi$ adds an operator applied to $s$, zero on $Z$, and solutions differ by $V$. If the section and its marked singularities lift together, this class is zero. Indeed differentiating the value along a moving point gives no contribution from point motion because $ds=0$. Conversely, if each marked Hessian is invertible, subtract a global section to make $b|_Z=0$ and solve the differentiated gradient equations for the point velocities using the Hessians. This concerns first-order motion only. It imposes no condition on the unmarked locus and gives no higher-order lifting result.

For $v\in H^{p-1}(\bigwedge^{p+2}E)$ form the shorter sequence

$$
\bar\partial v_j=T\wedge v_{j-1},\qquad
v_j\in A^{0,p-1-j}(\textstyle\bigwedge^{p+2+j} E\otimes L^j),\quad 1\le j\le p-1.
$$

Here $v_0$ represents $v$ and $v_{p-1}$ takes values in $K_X L^{p-1}$. Contract the exterior factor by $\xi$ and put its antiholomorphic differential on the left. In these conventions $\bar\partial$ commutes with $T\wedge$ on the bundle factor, and anticommutes with $\iota_\xi$ for closed $\xi$.

**Factorization.** For the contraction $[\iota_\xi v_0]\in H^p(\bigwedge^{p+1}E)$ the following identity holds in the convention of §1.

$$
\boxed{F([\iota_\xi v_0])=\sum_{x\in Z}\ell_x\,b(x)v_{p-1}(x).}
$$

To see this take $v_{-1}=v_p=0$ and set $a_j=\iota_\xi v_j+b\,v_{j-1}$ for $0\le j\le p$. The identity

$$
\iota_\xi(T\wedge w)=\langle\xi,T\rangle w-T\wedge\iota_\xi w
$$

cancels the two terms involving $\langle\xi,T\rangle$ in $\bar\partial a_j$. What remains is $T\wedge a_{j-1}$. At $j=p$ the same calculation uses $T\wedge v_{p-1}=0$ by exterior degree. At the marked points the last term is $b v_{p-1}$ as claimed. Taking $\xi=0$ and $b$ any global section shows that the right side is a functional on the value cokernel. In particular it factors through $o_Z(\xi)$.

Under the projections in §1 this contraction is, up to sign, contraction of the underlying $(p+1,p-1)$ class by the Kodaira–Spencer class. To check this, split $E$ locally as $\Omega_X^1\oplus\mathcal O_X$. Projecting to the part containing the quotient factor after contraction kills the scalar part of the operator. Contraction of the remaining cotangent factors is the usual operation.

**Consequence.** Every infinitesimal base direction along which the marked equation moves forces $F$ to vanish on the image of the corresponding infinitesimal period map from primitive $(p+1,p-1)$ to primitive $(p,p)$. A nonzero value is a certificate that this motion is impossible. A zero value need not certify motion. The displayed functionals may fail to separate the value cokernel.

## 3. A trace calculation when a support is available

Suppose $S\subset X$ is smooth connected of dimension $p$, $s|_S=0$, and its normal derivative $\sigma$ is a regular section of $G=N_{S/X}^\vee\otimes L|_S$ with nonempty finite reduced zero set $Z$. These are ordinary double points of the equation. In adapted coordinates the tangent block is zero and the mixed block is the invertible Jacobian of $\sigma$. By adjunction $K_S\det G=M|_S$.

Suppose $B\to H^0(M|_S)$ is onto and $K_S\otimes\bigwedge^j G$ has no higher cohomology for $1\le j\le p$. Then $Z$ is a single circuit. For its trace relation the functional $F$ is, up to a common nonzero normalization,

$$
\boxed{\alpha\longmapsto\int_S\alpha,\qquad \alpha\in H^{p,p}_{\rm prim}(X).}
$$

Here is a direct comparison. Restriction of jets gives

$$
0\to N_{S/X}^\vee\to E|_S\to E_S:=J^1(L|_S)\otimes(L|_S)^{-1}\to0 .
$$

Since $E_S$ has rank $p+1$, the exterior filtration has quotient maps

$$
(\textstyle\bigwedge^{p+1+j}E\otimes L^j)|_S
\longrightarrow \det E_S\otimes\textstyle\bigwedge^jG
=K_S\otimes\textstyle\bigwedge^jG .
$$

Indeed at least $j$ conormal factors are required and one quotients by terms with more than $j$. Under these maps the differential $T\wedge$ becomes $\sigma\wedge$ since $T|_S=\sigma$ in the conormal subbundle. Fix the ordering of factors to absorb an overall sign. At $j=0$ the map on cohomology is restriction of the primitive class to $S$, by compatibility with projection to ordinary differentials. At $j=p$ it is restriction of $M$ under adjunction.

Thus the sequence of §1 restricts and projects to the Dolbeault calculation of the iterated boundary for the Koszul resolution of $M|_Z$ on $S$, starting at $K_S$. Its boundary sends $a_p|_Z$ to the restriction of $a_0$. By the vanishing hypotheses the cokernel of evaluation identifies with $H^p(K_S)\simeq\mathbf C$. Under Serre duality this boundary is dual to restriction of constants to $Z$ using the complete-intersection adjunction $M|_Z\simeq\omega_Z$. One can also compute locally using the components of $\sigma$ as parameters. The trace weights are a common scalar times the inverse Jacobians of $\sigma$ in compatible frames. Each is nonzero, proving minimal dependence. Taking the trace of the restricted class gives the boxed pairing. The argument does not require the divisor to be smooth outside $S$.

## 4. Two separate uses

Section 2 supplies an upper bound on the space of all rows when they move along a common base stratum. Section 3 supplies individual rows from known supports. The [family calculation](elliptic-plateaus.md) combines the bounds to give arbitrarily long intervals of constant rank followed by a strict increase. The [explicit example](elliptic-symbols.md) calculates the obstruction directly. Neither calculation proves that every direction left over by the differential test can actually be attained.
