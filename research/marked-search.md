# Finding a circuit before finding its supporting surface

**Research log · 21 December 2026 · AI-assisted, unrefereed.** [Marked-node argument](marked-circuits.md) · [First-jet quotient](jet-interpolation.md) · [Exact checker](../checks/marked_circuits.py)

These tests use products of projective spaces, where the rational Hodge conjecture is already known by the cohomology ring. A further test on a product with two elliptic curves has a proper rational Hodge subspace. The first search takes no supporting surface or divisor as input. The second construction uses a prescribed coordinate subvariety and works in arbitrarily high even dimension. Neither test establishes existence on arbitrary varieties.

**Follow-up.** The [mixed-symbol example](elliptic-symbols.md) tests two classes missed by the inherited configurations. The [rank-growth argument](elliptic-plateaus.md) studies what changes as the elliptic curves and degree vary.

## 1. A search on four projective lines

Take $X=(\mathbf P^1)^4$ with affine coordinates $x,y,z,t$, hyperplane classes $h_i$ on the factors, polarization $H=\mathcal O(1,1,1,1)$ and $L=H^2$. Then $M=K_X L^2=L$, so the evaluation space and equation space both have dimension $81$. All higher cohomology vanishings in the two logs hold. Indeed $\Omega^1_X$ splits into the four line bundles of degree $-2$ on the respective factors. After filtering the exterior powers of $E$ the degrees in every factor are at least $2j-2\ge0$. This check does not use a third-jet separation assertion at $m=2$.

The primitive space has dimension $6-4=2$ by hard Lefschetz. A basis is

$$
a=(h_1-h_2)(h_3-h_4),\qquad b=(h_1-h_3)(h_2-h_4).
$$

Write $J$ for the ordinary Hessian matrix of an equation at a zero of its first jet. Test the two symbols

$$
U_1=J_{13}J_{24}-J_{14}J_{23},\qquad
U_2=J_{12}J_{34}-J_{14}J_{23}.
$$

They are global sections of the numerator of the first-jet quotient. At a first-jet zero the Hessian is tensorial and the expressions use each factor differential exactly once, in fixed order. They therefore have values in $K_X L^2$. The scores below prove independence modulo the denominator. No identification of this ordered symbol basis with $(a,b)$ is presumed.

### Search rule

The input family consists of characters on $\mu_2\times\mu_k$ for $k=2,4,6,8,10$. Choose a nontrivial character for each coordinate, sorting the four choices and using representatives up to inversion. This is a restricted search. For a character weight $(i,j)$ the coordinate is $\epsilon^i u^j$ with $\epsilon^2=u^k=1$.

* Group the $81$ monomials with exponent $e\in\{0,1,2\}^4$ by character of $e-\mathbf1$. Centering shifts all frequencies by the same character. Require a single missing character. The weights then generate the whole character group, since a proper subgroup misses at least half the group. The orbit consists of $2k$ distinct points. Character orthogonality gives a unique relation, nonzero at every point.
* In each block compute the kernel of the columns $(1,e)^{\mathsf T}$. These are exactly the value and logarithmic first derivative equations. On this kernel each direction with coefficients $c_e$ has logarithmic Hessian, after removing its phase, equal to $\sum c_e ee^{\mathsf T}$.
* Test pairs of directions whose **centered** characters sum to the missing centered character. In converting either quadratic minor to ordinary derivatives, division by $xyzt$ removes one copy of the shift. Look for a nonzero polarized minor, then require $\gcd(\det(A+rB),r^k-1)=1$ for the two logarithmic Hessian matrices $A,B$. This sufficient test checks all possible phase ratios because $k$ is even. Verify the resulting sum directly.

The first hit occurs after $808$ weight lists, including $18$ with one missing character. It has $k=10$ and weights $((0,1),(0,1),(0,2),(1,2))$. Thus

$$
Z=\{(u,u,u^2,\epsilon u^2):u^{10}=\epsilon^2=1\}.
$$

The missing centered character is $(0,5)$ and the missing original one is $(1,1)$. In the affine frame choose $\ell=\epsilon/u$. The rank is $19$ on $20$ points. The vector space $W$ of equations with vanishing first jets on $Z$ has dimension $23$.

