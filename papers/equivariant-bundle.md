# Supplement AF. A two-dimensional obstruction-space criterion

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** This is a sufficient criterion for a new construction. No bundle satisfying all of it is known here. The example in §5 meets the class requirement but fails the dimension requirement.

## 1. Statement

Use the split fourfold $X_*$, the hyperplane class $h$, the curve $F_u=0$ of [R](horizontal.md) and the transported primitive class $c_u$ normalized in [S](split-transport.md). Thus $c_*=[\widetilde Z]-(405/6)h^2$ at $u_*=3i$. Write $D^+$ for the even permutations in the group preserving the partition into two triples, allowing their exchange. Let $K=H_3\rtimes D^+$ with $H_3$ the product-one diagonal cube roots modulo scalars. The group has order $81\cdot36$ and acts over the curve, fixing $c_u$ by R and S.

**Criterion.** Suppose a $K$-equivariant vector bundle $E$ on $X_*$ satisfies
$$
\operatorname{ch}_2(E)=a h^2+\lambda c_*,\qquad a,\lambda\in\mathbf Q,\quad \lambda\ne0,\qquad
\dim H^2(X_*,\mathcal E nd(E))^K=2. \tag{1}
$$
Then $c_1$ (the transported class at $u=1$) is algebraic over $\mathbf C$ with rational coefficients. In particular its nonzero primitive sixth-root invariant projection at coefficient ten is algebraic. Here $c_1$ is a parameter label, unrelated to the first Chern class.

