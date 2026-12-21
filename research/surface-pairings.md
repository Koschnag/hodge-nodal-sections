# Computing the invariant projection from the surface equations

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** [The two sign ideals](split-surface.md) · [Executable calculation](../checks/split_surface.py) · [Earlier link construction](invariant-lattice.md) · [Vector bundle](surface-bundle.md)

## 1. Why reduction at five gives a direct test

Use $Z=Z_-$ of [the equations](split-surface.md#1-equations-over-the-rationals) on $X=V(F)$, the hyperplane class $\eta$, and $G$ the product-one diagonal sixth roots modulo scalars. Let $P$ denote the average on cohomology with the $\eta^2$ component removed, and put $\beta=P[Z]$. The smooth reduction at five is the Fermat sextic $X_5$. All 1296 group elements act after adjoining sixth roots of unity. We use smooth proper base change, comparison with Betti cohomology and compatibility with cycle classes and products at auxiliary primes $\ell\ne5$, with twist by two. See [Milne, §§20–21](https://www.jmilne.org/math/CourseNotes/LEC.pdf) and [Fulton, §20.3](https://doi.org/10.1007/978-1-4612-1700-8). The special cycles are the two computed colon cycles by [the separate specialization argument](split-surface.md#3-global-cycle-decomposition-including-characteristic-five).

The full invariant primitive space has dimension five and its middle Hodge part has complex dimension one. In the smooth pencil the group projector has constant ranks on the Hodge bundles. At the complex Fermat member the Jacobian exponents of invariant residues are all equal modulo six and lie between zero and four, giving exactly one invariant in each residue degree. The same total rank holds on the special fiber by comparison. We will compute the square of $\beta$ without using a period normalization, any conjecture on absolute Hodge classes, or a Frobenius or crystalline description of the Hodge line.

## 2. A plane and its orbit

On $X_5$ let $\Pi_0$ be $(y,w,j)=2(x,z,h)$. Its intersections with $Z_+$ and $Z_-$ have lengths **10 and 18**. The justification for using lengths is below. Multiplying the two coordinates in each pair by inverse sixth roots preserves both sign ideals. The two cubics in each pair acquire the same sign, so both terms of each $G_\epsilon$ change by the same scalar. Thus every plane obtained by multiplying the three ratios by arbitrary cube roots has the same intersections. These 27 planes comprise the cycle $T$ cut out by $y^3=3x^3,w^3=3z^3,j^3=3h^3$. The [test of Supplement J](../papers/fermat-five.md) gives
$$
D_5(Z)=2 Z_5\cdot T-9\deg Z=2\cdot27\cdot18-9\cdot84=216 .
$$
For $Z_+$ the answer is $-216$. The class $2[T]-9\eta^2$ is primitive and $G$-invariant. Indeed the diagonal action changes an even number of the signs in the three cubic equations, and changing one sign negates the primitive part by taking the sum of the two residual intersections. Therefore nonzero intersection alone proves $\beta\ne0$. Already this exhibits an algebraic generator **over the rationals** of the primitive invariant Hodge line at coefficient ten.

## 3. Five projected planes and sixty length pairs

Use graphs $(y,w,j)^t=B_i(x,z,h)^t$ over $\mathbf F_{25}$ with entries encoded by $a+5b$ for $a+bu$, $u^2=2$, $0\le a,b<5$. The matrices, listed by rows, are
$$
\begin{aligned}
B_0&=2I,\\
B_1&=(3,5,7,5,0,12,22,13,4),\\
B_2&=(2,5,7,14,0,13,22,17,1),\\
B_3&=(20,20,5,20,19,14,20,16,11),\\
B_4&=(21,7,11,7,21,19,14,16,14).
\end{aligned}
$$
Each satisfies $\bar B_i^t B_i=-I$ with bar denoting fifth power. Write $\Pi_i$ for the graph. Use the primitive sixth root encoded by 13. For $a=0,1$ and $b=0,\dots,5$, multiply $y,w,j$ by the powers $(a,b,-a-b)$ respectively, giving $g_{ab}$. The 36 triples of pair exponents of sum zero are covered by these twelve choices and simultaneous addition of $0,2,4$. Adding two multiplies $r,s,t$ by a common cube root, fixes the cubics, and preserves both sign ideals. Inverse scalings inside pairs also preserve the signs. Hence each of these twelve representatives has the same weight in the average against $Z$.

Listed in order of $(a,b)$, the lengths for $Z_+$ on $g_{ab}\Pi_i$ are
$$
\begin{pmatrix}
10&10&10&10&10&10&10&10&10&10&10&10\\
12&12&12&16&14&16&8&8&10&14&14&10\\
14&12&16&16&16&12&20&18&14&14&18&20\\
20&20&20&20&20&20&20&22&20&16&20&16\\
18&18&12&12&12&12&18&8&12&8&12&8
\end{pmatrix}.
$$
The [checker](../checks/split_surface.py) separately restricts both ideals to the graph in a three-variable homogeneous ring. For **each** graph both quotient rings have dimension one and their projective degrees sum to 28.

**Why these lengths give the correct intersection numbers.** The plane is a regular embedding of codimension two in the smooth fourfold. At every intersection point its two local equations on either surface give a system of parameters. The local ring of that sign has no embedded associated primes by the colon argument. The first equation is a nonzerodivisor, since otherwise the other equation alone would have to cut a surface component down to dimension zero. Hence the length of the quotient by both equations is an upper bound on the intersection multiplicity. Indeed the Koszul Euler characteristic subtracts the length of the kernel of the second equation modulo the first, with no higher correction. See [Stacks, Computing intersection multiplicities](https://stacks.math.columbia.edu/tag/0B01). The **sum** of the true intersection numbers is 28 by $[Z_+]+[Z_-]=28\eta^2$. Both upper bounds must therefore be equalities. This avoids any assumption of smoothness or Cohen–Macaulayness of the individual surfaces at the test points.

Taking the complements to 28, summing across rows and subtracting $12\cdot84/6$ gives
$$
n_i=12\big(\beta_5\cdot\Pi_i\big),\qquad n=(48,22,-22,-66,18)^t.
$$

## 4. Square and integral lattice

Let $v_i=P[\Pi_i]$. Using the [clean plane intersections](../papers/fermat-five.md#2-a-three-dimensional-space-on-the-fermat-fiber) of $0,1,-4,21$ for vector intersection dimensions $0,1,2,3$ gives
$$
B=1296(v_i\cdot v_j)_{ij}=
\begin{pmatrix}
216&24&-24&-72&-24\\
24&36&14&-33&-11\\
-24&14&36&33&-14\\
-72&-33&33&144&18\\
-24&-11&-14&18&56
\end{pmatrix}.
$$
The determinant is $273375000$. Thus the five classes form a basis over $\mathbf Q_\ell$, so
$$
\beta_5=\sum c_i v_i,\qquad c=108 B^{-1}n=(8,72,-48,-24,48)^t,
\qquad \boxed{\beta^2=9 n^t B^{-1}n=456}.
$$
This gives an independent check on the earlier nodal square, using explicit algebraic equations.

**Integrality.** Put $A=6\beta$. The twelve translates give
$$
2A=\sum_{a,b}(g_{ab})_*[Z]-168\eta^2
$$
integrally, so only divisibility at two is in question. On the special fiber
$$
A_5=\sum_i \frac{6c_i}{1296}\sum_{g\in G} g_*[\Pi_i]-
\Big(\sum_i c_i\Big)\eta^2 .
$$
All $6c_i$ are divisible by 16, the full two-part of 1296. Thus $A_5$ lies in integral 2-adic cohomology. Integral comparison at two makes $A$ integral Betti, since $H^4(X,\mathbf Z)$ is torsion-free by weak Lefschetz and universal coefficients.

**Saturation.** The pairings of $A_5$ with the five planes are $n/2=(24,11,-11,-33,9)^t$. Their differences generate the unit ideal. If $(a\eta^2+bA)/\ell$ were integral for a prime $\ell\ne5$, comparison and the equal degrees of the five planes force $\ell\mid b$, then $\ell\mid a$. The index cannot be divisible by five since the determinant $6\cdot16416$ is prime to five. As the invariant Hodge space has dimension two including $\eta^2$, this proves
$$
\mathrm{Hdg}^4(X,\mathbf Z)^G=\mathbf Z\eta^2\oplus\mathbf Z A,\qquad A^2=16416 .
$$

This argument establishes the lattice and the rational algebraic representative $A=\frac12\sum_{a,b}(g_{ab})_*[Z]-84\eta^2$. **An integral Betti class represented by a rational cycle requires a further argument for integral algebraicity.** For that stronger statement the [earlier integral link lift](invariant-lattice.md) produces an integral algebraic class of the same primitive norm on this line, hence $\pm A$. The degree-84 equations by themselves supply an integral cycle for $2A$. The [later degree-54 equations](half-surface.md) give an explicit integral cycle for $A$.