### A divisor that fails the earlier global nodality requirement

Homogenize the following separately in each factor to multidegree $(2,2,2,2)$.

$$
\begin{aligned}
P&=t^2(z+y^2-2xy)+x^2y^2z-y^2z^2,\\
Q&=(x-y)(t^2xyz^2-1),\\
F&=P+Q.
\end{aligned}
$$

Reduction modulo $(u^{10}-1,\epsilon^2-1)$ gives $F=dF=0$ and $\det J=400u^2$ on $Z$. In particular $\ell^2\det(J/2)=25$ at every marked point. In the reciprocal chart $w=1/z$ one has

$$
w^2F(x,y,1/w,t)\in(y,w,t)^2 .
$$

Thus the projective divisor is singular along the entire line $y=0,z=\infty,t=0$, disjoint from $Z$. This one equation fails the global test. We do not infer that the full system has no globally nodal member.

Apply the same test to the configuration and equation obtained by exchanging $y,z$. In the fixed affine frames the two columns of contracted values on $(U_1,U_2)$ form

$$
\begin{pmatrix}-160&-80\\-80&-160\end{pmatrix},
\qquad \det=19200 .
$$

Every element of the denominator scores zero by the evaluation relation. Consequently these symbols are a basis of the two-dimensional quotient and the two tests jointly detect every nonzero primitive class on this example, assuming the first-jet identification. The individual columns each test one direction.

For all $24$ coordinate permutations, compute $T$ of [the finiteness argument, §6](marked-circuits.md) by dividing the outer product of the score column by $25$. Exactly three answers occur, eight times each,

$$
256\begin{pmatrix}4&2\\2&1\end{pmatrix},\qquad
256\begin{pmatrix}1&2\\2&4\end{pmatrix},\qquad
256\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
$$

Thus this orbit contributes three distinct lines and rank two. It does not enumerate every circuit in this degree. The same matrices persist under arbitrary nonzero rescalings of the four coordinates if the equation and points are transported together. Indeed each minor acquires the inverse product of the four scale factors, and the Hessian determinant acquires its square.

## 2. An independent geometric check after discovery

The coordinates of the orbit suggest the compact graph $S$ given by $y=x,z=x^2$ with $t$ free. It is isomorphic to $\mathbf P^1\times\mathbf P^1$. Substitution on a basis proves that **every** $g\in W$ vanishes along $S$ and has normal derivatives

$$
g_y|_S=\lambda(1-x^6t^2)+r(x)(t^2-x^4),\qquad
g_z|_S=\mu(t^2-x^4),\qquad \deg r\le2 .
$$

Here $\lambda,\mu$ and the coefficients of $r$ are linear in $g$. For $F$ they are $1,1$ and zero respectively. For $\lambda\mu\ne0$ the two derivatives have common zero set exactly $Z$. They have bidegrees $(6,2)$ and $(4,2)$ on $S$, using the two graph equations as normal coordinates. At $x=\infty$ the second equation forces $t=\infty$ and at this corner the first is nonzero. At finite $x$ the second precludes $t=\infty$.

The tangential Hessian block is zero in coordinates adapted to the graph. The determinant of the mixed block is the Jacobian of the normal derivatives in $(x,t)$, equal on the points to $-20\lambda\mu x^9t=-20\lambda\mu\epsilon u$. The coordinate change has determinant of absolute value one. Thus on all of $W$

$$
\ell^2\det(J/2)=25\lambda^2\mu^2,\qquad
\sum_Z\ell(U_1,U_2)=(-160,-80)\lambda\mu .
$$

The second identity is independently verified on all $23\cdot24/2=276$ coefficients of the polarized quadratic forms. This checks the square prediction without assuming the relative integration argument.

With $c,d$ the two hyperplane classes of the graph, the restrictions of the $h_i$ are $(c,c,2c,d)$. Hence $\int_S a=0$ and $\int_S b=1$. The exchanged graph has the reverse pair. The two actual surfaces therefore detect the entire primitive space by intersection theory as well. This geometric check does not determine the normalization of the Dolbeault isomorphism.

## 3. Permutation grids on any even number of projective lines

