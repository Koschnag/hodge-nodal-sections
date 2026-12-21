# An integral generator on the coefficient-ten Dwork fourfold

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** [Exact plane and norm computations](../checks/invariant_lattice.py) · [High-degree smoothing](high-degree-smoothing.md) · [Consequences for small sums](averaged-triples.md)

**Later check.** The [explicit sign surfaces](split-surface.md) give the projected square and the same integral lattice by a [direct computation on the special fiber](surface-pairings.md). The integral link lift below additionally supplies an integral algebraic representative of the primitive generator.

## 1. Statement and inputs

Let $X\subset\mathbf P^5_{\mathbf C}$ be given by $\sum z_i^6=10\prod z_i$, with $h$ the hyperplane class, $H=h^2$ and $H^2=6$. Write $G$ for the product-one diagonal sixth roots modulo scalars, of order $1296$. Let $P$ be the group average followed by orthogonal projection away from $H$. Write $\mathrm{Hdg}^4(X,\mathbf Z)$ for integral cohomology classes of type $(2,2)$.

**Proposed conclusion.** There is an integral algebraic cycle with cohomology class $A$ such that
$$
\mathrm{Hdg}^4(X,\mathbf Z)^G=\mathbf Z H\oplus\mathbf Z A,
\qquad H\cdot A=0,\qquad A^2=16416 .
$$
Thus the integral cycle class map covers this entire invariant sector. Invariance here concerns cohomology. The cycle representing a class need not itself be stable under $G$. No conclusion about all Hodge classes on arbitrary varieties follows.

