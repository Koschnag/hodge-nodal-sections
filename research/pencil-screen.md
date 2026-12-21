# Two restrictions on the search for a supporting divisor

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** [Construction target](rational-primitive.md) · [Arithmetic controls](../checks/rational_primitive.py) · [Family criterion](detection-in-families.md)

## 1. A limit must carry the right combination

Work on the mixed curve $(h,b,w)=(1+s,s,0)$ of [Supplement W](../papers/three-parameters.md) near $s=0$. Let $c$ be the full marked flat class. Use an algebraic family of divisors over a curve mapping nonconstantly to this parameter curve, allowing ramification at a point over zero. Suppose the nearby divisors detect $c$ by nonzero restriction. Suppose also that the central reduced divisor is a union of members of the 180-element [quadric orbit](sum-recovery.md#1-the-orbit-on-the-coefficient-ten-fourfold), possibly with other components having zero primitive image. Smooth ample sections are allowed as such extra components.

**Proposed necessary condition.** At least 18 distinct quadric translates are needed in this limit, hence the divisor degree in hyperplane units is at least 36. This bound is relative to the stated central support. It is not a degree bound for arbitrary detecting divisors. We do not assert that a family at the bound exists.

**Proof.** Denote the primitive projection of the image of $H_4(D_s,\mathbf Q)$ in $H_4(X_s,\mathbf Q)$ by $I_s$, identified with cohomology by duality. Trivialize the smooth ambient cohomology on a small disk. The kernels of restriction to $D_s$ contain the kernel at the center for all sufficiently small $s$. Indeed extend a basis of the central kernel as flat sections. Each restricts to a section of the higher direct image of the proper divisor family with zero stalk at zero, hence vanishes on a neighborhood by proper base change and the sheaf axiom. Dualize and project. This gives
$$
 I_s\subseteq I_0.
$$
After shrinking and deleting the central point, the image is a constant rational subspace in the chosen trivialization by constructibility. Nonzero detection implies $I_s\ne0$.

For a proper union the image in pure ambient homology comes from its individual components. One can dualize the fact that the kernel of restriction to components in degree four has weights below four, by the proper Mayer–Vietoris spectral sequence and strictness. Thus $I_0$ lies in the span of the individual primitive lines by the [nodal quadric calculation](../papers/nodal-quadric.pdf). In particular it has type $(2,2)$ at zero. Each $I_s$ is a Hodge substructure by functoriality and the algebraic primitive projector on these hypersurfaces. Since $F^3(0)\cap I_{0,\mathbf C}=0$, the same disjointness with the fixed space $I_{0,\mathbf C}$ holds for $F^3(s)$ close to zero. Consequently $I_s$ has only type $(2,2)$ there.

The [mixed-curve calculation](moving-class.md#4-a-second-order-separation-on-one-curve) leaves only the marked line among the flat Hodge classes in the 136-dimensional orbit span. A nonconstant map of curve germs still tests that line after ramification. It follows that $I_0$ must contain $c_1$, the marked value at the coefficient-ten fiber. The [18-translate minimum](sum-recovery.md#2-two-sharp-lengths-in-this-orbit) gives the bound. The proof does not require the individual components to extend. The calculation of a unique moving line used here does not apply to the pure $h$ direction alone.

## 2. Two-coordinate hyperplanes on Dwork hypersurfaces

Let $N=2p\ge4$, $d=N+2$ and let
$$
 X:\quad \sum_{i=0}^{N+1}x_i^d=\lambda\prod_i x_i,\qquad
 \lambda\ne0,\quad\lambda^d\ne d^d .
$$
This is a smooth complex hypersurface. Fix $k\mid d$, $k\ge2$. Let $\alpha\in H^N(X,\mathbf Q)$ be primitive and fixed by the product-one diagonal $k$-th roots.

**Proposed vanishing.** The restriction of $\alpha$ to every section $x_i=t x_j$, including $t=\infty$, vanishes. No Hodge-type assumption is needed. The special cases in §4 even work without diagonal invariance.

Write $x_0=t y$, $x_1=y$, with the other coordinates $z_1,\ldots,z_N$. The equation is
$$
 Y_t:\quad b y^d+\sum z_i^d-\lambda t y^2\prod z_i=0,\qquad b=1+t^d .
$$
At zero and infinity the sections are smooth. On any smooth section the restriction vanishes by weak Lefschetz, duality and primitivity. With $bt\ne0$ singular points must have all coordinates nonzero by the partial derivatives. In $y=1$ the conditions are
$$
 z_i^d=q=b/2,\qquad \prod z_i=dq/(\lambda t),\qquad q^2=(\lambda t/d)^d.
$$
When they hold the points are a free transitive orbit under $G_d$, the product-one $d$-th roots acting just on the $z_i$. The Hessian in logarithmic coordinates is $dq(dI-J)$ with $J$ the all-ones matrix. Its two eigenvalues up to scale are $d,2$. Hence all these singularities are ordinary double points.

## 3. Coverage of the invariant local vanishing cohomology

Smooth such a nodal section by replacing $b$ by $b+s$. For the resulting equation $F_s$, the exact sequence of vanishing cycles contains
$$
 H^{N-1}(Y_s)\longrightarrow \bigoplus_x H^{N-1}(\mathrm{Milnor}_x)
 \longrightarrow H^N(Y_0)\longrightarrow H^N(Y_s),
$$
where zero here refers to the smoothing parameter. See [Saito, Proposition 1](https://arxiv.org/pdf/0806.1461#page=2). We claim the first map surjects on $G_k$-invariants over $\mathbf C$.

Use residues of $A\Omega/F_s^p$ with the projective volume form and numerator degree $L=pd-(N+1)=2p^2-1$. Local values on the vanishing spheres are measured by integration over their tubes. In the affine chart $y=1$ the deformation adds a constant. For a simple pole, Morse coordinates and scaling the real vanishing sphere give leading term a nonzero constant times $A(x)s^{p-1}$, up to orientation. Indeed the residue scales as radius to the power $N-2$, and the coordinate Jacobian at the origin is nonzero. Odd terms integrate to zero. Differentiating $p-1$ times in $s$ on locally flat tubes gives the pole-$p$ integral up to the factor $(-1)^{p-1}(p-1)!$. Thus any monomial nonzero at the node gives a nonzero local value for sufficiently small nonzero $s$.

The target is the regular representation of $G_d$ since the node stabilizer is trivial and each vanishing space is one-dimensional. The projective volume is invariant under $G_d$. It therefore suffices to realize every character trivial on $G_k$ by a monomial of degree at most $L$ in the $z_i$, padded with powers of $y$.

Put $r=d/k$. Character exponents are taken modulo $d$ and common translation, so the characters in question have representatives $k b_i$, $b_i\in\mathbf Z/r$. Translating all $b_i$ by $j$ gives total degree $D_j=k\sum_i[b_i+j]_r$ with least nonnegative residues. Their mean is $N(d-k)/2$. For $k\ge3$ this is at most $L$. For $k=2$ it equals $L+1$. The degrees cannot then be constant, since successive differences would require uniform residue counts and $r\mid N=2r-2$ with $r\ge3$. Thus some $D_j\le L$ also in this case.

By exactness of finite group invariants the specialization on $G_k$-invariant degree-$N$ cohomology is injective. The smooth fiber has just the ambient line in degree $N$ by weak Lefschetz and duality, so the invariant part on the singular fiber is itself ambient. The pairing with $h^{p-1}$ on that fiber equals $\int_X\alpha h^p=0$, so the restriction vanishes. The auxiliary smoothing need not be inside $X$.

For $d=6,\lambda=10$ the parameter equation is $6^6(1+t^6)^2=4(10t)^6$. There are twelve distinct nodal parameters, each with 216 nodes. Degree seven covers only 204 of the 216 characters overall. It covers every character required above. The [checker](../checks/rational_primitive.py) verifies this arithmetic and the degree bounds for $2\le p\le6$. The general argument uses the mean calculation.

## 4. The fibers with $b=0$

Remove the closed boundary $Z$ where some $z_i=0$. The resulting open $U$ is a double cover of $T=(\mathbf C^*)^{N-1}$, by projection to the projective $z$ coordinates. Its branch locus is the Fermat hypersurface on the torus. The deck-even part of $H_c^N(U)$ is $H_c^N(T)$, pure of weight two by duality and the cohomology of a torus.

For the odd part take the sign local system on the complement of the Fermat hypersurface and the coordinate hyperplanes in $\mathbf P^{N-1}$. On this smooth affine complement the monodromy is $-1$ around each of those components, by $y^2=\sum z_i^d/(\lambda t\prod z_i)$ in a local trivialization. They form a simple normal crossings divisor, by smoothness of every nonempty coordinate restriction of the Fermat equation. The finite direct image on the torus has odd stalk zero at the branch, so the odd compactly supported cohomology is that of this local system. Extension by zero to projective space agrees with derived direct image. Indeed the local cohomology of a product of punctured disks with this system is zero, since a monodromy minus the identity is invertible. Compactly supported and ordinary cohomology therefore agree. Ordinary degree $N$ vanishes by the affine dimension bound in dimension $N-1$.

Each component of $Z$ lies on a smooth coordinate section of $X$, so every primitive class restricts to zero on that component. It follows by proper descent and strictness of weights that the restriction to $Z$ is zero. Now use $H_c^N(U)\to H^N(Y_t)\to H^N(Z)$. The image from $X$ is pure of weight $N$ and the first term has only weight two. Since $N\ge4$, the restriction is zero.

## 5. Effect on the search

At the coefficient-ten center the **full** marked class is fixed by the product-one cube roots, by [Supplement R](../papers/horizontal.md) and [the endpoint calculation](moving-class.md#1-claim-and-scope). Hence no two-coordinate pencil detects it there. On an algebraic base carrying the flat marking, the [closedness of detection](detection-in-families.md#2-a-closed-locus-at-fixed-degree) applies to each of the finitely many projective parameter lines of these pencils. Proper projection excludes them on a Zariski open neighborhood of the center in that base. For a merely local flat marking the same argument gives an analytic neighborhood. In particular this rules them out generically on the original curve R. It says nothing about hyperplanes with three or more nonzero coefficients or about general quadrics.
