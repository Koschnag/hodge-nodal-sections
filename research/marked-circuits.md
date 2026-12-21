# Can we ignore the other singularities of a section?

**Research log · 21 December 2026 · AI-assisted, unrefereed.** We investigate a sufficient test for the rational Hodge conjecture. The proposed argument allows singularities of arbitrary type away from a finite marked set. Existence of suitable marked sets for arbitrary rational Hodge classes is open.

[First-jet construction](jet-interpolation.md) · [Search and positive controls](marked-search.md) · [Exact arithmetic](../checks/marked_circuits.py)

## 1. Scope and prior work

The quotient on the first-jet incidence, its interpretation by a Koszul complex, the square root of the Hessian and the difficulty of passing from global to fiberwise information already appear in [Green and Griffiths, *Algebraic Cycles and Singularities of Normal Functions*, §4.4.2, equations (4.23)–(4.29)](https://publications.ias.edu/sites/default/files/acycles1%28609%29.pdf#page=31). Their discussion of the Leray edge map is directly relevant to the open step here. We make no priority claim for this framework or the deductions below. See also [Thomas, Theorem 1.1](https://arxiv.org/pdf/math/0212216#page=1) and [Brosnan, Fang, Nie and Pearlstein](https://arxiv.org/abs/0711.0964) for related reductions.

Let $X$ be smooth, connected and projective over $\mathbf C$ of dimension $2p$, $p\ge2$. Fix a very ample bundle $H$ and $L=H^m$. Write $V=H^0(L)$, $M=K_X L^p$, $B=H^0(M)$, $E=J^1L\otimes L^{-1}$ and $R_x=\ker(j^1_x:V\to J^1_x L)$. Use the vanishing hypotheses of [the first-jet log, §1](jet-interpolation.md). Also assume that for $p<a<2p$ and $1\le j\le 2p-a$ the bundles $\bigwedge^{a+1+j}E\otimes L^j$ have no positive cohomology. These are finitely many Serre vanishings for all sufficiently large $m$.

For a primitive complex $(p,p)$ class $\alpha$, write $P_\alpha(x,s)$ for the degree-$p$ symbol of that log on $s\in R_x$, with the normalization of its Dolbeault construction. It is defined modulo polynomials with coefficients in $B$. In particular no representative by a cycle is needed to define it.

Fix distinct points $Z\subset X$ forming a **circuit** for $B$. This means evaluation on $Z$ is minimally dependent. Write $\ell_x\in M_x^\vee$ for the nonzero entries of a relation, unique up to common scaling. Put

$$
W=\bigcap_{x\in Z} R_x,\qquad
f_\alpha(s)=\sum_{x\in Z}\ell_x P_\alpha(x,s),\quad s\in W .
$$

At $x$ use local coordinates and a frame of $L$. Let $A_x(s)$ be the symmetric matrix of the quadratic term of $s$, **half** the Hessian. Its determinant $D_x(s)$ takes values in $M_x^{\otimes2}$. The contraction $\ell_x^2 D_x(s)$ is a scalar polynomial of degree $2p$ on $W$.

**Proposed test.** Suppose each $D_x$ is a nonzero polynomial on $W$. Their simultaneous nonvanishing defines a nonempty open set $W^\circ$. There is no condition on the section away from $Z$. For every $s\in W^\circ$, with $D=V(s)$, we claim

$$
f_\alpha(s)\ne0 \quad\Longrightarrow\quad
\alpha|_{D_{\mathrm{red}}}\ne0.
$$

There is more structure. For a primitive integral vector of nonzero integers $(n_x)$, determined up to orientation choices, the polynomials

$$
D_Z=\ell_x^2D_x/n_x^2
$$

are the same for all $x$. There is a rational primitive Hodge class $\gamma_Z$, determined up to sign, possibly zero, for which

$$
\boxed{(2\pi^p)^2 f_\alpha^2=\langle\alpha,\gamma_Z\rangle^2 D_Z}
$$

as polynomials on $W$. Here $2\pi^p$ means $2$ times $\pi$ to the power $p$. For a different common normalization of the symbol use the corresponding common scalar. The consequences are independent of that convention.

* Either $f_\alpha$ vanishes identically or **every** $s\in W^\circ$ detects $\alpha$ through this relation.
* If one $f_\alpha$ is nonzero then $D_Z$ is a square in $\mathbf C[W]$. The image of $\alpha\mapsto f_\alpha$ has dimension at most one. A nonsquare rules out this particular circuit as a source of a nonzero pairing.
* A ratio $\ell_x^2D_x/\ell_y^2D_y$ varying with $s$, or a constant ratio outside $(\mathbf Q^\times)^2$, contradicts the marked-node hypotheses. A square determinant alone does not ensure detection.

Only a sufficient implication for the full divisor is claimed. Other singularities can make independent contributions.

## 2. The rational relation uses only the marked nodes

Fix $s\in W^\circ$ and $U=X\setminus D_{\mathrm{red}}$. At each marked node choose Morse coordinates $s=\sum z_i^2$ in a local frame. Let $T_x$ be the full-circle parametrized real $2p$-cycle $z=\rho e^{i\theta}u$ for $u\in S^{2p-1}$. In the initial coordinates let $\delta_x^2=D_x(s)$, with the sign chosen so that the volume change to Morse coordinates is $1/\delta_x$. The local integral of $b/s^p$ for $b\in B$ is

$$
2\pi i\,\operatorname{vol}(S^{2p-1})\, b(x)/\delta_x .
$$

The relations among $[T_x]\in H_{2p}(U,\mathbf C)$ form exactly the line spanned by $(\ell_x\delta_x)$. Here is why the argument of [the first-jet log, §4](jet-interpolation.md) still works.

Blow up just the marked nodes and remove the strict transform of $D_{\rm red}$. The resulting variety is smooth and contains the disjoint smooth closed divisors $E_x^\circ=\mathbf P^{2p-1}\setminus Q_x$, where $Q_x$ is a smooth quadric. The complement of these divisors is $U$. The residue on $H^{2p}(U)$ takes values in $\bigoplus H^{2p-1}(E_x^\circ)(-1)$, pure of type $(p+1,p+1)$ by the quadric Gysin sequence. Integration on $T_x$ factors through this map by normal circle integration over the real projective directions. Strictness of mixed Hodge structures gives all these periods already from $F^{p+1}$.

By the [Hodge to pole-order inclusion, Mustață and Popa §7](https://arxiv.org/pdf/1605.08088#page=19), the relevant pole complex for $D_{\rm red}$ has terms $\Omega_X^{p+j}(jD_{\rm red})$, $1\le j\le p$. It maps into the complex with terms $\Omega_X^{p+j}(jD)$ even if $D$ has multiplicities. By the assumed acyclicity in this latter complex, global top forms $b/s^p$ reproduce all the local periods. Conversely each such top form is closed on $U$. Ordinary duality and minimal dependence prove the line assertion.

This line has a rational generator, since the maps on the integral parametrized cycles are defined over $\mathbf Q$. Take a relatively prime integral generator $(n_x)$ and write $\ell_x\delta_x=\lambda n_x$ for the chosen $s$. Thus ratios of the contracted determinants are rational squares on $W^\circ$. A rational function with countable image on a nonempty complex Zariski open of a vector space is constant. The same absolute integers $|n_x|$ therefore work everywhere, with signs fixed locally by the Morse orientations. The identities of polynomials follow and $\lambda^2=D_Z(s)$.

## 3. A relative class replacing the exterior tube on a singular divisor

We give details because the smooth-exterior construction cannot simply be used where the residual singular locus has positive dimension.

Choose disjoint small balls $O$ around the marked nodes and write $U'=U\cup O$. Take a rational chain $A$ in $U$ with $\partial A=\sum n_x T_x$. In each ball cone $T_x$ radially to its node. Denote the corresponding cone by $C_x$ with $\partial C_x=T_x$. The cycle

$$
\Gamma=A-\sum n_x C_x
$$

in $U'$ is zero in $H_{2p+1}(X,\mathbf Q)$. To see this, put $\xi=\partial\log\|s\|^2$ on $U$ for a positive Hermitian metric. The form $\kappa=d\xi$ extends smoothly to $X$ as a nonzero scalar multiple of the Kähler form. Represent any class of degree $2p-1$ on $X$ by a closed form $\tau$ vanishing on smaller node balls. We can shrink the marked tubes into these balls by adding radial collars to $A$. Then $\int_{\Gamma}\kappa\wedge\tau=0$ by Stokes on $A$ and vanishing on the cones. Hard Lefschetz gives the assertion. Take a rational chain $C$ in $X$ with $\partial C=\Gamma$.

For a primitive middle cohomology class $v$ represented by its harmonic form choose a smooth form $u$ on $X$ with $du=v$ in $O$, shrinking $O$ if needed. The representative is pointwise primitive. Set

$$
\eta_v=\xi\wedge(v-du)+\kappa\wedge u
$$

on $U'$, using just the second term on $O$. This is closed since $\kappa\wedge v=0$. On $U$ it equals $\xi\wedge v+d(\xi\wedge u)$.

**Rationality.** The functional $v\mapsto(2\pi i)^{-1}\int_\Gamma\eta_v$ takes rational values on rational primitive cohomology. In relative de Rham notation with differential $(a,b)\mapsto(da,a|-db)$, the pair $(\kappa,\xi)/(2\pi i)$ is the relative first Chern class of $L$ trivialized by $s$ on $U$, up to sign. This follows from the Chern connection in the frame $s$ and its integral winding on normal circles. The relative class $[v-du]\in H^{2p}(X,O)$ is the unique lift of $v$ because $O$ is a disjoint union of balls. The product in $H^{2p+2}(X,U')$ is represented up to the factor $1/(2\pi i)$ by

$$
(\kappa\wedge(v-du),\ \xi\wedge(v-du)).
$$

The second component is extended by zero on $O$. Adding the coboundary of $(\kappa\wedge u,0)$ gives $(0,\eta_v)$. Evaluation on the relative chain $C$ proves rationality, with the sign determined by the cone convention. This argument makes no assertion about an integral filling or its denominator.

**Detection.** If $v$ restricts to zero on $D_{\rm red}$, take $u$ with $du=v$ on a whole neighborhood of $D_{\rm red}$ by compatible triangulation, de Rham theory and a cutoff. Then $\eta_v$ extends to a closed form on $X$, so its integral on $\Gamma$ vanishes. The relative product shows that changing the local primitive does not affect the integral. The same conclusion holds over $\mathbf C$.

## 4. Hodge type, normalization and independence of the equation

If $v$ is of type $(a,2p-a)$ with $a\ge p$, the construction of [the first-jet log, §3](jet-interpolation.md) gives $d\beta=\xi\wedge v$ on $U$. Start with $\theta\wedge v$ on the punctured dual bundle, replacing the initial holomorphic degree $p$ there by $a$. The successive equations take values in $\bigwedge^{a+1+j}E\otimes L^j$ and stop at $j=2p-a$. The term indexed by $j$ has smooth numerator and pole at most $j$ on the base. For $a=2p$ take $\beta=0$ since $\xi\wedge v=0$.

On $U$ the form $\eta_v$ is thus $d(\beta+\xi\wedge u)$. Shrink the tubes with their cones, compensating $A$ by collars, so the class of $\Gamma$ in $U'$ is unchanged. The cone integrals of the smooth $\kappa\wedge u$ tend to zero. On $T_x$ the pullback of $\xi$ is bounded as $\rho\to0$, and $u$ contributes $O(\rho^{2p-1})$. A term of pole $j$ in $\beta$ contributes $O(\rho^{2p-2j})$. Thus all terms vanish in the limit for $a>p$. For $a=p$ the last term alone survives, giving

$$
\frac1{2\pi i}\int_{\Gamma}\eta_\alpha
=(p-1)!\operatorname{vol}(S^{2p-1})
\sum_x n_x\,P_\alpha(x,s)/\delta_x
=\frac{2\pi^p}{\lambda} f_\alpha(s).
$$

An overall orientation can be chosen once. The middle pairing is nondegenerate on primitive cohomology. By rationality the functional is represented by a rational primitive class. Its vanishing on the components with $a>p$ gives vanishing also for $a<p$ by conjugation. Hence the representing class $\gamma_{Z,s}$ has type $(p,p)$.

For fixed complex $\alpha$ the values of the last pairing lie in a countable set, since $\gamma_{Z,s}$ is rational. On any small connected open subset of $W^\circ$ choose a holomorphic square root $\lambda$ of $D_Z$. Adjust the overall generator sign to it. The holomorphic quotient $f_\alpha/\lambda$ is therefore constant there. Applying this to a complex basis of primitive $(p,p)$ classes shows the representing class is fixed up to sign. Equivalently, if one numerator is nonzero, its square is proportional to $D_Z$ on an open set and hence everywhere. All the other numerators are proportional to it by the same argument. If every numerator is zero, the representing class is zero. This proves §1.

## 5. What remains of the general existence problem

The proposed sufficient condition for a prescribed nonzero primitive rational Hodge class $\alpha$ is now entirely on the finite set $Z$ and the vector space $W$.

1. Find a circuit for $B$ of size at most $1+\dim B$.
2. On $W$ check that the Hessian determinant at each marked point is a nonzero polynomial.
3. Check that the polynomial $f_\alpha$ is nonzero. The square and ratio tests can discard candidates early.

No condition at the unmarked points appears. This matters even in dimension four, as the [search example](marked-search.md) shows. The existence of such point sets is still open. In particular rationality of the **output** of §4 does not prove that the outputs span the rational Hodge classes supplied as **input**.

To justify sufficiency for the conjecture, a nonzero restriction of a pure class to a proper variety is detected on some resolution of a component. One proof uses the weight spectral sequence of a smooth proper hyperresolution. In degree $2p$ the kernel of restriction to the smooth degree-zero term has weights below $2p$, while the image from $X$ is pure of weight $2p$ by strictness. One can take a resolution of the union of components as the proper surjective first term of a proper smooth hypercover. Alternatively use a resolution with a lower-dimensional singular stratum and continue by induction on that stratum. On a component resolution of dimension $2p-1$ use Hodge duality and the codimension induction in [the first-jet log, §6](jet-interpolation.md). This gives an algebraic class pairing nontrivially with the prescribed one if the lower-codimension cases hold. The same reasoning in dimension four uses only the Lefschetz $(1,1)$ theorem.

**An optional equal-weight search.** In the reverse direction assume that $\alpha$ is the nonzero primitive projection of an algebraic class. There is a smooth connected support $S$ of dimension $p$ whose class has primitive part a nonzero multiple of $\alpha$, by [Supplement B, §1](../papers/simultaneous-equivalence.md). For high $m$ a general section through $S$ has only nodes, all on $S$. We explain why the full node set is one circuit and why all $|n_x|=1$ are possible in this case.

The normal derivative is a general section of $G=N_{S/X}^\vee\otimes L|_S$ by Serre vanishing for the square of the ideal of $S$. Its simple zero set is the node set $\Sigma$. Adjunction gives $K_S\det G=M|_S$. Restriction from $B$ to global sections of this bundle is surjective for large $m$. The Koszul resolution of $\mathcal O_\Sigma$ twisted by $K_S\det G$ starts at $K_S$ and then has terms $K_S\otimes\bigwedge^j G$ for $1\le j\le p$, acyclic in positive degrees by Serre vanishing. Hence the cokernel of evaluation is $H^p(K_S)\simeq\mathbf C$.

In coordinates tangent and normal to $S$, write $J_x$ for the derivative of the normal section at a zero. The trace of the connecting map to $H^p(K_S)$ has local coefficients $1/\det J_x$ in compatible frames, up to a common scalar. Indeed the Koszul boundary is locally the residue with the components of the normal derivative as denominators. In these components as coordinates, the iterated circle integral picks out the constant term, and changing volume forms supplies $1/\det J_x$. Equivalently this map is dual under adjunction to restriction of constants to $\Sigma$. Thus no coefficient vanishes. The tangent block of the Hessian is zero and the mixed block is $J_x$, so $D_x=(-1)^p2^{-2p}(\det J_x)^2$. All contracted determinants agree. The primitive integral relation of §2 therefore has unit absolute coefficients.

Since $S$ pairs nontrivially with $\alpha$ by definiteness, the [globally nodal criterion](jet-interpolation.md) makes the score nonzero. More precisely, for every primitive $(p,p)$ class the vanishing of the score implies vanishing on $S$. The two nonzero linear functionals are proportional. In particular this circuit recovers the line of $\alpha$ in the primitive space. This uses the support in the construction and leaves open the recovery of an unknown support from rationality.

## 6. Only finitely many output lines at each fixed degree

Here is a further consequence of the proposed rationality argument. It concerns varying **both the points and the equation** on a fixed $X$ with fixed $L$.

Fix a basis of the algebraic quotient $\mathcal Q_L$ of the first-jet log. For each ordered configuration, a nonzero relation $\ell$ and an equation $s\in W^\circ$, let $F$ be the row of scores on this basis. The following symmetric matrix needs no choices of square roots or relation scale.

$$
T=\frac{F^{\mathsf T}F}{\ell_1^2 D_1(s)} .
$$

Here subscript $1$ denotes the first marked point. The tensor uses the bilinear transpose. Each nonzero $T$ has rank one and its row space is the score line. **Only finitely many matrices $T$ occur.**

Indeed there are at most $1+\dim B$ points. For each size the ordered distinct points, the relation with nonzero entries, rank exactly one less than the size, the common first-jet vanishing and the open Hessian conditions describe a finite type locally closed incidence, using the evaluation bundles. The map to $T$ is regular on it. By §§2–4 the matrix, in the corresponding basis of primitive $(p,p)$ classes, is the tensor square of pairing with the rational class $\gamma_{Z,s}/n_1$, divided by $(2\pi^p)^2$. Its image is therefore countable even when the chosen basis is complex. The image is constructible by Chevalley's theorem. A countable constructible subset of complex affine space is finite, since a positive-dimensional locally closed variety has uncountably many complex points. The matrix is constant on each irreducible component. This conclusion includes the zero matrix.

Consequently, given algebraic data for the evaluation bundles, the jets and a basis of the quotient, the dimension $r_m$ of the span of all score rows has a finite algebraic test. One can sample each irreducible component, or for each candidate rank $r\le\dim\mathcal Q_L$ test whether some $r$ incidences have a nonzero $r$-row minor. The latter uses only polynomial equations and inequations on finitely many charts. Over an effective algebraically closed field such as $\overline{\mathbf Q}$ these are decidable by elimination. This is a feasibility statement. It supplies neither a practical cost bound nor a Betti rationality test.

Two consequences help delineate the remaining problem.

* If the primitive algebraic projection has dimension at least two, at any fixed degree only finitely many of its infinitely many rational lines can occur as individual outputs. Even on $(\mathbf P^1)^4$, asking for **exact recovery of every line at one fixed degree** would fail. Spanning the space or detecting every nonzero input by a pairing has different quantifiers.
* Let $A$ be the rational space of primitive projections of algebraic middle classes. Choosing a finite basis and applying §5 shows that the output span contains $A$ for all sufficiently large $m$, under the pairing identification. Conversely, assuming the Hodge conjecture in codimension $p-1$ on smooth projective varieties, every output belongs to $A$. In particular for fourfolds this converse uses only Lefschetz $(1,1)$.

For the converse, put $P=H^{2p}(X,\mathbf Q)_{\rm prim}$ and take the disjoint union $Y$ of smooth projective resolutions of the divisor components. By §3 and the weight argument in §5 the functional represented by $\gamma_{Z,s}$ annihilates the kernel of $P\to H^{2p}(Y,\mathbf Q)$. Thus $\gamma_{Z,s}$ is in the image of the dual map $H^{2p-2}(Y,\mathbf Q)\to P$ given by pushforward and primitive projection. With the appropriate Tate twist this is a morphism of polarizable Hodge structures. Splitting its kernel by a polarization gives a rational Hodge lift of type $(p-1,p-1)$, algebraic under the indicated hypothesis. Pushing forward proves the assertion. The rational and complex ranks agree because the primitive pairing is nondegenerate on the $(p,p)$ space and all the representing classes are rational.

In dimension four the proposed argument therefore gives $r_m\le\dim A$ at every allowed degree and equality for all sufficiently large $m$. There is no effective stabilization threshold here. Nor does an observed plateau prove equality with the full rational Hodge rank. The open question is precisely whether for each $X$ the output span reaches that full rank at some allowed degree. A positive answer for every $p,X,H$ would suffice by §5.