Take $X=(\mathbf P^1)^{2p}$, $p\ge2$, with the equal polarization, $L=\mathcal O(m,\ldots,m)$ for $m\ge2$. The splitting argument of §1 still applies. Write the coordinates as $(x_1,\ldots,x_p,y_1,\ldots,y_p)$. Fix distinct nonzero complex numbers $\lambda_1,\ldots,\lambda_p$ and homogenize to the indicated multidegree

$$
s=\sum_{i=1}^p x_i f_i(y),\qquad
f_i(y)=\prod_{j=1}^p(y_j^m-\lambda_i).
$$

On $S=\{x_1=\cdots=x_p=0\}$ the singular points are exactly
$y_j^m=\lambda_{\pi(j)}$ for permutations $\pi$ of $1,\ldots,p$. Each label has to occur, so infinity is excluded. There are $p!m^p$ points. The mixed Hessian block has determinant

$$
\det(\partial_{y_j} f_i)
=C\,\operatorname{sgn}(\pi)\prod_j y_j^{m-1},\qquad
C=m^p\prod_i\prod_{l\ne i}(\lambda_l-\lambda_i)\ne0.
$$

All marked points are nodes. The mixed determinant again gives a symbol, since each factor differential occurs once. The equation may have singularities elsewhere.

**Why the grid is a single circuit.** Restriction of $B$ gives the full monomial box of degree at most $pm-2$ in each $y_j$. Split evaluation into characters for the independent $m$th roots in each coordinate and divide each row in a block by the corresponding nonzero monomial. In position $j$ the allowed powers of $\lambda_{\pi(j)}$ are $0,\ldots,p-1$ except for residue $m-1$, when only $0,\ldots,p-2$ occur. Call the latter positions short.

If a position is full, select its intended label by interpolation there. In every other position a polynomial of degree $p-2$ vanishing on all labels except the intended one and the already selected label isolates the intended value among the remaining choices. Products give every permutation delta function. If all positions are short, select any two positions and restrict each to their two intended labels by such polynomials. Restrict every other position to its intended label and one of the selected pair. Only two permutations survive, related by a transposition, and both values are nonzero. Any relation is therefore fixed up to scale by the connected transposition graph. An alternating relation exists, since alternating a monomial gives a determinant with two equal exponent columns. The rank loss in that block is exactly one.

Undoing the character factors gives the unique relation up to scale

$$
\ell(\pi,y)=\frac{\operatorname{sgn}(\pi)}{\prod_j y_j^{m-1}} .
$$

It gives score $p!m^p C\ne0$ on the mixed determinant. More concretely, as the choice of the $p$ fixed coordinates varies, the classes of the supports $S$ run over the square-free degree-$p$ basis of the cohomology ring. Their pairings separate the entire primitive subspace by Poincaré duality. In the proposed marked test the functionals also separate it. Indeed for any nonzero primitive class one of these coordinate supports pairs nontrivially. We can keep its marked points while varying the equation through that support.

For the last assertion one can avoid any argument using link boundaries. Add a general $g\in H^0(\mathcal I_S^2 L)$. The system of such additions is base-point-free off $S$, since a squared coordinate vanishing on $S$ suffices there. Bertini applied to the span with $s$ gives a globally nodal member with the same marked set and normal derivatives. On this member the [global nodal criterion](jet-interpolation.md) and the one-dimensional cokernel show that a nonzero pairing with $S$ gives a nonzero score. The polynomial identity in the [marked test](marked-circuits.md) then gives the same nonvanishing for the original equation.

## 4. A proper rational subspace inside the complex primitive space

The same point search can also be tested where purely complex detection of every direction must fail. Take smooth projective elliptic curves and the product

$$
E_1:\ v^2=x^3-2x,\qquad E_2:\ w^2=y^3-3,\qquad
X'=E_1\times E_2\times\mathbf P^1_z\times\mathbf P^1_t .
$$