The starting point is the [432-node quadric construction, §§2–7](../papers/nodal-quadric.pdf). We need its node and defect calculation, the period formula in the full circle convention and especially the square $(P\gamma)^2=456$ in §7. Here $\gamma$ is the primitive class in that convention. The nonvanishing alone would not give the asserted normalization. We also use the [link comparison, §§2–4](../papers/nodal-rank.md) and [the twelve phase representatives](sum-recovery.md#1-the-orbit-on-the-coefficient-ten-fourfold). The saturation argument below requires neither the crystalline filtration calculation of Supplement T nor the square of the unaveraged class.

The invariant primitive part of the full middle cohomology has dimension five. At the Fermat point the invariant Jacobian monomials in the five residue degrees are exactly $(\prod z_i)^j$, $0\le j\le4$. Indeed each exponent is between zero and four and they must all agree modulo six. The Hodge ranks of this group summand are constant along the smooth pencil, so its $(2,2)$ part has complex dimension one. In particular the integral Hodge lattice in the statement has rank at most two. Integral weak Lefschetz gives $H_3(X,\mathbf Z)=0$, hence $H^4(X,\mathbf Z)$ is torsion-free.

## 2. Passing from the full local parametrization to an integral cycle

Let $Y=X\cap V(z_1z_2+z_3z_4+z_5z_6)$, let $\Sigma$ be its nodes, and remove open conical balls to obtain the compact exterior $N$ with boundary $L=\coprod_s L_s$. Here $L_s\simeq S^3\times S^2$. The integral sequence of the pair and excision give
$$
H_4(Y,\mathbf Z)\longrightarrow H_3(L,\mathbf Z)
\longrightarrow H_3(N,\mathbf Z).
$$

**The image in the link group is saturated.** Indeed, choose a nearby smoothing of the complete intersection. Its exterior identifies with $N$, and the Milnor pieces have the homotopy type of $S^3$. For the local topology see [Rossi, §2](https://arxiv.org/pdf/math/0412514#page=6), or write the local smoothing as $\sum(x_j+i y_j)^2=\epsilon>0$ and contract $y$ while adjusting the length of $x$. Both the Milnor pieces and the original cones have zero $H_2$, and $H_1(L)=0$. Mayer–Vietoris gives the same cokernel of $H_2(L)\to H_2(N)$ for $H_2(Y)$ and for the second homology of the smoothing. This is $\mathbf Z$ by integral weak Lefschetz. Consequently
$$
H_3(N,\mathbf Z)\simeq H^3(N,L;\mathbf Z)
\simeq H^3(Y,\Sigma;\mathbf Z)\simeq H^3(Y,\mathbf Z)
$$
is torsion-free by Poincaré–Lefschetz duality, excision and the universal coefficient theorem.

Orient each link generator so its local Thom tube is the generator covered by the full parametrization $u=\rho e^{i\theta}\xi$, $\xi\in S^3$. As in [the blowup calculation, §4](../papers/nodal-blowup.md), this parametrization represents **twice** the generator. The local complement retracts onto $(S^1\times S^3)/((\theta,\xi)\sim(\theta+\pi,-\xi))$, and the cover preserves orientation. Thom on the punctured ball is an integral isomorphism in these degrees.

For the three node strata of sizes $324,54,54$, write $c_s=1,-2,-1$ respectively. The rational relation in the full parametrizations therefore has coordinates $2c_s$ in the integral link generators. By saturation the vector $(c_s)$ itself lifts to $\sigma\in H_4(Y,\mathbf Z)$. On the smooth threefold $\widetilde Y$ obtained by blowing up the nodes, the exceptional quadrics have zero $H_3$. The pair sequence for their collapse gives a surjection $H_4(\widetilde Y,\mathbf Z)\to H_4(Y,\mathbf Z)$. The computation $H^2(\widetilde Y,\mathcal O)=0$ in [the nodal note, §3](../papers/nodal-quadric.pdf#page=3) and the exponential sequence make a lift the dual of an integral divisor class. Push down to get an integral surface cycle $S$ on $X$.

The link period formula is linear in the coefficients of the full parametrizations. For $\sigma$ those coefficients are $c_s/2$. Any ambiguity from a class with zero link image is ambient after rational pushforward. Thus, choosing the common sign, $[S]_{\rm prim}=\gamma/2$.

Put $d=[S]\cdot H$. Multiply the second coordinate of each pair by the respective powers of a fixed primitive sixth root with exponents $(a,b,-a-b)$, where $a=0,1$ and $0\le b<6$. Call these twelve maps $g_{ab}$. The node period table is fixed by inverse scalings within each pair and by common addition of two to the three exponents. Hence the average over these maps on the primitive class agrees with the full diagonal average. We obtain
$$
A=\sum_{a,b}(g_{ab})_*[S]-2dH=6P\gamma,
\qquad A^2=36\cdot456=16416 .
$$
In particular this is an integral algebraic class even though primitive projection in general involves division by six.

## 3. Five planes give a test for divisibility

The determinant $6\cdot16416=2^6 3^4 19$ leaves only the primes $2,3$ for a possible index, since the square of the index divides the determinant. If $(rH+sA)/\ell$ is integral with $\ell=2$ or $3$, its square forces $\ell\mid r$ since $\ell^2\mid16416$ and $v_\ell(6)=1$. Thus a nontrivial enlargement would make $A/\ell$ integral.

We explain why this would force **ordinary integer** solutions to a small norm equation. Spread the finitely many components of the cycle for $A$ to a number field while keeping their Betti classes. On the fixed variety one may choose an algebraic point of the same connected Hilbert component, since a flat family has constant cycle class. Take closures over a local ring at a prime above five, with the special cycles counted with multiplicity. The special fourfold $X_5$ is smooth Fermat. For $\ell=2,3$ use integral comparison, smooth proper base change and compatibility of the cycle class with specialization, as in [Supplement J, §1](../papers/fermat-five.md), [Milne, §§20–21](https://www.jmilne.org/math/CourseNotes/LEC.pdf) and [Fulton, §20.3](https://doi.org/10.1007/978-1-4612-1700-8). At finite coefficients these comparisons are available for every $\ell^a$, and one passes to the limit. The group action and cup product are preserved. We use the Tate twist by two.

If $A/\ell$ is integral Betti, the specialized class of $A$ is divisible by $\ell$ in integral $\ell$-adic cohomology. For any plane $\Pi$ on the geometric special fiber the number $A_{\rm sp}\cdot\Pi$ is an ordinary integer, computed using the **integral** special cycle. Its image in $\mathbf Z_\ell$ is divisible by $\ell$, so
$$
k_\Pi=(A_{\rm sp}\cdot\Pi)/\ell\in\mathbf Z .
$$
This step does not assume algebraicity of the divided Betti class.

Use coordinates $y=Mx$ with triples $x,y$. Matrices are listed by rows, with $a+5b$ encoding $a+bu$ in $\mathbf F_{25}$ where $u^2=2$ and $0\le a,b<5$. Choose
$$
B=(1,2,2,2,1,3,2,3,1),\qquad C=(21,7,11,7,21,19,14,16,14).
$$
Take $B,C,\bar C,C',C''$ in that order. The bar is fifth power on entries. The last two matrices replace the first row of $C$ by $(9,23,19)$ and $(3,8,5)$ respectively. Each satisfies $\bar M^t M=-I$. By [the clean intersection calculation](../papers/fermat-five.md#2-a-three-dimensional-space-on-the-fermat-fiber), two graphs with intersection vector dimension $0,1,2,3$ have intersection number $0,1,-4,21$ respectively. For each pair sum over the 1296 translates and subtract $1296/6$ for the ambient term. The resulting scaled Gram matrix of the five projected planes is
$$
B_0=1296\big(P[\Pi_i]\cdot P[\Pi_j]\big)_{ij}=
\begin{pmatrix}
200&-30&-30&30&20\\
-30&56&21&34&-24\\
-30&21&56&24&21\\
30&34&24&56&-21\\
20&-24&21&-21&56
\end{pmatrix}.
$$
Its leading minors are $200,10300,476000,8122500,30375000$. Thus it is positive definite over the reals and invertible over $\mathbf Q_\ell$. The five projections span the entire five-dimensional invariant primitive space, where the projector is used over $\mathbf Q_\ell$.

For $k=(k_{\Pi_i})$, the pairings with the projected planes equal the pairings with the planes themselves. Inverting their Gram matrix gives
$$
N=16416/\ell^2=1296\, k^t B_0^{-1}k .
$$
Both sides are rational, so an equality obtained in $\mathbf Q_\ell$ is also a real equality. Cauchy–Schwarz bounds the last four entries by $\lfloor\sqrt{56N/1296}\rfloor$. The [checker](../checks/invariant_lattice.py) recomputes $B_0$ from the graphs and sets $Q=25\cdot1296B_0^{-1}$, an integral matrix. For each bounded four-tuple it solves $k^tQk=25N$ in the first entry by testing the discriminant and exact divisibility.

| $N$ | Bound | Four-tuples | Nonnegative discriminants | Integer vectors |
| ---: | ---: | ---: | ---: | ---: |
| 4104 | 13 | 531441 | 68147 | 0 |
| 1824 | 8 | 83521 | 13443 | 0 |
| 16416 | 26 | 7890481 | 1090139 | 144 |

The final row is a control at the original norm. For example $(10,-25,-15,-20,10)$ satisfies the equation. The 144 vectors are numerical possibilities only. The first two rows preclude both divisions, proving saturation subject to the geometric inputs in §§1–3.

## 4. A single smooth representative

Apply the [smoothing construction](high-degree-smoothing.md) with $p=2$ to the signed cycle in §2. For each fixed integer $j$ and all sufficiently large $n$ there is a smooth irreducible surface of class $jA+nH$, hence of degree $6n$. In particular the primitive projection can be **exactly $A$**. Its self-intersection before primitive projection is $16416+6n^2$ when $j=1$. The argument provides neither explicit equations nor the least such $n$. The class $A$ alone has degree zero, so it cannot be the class of a nonempty effective surface.