The idea of using only invariant obstructions comes from [Perry, §1 and Theorem 6.3](https://arxiv.org/pdf/2604.00511#page=25). Applying that theorem to an invariant category would also require its hypotheses on geometric origin and a lifted equivariant topological class, as stressed in Remark 6.4. Below we give a direct argument for ordinary vector bundles, using two transverse parameters and the projective Quot scheme.

## 2. Two transverse parameters

Let $U$ sum the products $X_i^3 X_j^3$ within blocks, $W$ those across blocks, and $M=\prod X_i$. Consider the smooth-fiber open set $B$ of the affine three-space
$$
F_*+sU+bW+dM,\qquad F_*=R(x)+R(y).
$$
All three coefficients are $K$-invariant directions. The original curve is
$$
(s,b,d)=(u^2+9,0,-u^3-9u). \tag{2}
$$
Its tangent is $(6i,0,18)$ at the split point. In the degree-six Jacobian basis the 16 cube-root fixed monomials form three $D^+$ orbits of sizes $6,9,1$. Their sums are exactly $U,W,M$.

For a polynomial $P$ of degree six take the period against the pole-two residue of $P$ of the local flat extension of $c_*$. Its derivative in a direction $Q$ is, up to common normalization, the functional of S on $PQ$. In the order $(U,W,M)$ the [calculation](../checks/bundle_test.py) gives
$$
\begin{pmatrix}
-9i&54&-3\\
54&-648i&-18i\\
-3&-18i&i
\end{pmatrix}.
$$
The rank is two, the last two rows and columns have determinant 972, and the tangent of (2) is in the kernel. This uses all the required degree-twelve reductions at the split point, via [the Jacobian relations](../checks/split_preflight.py). By the implicit function theorem the two periods for $W,M$ cut out a smooth analytic curve there. By S they vanish along (2). Since $ds/du\ne0$, their common zero germ is exactly (2).

## 3. Formal equivariant deformation with two adjustable coefficients

The obstruction to extending a bundle $E$ to a first-order deformation with Kodaira–Spencer class $\xi$ is contraction of the Atiyah class with $\xi$, up to sign. It lies in $H^2(\mathcal E nd(E))$. Its image by the degree-one component of the semiregularity map is, up to sign, $\xi\mathbin{\lrcorner}\operatorname{ch}_2(E)$ in $H^3(\Omega^1)$. See [Buchweitz and Flenner, Corollary 4.3](https://arxiv.org/pdf/math/9912245#page=29) and [the explicit diagram (12)](https://arxiv.org/pdf/2512.04114#page=7). Equivalently this follows by tracing the square of the Atiyah class and using the contraction rule. The ambient class remains Hodge in every direction. By §2 and infinitesimal variation of the residue pairing, the obstruction classes from varying $b,d$ are therefore linearly independent. They are $K$-invariant by functoriality. The dimension in (1) is the smallest possible and makes these two classes a basis.

Here are details on using that basis at every order. Prescribe $s=t$ and work over $\mathbf C[t]/(t^{r+1})$ inductively, starting with $r=0$. Lift $b(t),d(t)$ tentatively to order $r+1$. The obstruction to lifting the current equivariant bundle across this small extension lies in
$$
H^2(\mathcal E nd(E))^K\otimes (t^{r+1})/(t^{r+2}).
$$
Indeed in a group-stable affine cover use local frames, including their translates, and lift transition matrices and the group identifications. The failure of the cocycle, compatibility and group laws is a total degree-two cocycle in the group and Čech complexes of the square-zero endomorphism ideal. Modifying the lifts by a degree-one cochain changes it by a coboundary. Vanishing suffices by gluing the corrected matrices. Higher group cohomology on complex vector spaces vanishes by averaging, giving the displayed obstruction space. One may refine to affine opens trivializing the central bundle. Frames lift over their nilpotent thickenings since the opens are affine.

Changing the tentative coefficients by $(\beta,\delta)t^{r+1}$ changes this obstruction by the first-order obstruction for $\beta W+\delta M$ times $t^{r+1}$, with a consistent choice of sign. In local trivializations of the smooth family the two base lifts differ by derivations times $t^{r+1}$ on overlaps. Acting on transition matrices gives the contraction of this difference of Kodaira–Spencer classes with their logarithmic differentials. Only the central transition matrices contribute since $t\cdot t^{r+1}=0$ at the new order. This also proves the difference formula after forgetting equivariance, which is injective on the invariant obstruction space above. We can thus cancel the obstruction and choose an equivariant lift. This constructs a formal family with the prescribed nonconstant first coordinate. We never assume the full formal path is (2) in this step.

## 4. From the formal path to the endpoint

Choose $m$ large enough that $E(m)$ is generated by global sections with higher cohomology zero. By the small-extension exact sequences a generating list lifts compatibly at all orders, and still generates by Nakayama. The quotients of $\mathcal O(-m)^N$ give a formal arc of the ordinary relative Quot scheme over $B$ with the Hilbert polynomial of $E$. Use [Grothendieck's projectivity theorem, Nitsure Theorem 5.1](https://arxiv.org/pdf/math/0504590#page=23). A compatible arc gives a map from $\operatorname{Spec}\mathbf C[[t]]$ into an affine neighborhood of the central quotient by taking inverse limits of its coordinate functions. Its image in $B$ is nonconstant.

Take an irreducible reduced component containing the arc. Near the central quotient the universal quotient is a vector bundle on the family by flatness, the criterion for local freeness and properness of the fibers. Its second Chern character is locally constant in the pulled-back cohomology system. For example, on a small contractible neighborhood in $B$ trivialize the smooth proper family differentiably and use homotopy invariance along paths in a connected analytic neighborhood on the component. Hence the local image of the component satisfies the two period equations of §2. It lies on (2).

The algebraic curve in $B$ is the closed locus $b=0$, $d^2=s^2(s-9)$, with its smooth-fiber condition. The local inclusion implies global containment in that locus on the irreducible component by Zariski density of a nonempty analytic open set. Projectivity makes the image closed and the arc makes it positive-dimensional. Hence the image is the curve. There is a node at $s=b=d=0$ with two preimages $u=\pm3i$ in the normalization. The arc has $s=t$, so $u=-d(t)/t$ lies in $\mathbf C[[t]]$. Its value at zero is $3i$ because the first-order lift has tangent on the period branch in §2, giving $d'(0)=-3i$. Base change the component to the normalization and take an irreducible reduced component containing this lifted arc. It is proper over the parameter open set and dominates it by the nonconstant $s$. This selects the correct point over the node.

Along this branch the universal flat quotient has fiberwise Chern character given by transport of the central one. To justify this even at a boundary point, join the relevant points through a chain of algebraic curves on the irreducible base, using their normalizations. Over each smooth curve the total family is smooth and the pulled-back flat sheaf is perfect. Its Chern character restricts to the ordinary Chern characters on the fibers by flatness. This gives parallel transport along the chain. Equivalently one can pass to a resolution of the irreducible base and use the same argument there. By R and S the prescribed class $a h^2+\lambda c_u$ is single-valued on the parameter open set containing $3i$ and $1$. Thus a quotient over $1$ yields that algebraic class, proving the criterion.

## 5. A test object and why its direct sum fails

For a plane $\Pi$ in the cycle $\Gamma$ of [AB](split-minimum.md) use the kernel
$$
0\longrightarrow B_\Pi \longrightarrow
H^0(\mathcal I_\Pi(1))\otimes\mathcal O_{X_*}(-1)
\longrightarrow\mathcal I_\Pi\longrightarrow0.
$$
This is a rank-two vector bundle. The three linear plane equations generate the ideal and a smooth codimension-two embedding has an ideal of projective dimension one locally along the plane. Its second Chern character is $3h^2/2+[\Pi]$. Form the direct sum over the 135 planes and then over every group translate with repetitions, using the permutation linearization of the induced sum. This is equivariant, and its primitive second Chern character is $|K|c_*/3$.

But the obstruction along the tangent of (2) is nonzero on each plane summand by [AB, §6](split-minimum.md) and the Atiyah-class test. The obstruction for a direct sum has these diagonal blocks. It cannot be canceled by off-diagonal choices at first order. The resulting invariant obstruction maps to zero under the Chern-character contraction on the full sum since its total class stays Hodge. It is therefore independent of the two transverse obstructions. This explicit example has invariant obstruction dimension at least three. Tensoring the entire sum with a hyperplane twist does not help since the hyperplane bundle already extends.

A useful next test is a nonsplit extension or a complex with a proven bundle realization and the same primitive character up to sign and scale. Additivity of the Chern character controls the class for an extension. One must still verify the equivariant structure and compute the invariant endomorphism cohomology. The rank-two period calculation alone supplies neither an extension nor the dimension in (1).

## 6. Why extensions on the shortest plane sums still fail

Use the seven positive types in the order of AB and AC, numbering them $0,\ldots,6$. Adding seven gives the negative type. The [checker](../checks/bundle_test.py) confirms that there are no line contacts between the first three positive types and the last four positive types. This matters even if one allows arbitrary extension classes between the bundles of §5.

Indeed for two planes $P,Q$ we have
$$
\operatorname{Ext}^1(B_P,B_Q)\simeq
\operatorname{Ext}^1(\mathcal I_P,\mathcal I_Q)\simeq
\operatorname{Ext}^1(\mathcal O_P,\mathcal O_Q).
$$
For the first isomorphism apply the two exact sequences defining the bundles in §5. We have $H^1(B_Q(1))=H^2(B_Q(1))=0$ from generation by the three equations and restriction to the plane. Also $\operatorname{Ext}^j(\mathcal I_P,\mathcal O(-1))=0$ for $j=1,2$ by Serre duality and $H^{4-j}(\mathcal I_P(1))=0$. Passing through $\operatorname{Ext}^2(\mathcal I_P,B_Q)$ gives the assertion. For the second isomorphism use the two structure-sheaf sequences through $\operatorname{Ext}^2(\mathcal O_P,\mathcal I_Q)$. Here $H^1(\mathcal I_Q)=H^2(\mathcal I_Q)=0$ and $\operatorname{Ext}^j(\mathcal O_P,\mathcal O)=0$ for $j=1,2$ by duality. In these computations $\mathcal O=\mathcal O_{X_*}$ and we use the intermediate cohomology vanishing of the hypersurface line bundles.

For disjoint planes the last group vanishes by support. For planes meeting only at a point the intersection is transverse in the smooth fourfold. The two local equations of one plane restrict to a regular sequence on the other, so the sheaf Ext groups in degrees zero and one vanish by the Koszul complex. This proves the claimed vanishing across the two blocks in both directions. The long exact sequences propagate that vanishing to objects filtered by the respective blocks. Induction on the filtration then splits any iterated extension of the positive types into the two blocks.

Suppose the averaged primitive sum of the plane terms is $n\sum_{j=0}^4 e_j$, $n>0$, with only positive types. This includes the shortest positive representations from AB. Let $a,b$ count types 5 and 6. The multiplicities of types $0,1,2$ are $n-a-b,n-a,n-b$. At least one of types 1 and 2 occurs. In the first block use the $P=U$ period derivative of [AD, §6](split-catalog.md). For every monomial plane $U$ restricts to zero. The values for the two other types, after dividing out the common factor as in S, are conjugate under $\sqrt3\mapsto-\sqrt3$ fixing $i$, since their seeds in S are conjugate. They are constant on the respective $H_3$ orbits. Both reduce to 2 at the chosen place over 5, so their sum is nonzero. A nonzero nonnegative integral combination of these two numbers cannot vanish. Indeed applying the involution to any proposed relation and adding proves this immediately.

Thus the first block has a nonzero first-order obstruction along (2). Any bundle with these filtration factors fails (1) if it has the required equivariance and total class. This is a restriction on these particular filtrations. A certificate using an unrelated bundle remains possible.

## 7. A connected input which avoids the splitting argument

Take all 81 planes of each of the following six types, using the indicated multiplicities.

| Type | Averaged primitive vector per plane | Multiplicity |
| ---: | --- | ---: |
| 2 | $e_2$ | 1 |
| 3 | $e_3$ | 2 |
| 4 | $e_4$ | 1 |
| 5 | $e_0+e_1-e_3$ | 1 |
| 6 | $e_0+e_2-e_4$ | 1 |
| 13 | $-e_0-e_2+e_4$ | 1 |

The sum is $H_3$-invariant, so the averaged class is its actual primitive class. The table gives $81\sum_{j=0}^4e_j=c_*$. Each odd permutation generator exchanges each type with its negative, checked on all graphs. Thus these sets are stable under $K$. With multiplicities this gives 567 terms on 486 distinct planes. The graph joining planes meeting in a line is connected. The unordered type pairs $(2,13),(3,4),(3,5),(4,6),(6,13)$ contribute $486,486,486,486,729$ edges respectively, before multiplicities.

The bundle factors of §5 therefore have the right total primitive Chern character. The group acts on their sum by functoriality of the plane evaluation sequences, with the scalar actions on the linear sections and on $\mathcal O(-1)$ canceling. The total rank is 1134. The direct sum still fails §5. Connectivity removes the particular reason for splitting in §6. It gives no guarantee of an invariant nonsplit extension, compatibility of several extensions or the required obstruction-space dimension. The follow-up [AG](extension-bounds.md) finds a nonsplit extension after changing multiplicities and proves an obstruction bound for all equivariant filtrations on these six types.

Run `python3 -B checks/bundle_test.py`. This checks the orbit and period matrices, the separation, seed values, class arithmetic and connectivity. It does not construct an extension or verify the general deformation argument in a proof assistant.