Pull both fourfold configurations of §1 and their equations back along $(x,y,z,t)$, a finite map of degree four. Take $L'$ to be the pullback of $\mathcal O(2,2,2,2)$. It is very ample, of degrees $(4,4,2,2)$. Use $H'=L'$ at exponent one. All required vanishings hold by the exterior filtration and Künneth, since the elliptic factors have trivial cotangent and positive twists, and the rational factors have degrees at least zero after twisting. The proof uses the stated vanishings and first-jet surjectivity, and needs no third-jet separation here.

Both $x,y$ are tenth roots of unity at the marked points of either configuration. Neither branch polynomial vanishes there. Thus the pullback has $80$ distinct marked nodes with identical local Hessians in the unramified charts. To verify the circuit anew, split evaluation of $K_{X'}(L')^2$ by the two deck involutions. In the local volume frame $dx\wedge dy\wedge dz\wedge dt$, the four blocks consist of monomials with exponent bounds

$$
(2+2i,2+2j,2,2)\quad\text{times}\quad v^{-i} w^{-j},\qquad i,j\in\{0,1\}.
$$

Indeed $dx/v$ is regular and nowhere zero, while $dx$ has pole order three at infinity and $x$ pole order two. The twist on $E_1$ allows pole order eight. The same calculation applies on $E_2$. Counting dimensions gives all sections.

The invariant block has rank $19$. Each other block has rank $20$ on the base orbit after removing its nonzero row factors. For example, increasing the bound in $x$ includes the old evaluation hyperplane and its product by $x$. They are distinct since a relation with every entry nonzero cannot be an eigenvector of multiplication by a nonconstant coordinate. The same works for $y$. The four blocks are independent by the characters on each four-point fiber, giving total rank $79$. The unique relation repeats the old coefficients on all four lifts. The two mixed minors make sense globally on the product of curves and in the unramified coordinates have the old values. The score columns are therefore multiplied by four, with determinant $16\cdot19200\ne0$.

Here the complex primitive $(2,2)$ space has dimension **four**, while the rational primitive Hodge space has dimension **two**. Indeed $h^{2,2}=6+4=10$ and $h^{1,1}=4+2=6$ by Künneth. The extra terms come from $H^1(E_1)\otimes H^1(E_2)$, with no rational $(1,1)$ classes. Such a class would give a nonzero Hodge morphism between the two first cohomologies by polarization, necessarily an isomorphism by their dimension and Hodge types. But their rational Hodge endomorphism algebras are respectively $\mathbf Q(i)$ and $\mathbf Q(\sqrt{-3})$. The automorphisms $(x,v)\mapsto(-x,iv)$ and $(y,w)\mapsto(\zeta_3 y,w)$ supply these fields by their actions on the holomorphic forms. The endomorphism dimension is at most two since over $\mathbf C$ the two Hodge lines must be preserved. Subtracting the rational Lefschetz part thus gives $6-4=2$.

Subject to the marked-node argument, the two independent rows reach exactly this rational rank. Their common kernel on the complex quotient has dimension two. This tests the distinction between rational and complex rank on a variety with known algebraic Hodge classes. The construction was guided by the finite covering and gives no general existence argument.

## 5. A negative control and reproducibility

On $\mathbf P^2\times\mathbf P^2$ take $L=\mathcal O(m,m)$ with $m\ge2$. There is a rational primitive direction $h_1^2-h_1h_2+h_2^2$. Any $2m-1$ distinct points on a line in the first factor at a fixed point in the second form a circuit for $M=\mathcal O(2m-3,2m-3)$. Yet every common first-jet zero equation vanishes twice along that entire line. Its restriction has more zeros than its degree and the normal derivatives lie in $\mathcal O(m-1)\oplus\mathcal O(m)^{\oplus2}$ there, with more common zeros than their degrees. The Hessian has the tangent direction in its kernel. Thus minimal dependence by itself does not solve the inverse problem even on a rational example.

Run `python3 -B checks/marked_circuits.py` from the repository root with SymPy. The script discovers the fourfold example, checks the normal derivatives, both score computations and the singular line, checks the two elliptic pullbacks by deck characters, and checks permutation block ranks with labels $1,\ldots,p$ for $(p,m)=(2,2),(3,3),(4,2)$. These three grids have $8,162,384$ points respectively. The checker uses symmetry to compute the ranks on permutations. The all-dimensional proof and geometric implications require separate review.
