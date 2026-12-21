# Which combinations of the nodal orbit can move?

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** [Exact tests](../checks/moving_class.py) · [General existence problem](detection-in-families.md) · [Endpoint calculation](jet-tests.md) · [Three-parameter family](../papers/three-parameters.md)

## 1. Claim and scope

In this note $c$ means the transported class called $c_1$ in [Supplement W](../papers/three-parameters.md), evaluated on the coefficient-ten Dwork sextic. It differs from the invariant generator denoted by $A$ in the [degree-54 calculation](half-surface.md). Its projection to that line is nonzero. We use $A$ below only for a tangent polynomial, following [Supplement V](../papers/hodge-germ.md).

Use the marked family of W in its transverse slice. Take the unaveraged primitive class $\gamma$ from the 432-node quadric, and the space $V$ spanned over $\mathbf C$ by its translates under coordinate permutations and product-one diagonal sixth roots. The group is used on the central fiber. Parallel transport in a small simply connected neighborhood identifies the local cohomology groups.

**Proposed conclusion.** The space $V$ has dimension 136. The only vectors of $V$ that remain of type $(2,2)$ throughout the three-parameter germ are the multiples of $c$. The same uniqueness holds already on the curve
$$
 (h,b,w)=(1+t,t,0).
$$
For each of the 180 individual pairing and phase choices, its Hodge locus meets the marked three-dimensional germ in a reduced isolated point at the center. In particular transporting the known individual surfaces as separate algebraic summands cannot give a family along this curve. A flat combination may remain Hodge while all its constituents lose type.

The result uses the [period table and the identification of $c$ at the center](jet-tests.md#5-recovering-a-previously-transported-class-at-the-endpoint) and the [flat Hodge germ of W](../papers/three-parameters.md). The upper bound from derivatives is a computation on specified moments. Existence of the surviving flat Hodge line to all orders uses W. Existence of an algebraic representative over the germ is still open here. There is no upper bound asserted for all Hodge classes of the fibers.

## 2. First derivatives and the individual classes

Divide the variables into $(x_0,x_1,x_2)$ and $(y_0,y_1,y_2)$. Put $s_x=\sum x_i^3$, $p_x=x_0x_1x_2$, similarly $s_y,p_y$, and $M=p_xp_y$. Let $U$ be the sum of products $X_i^3 X_j^3$ over distinct unordered pairs in the same triple. In $F=\sum X_i^6-G$ the derivatives of $G$ at the central point are $-2T,A,B'$ with
$$
 T=U-6M,\qquad A=p_y(3s_x+s_y)-6p_x^2,\qquad
 B'=p_x(3s_y+s_x)-6p_y^2 .
$$
Use $W_r(P)=r!\operatorname{Res}(P\Omega/F^{r+1})$ for degree $6r$ numerators. Write $L(P)$ for pairing with $W_2(P)$, using a fixed nonzero normalization. For a degree-six monomial $R$, differentiating the pairing with $W_1(R)$ in a direction $\dot G$ gives $L(R\dot G)$. All such pairings with $W_1$ must vanish along a Hodge deformation. The 426 monomials with exponents at most four give the slice tests, as in V.

For a matching of the six coordinates, put the pairs consecutively. Normalize the full moment of $\gamma$ to $L(M^2)=1$. For a phase $(a,b,-a-b)$ multiply the moment at exponent $e$ by
$$
 \zeta_6^{a e_2 + b e_4 +(-a-b)e_6}
$$
using one-based indices in paired order. Inverting phases just reorders the tests. The permutation sign is absorbed into normalization. Inverse pair scalings do not change these moments. Common addition of two leaves them fixed as well, since the nonzero moments have equal residues modulo six within each pair and the total degree is twelve. As in [the twelve phase calculation](surface-pairings.md#3-five-projected-planes-and-sixty-length-pairs), $a=0,1$ and $0\le b<6$ suffice. There are 15 matchings.

The same three rows work for all 180 choices. Use
$$
 R_1=y_1^3y_2^3,\quad R_2=y_0y_1y_2^4,\quad R_3=p_y^2.
$$
With columns $T,A,B'$, all determinants of $(L(R_i K_j))_{i,j=1}^3$ are nonzero. The [checker](../checks/moving_class.py) reduces modulo $z^2-z+1$ over the rationals. It finds 13 different rational determinant values, minimum absolute value $440/27$. The derivative in the $h$ direction scales the first column by $-2$. The analytic inverse function theorem on the smooth marked germ now proves the individual assertion.

## 3. Character columns and first-order cancellation

Label a monomial of exponent $e$ by $\chi(e)=(e_i-e_0\bmod6)_i$, now using zero-based indices. This is the diagonal character modulo common translation. Replacing all characters by their inverses changes no ranks. For a fixed label, the criterion that residues agree within matched pairs is independent of the representative exponent. On a compatible matching, the normalized moment is independent of how equal residues were paired. The checker verifies this on every degree-twelve monomial using the [Jacobian reduction](../checks/hodge_inverse.py).

Let $L_\chi$ be that moment restricted to label $\chi$ and zero elsewhere. For each matching its moment is the sum of the compatible columns. Finite Fourier projection recovers each such column from the translates of this matching. Distinct supported columns are independent because they have disjoint support and each is nonzero on the bounded basis of degree twelve. These evaluations determine a primitive $(2,2)$ class by the middle residue pairing. This identifies the columns with a basis of $V$. Exactly 211 of the 1751 bounded monomials contribute, in the groups below. The strings describe representatives modulo permutation and common shift.

| Representative | Columns | Role |
| --- | ---: | --- |
| $000000$ | 1 | invariant |
| $000033$ | 15 | choice of an exceptional pair |
| $001122$ | 90 | three consecutive residues, each twice |
| $002244$ | 30 | three even residues, each twice |

For $c$ the normalized coefficients are 1 at the invariant column, 1 for pairs within a triple and $-1/3$ for pairs between the triples, and zero otherwise. The checker also compares all 1751 values to the input of [Supplement R](../papers/horizontal.md).

Form the $426$-row matrices $D_K=(L_\chi(R K))_{R,\chi}$. Exact rational elimination gives

| Columns | $D_T$ | $D_A$ | $D_{B'}$ | vertical stack |
| --- | ---: | ---: | ---: | ---: |
| first 106 | 105 | 97 | 97 | 105 |
| all 136 | 105 | 115 | 115 | 123 |

The joint kernel is the line of $c$ and the twelve individual $002244$ columns whose residues are all distinct within **each** triple. Indeed those columns vanish separately, $c$ is killed and the dimensions agree. On the mixed curve $-2D_T+D_A$ alone has rank 123, so it has exactly the same kernel. The pure $h$ direction alone has a larger kernel of dimension 31. One cannot infer uniqueness on the original $b=w=0$ curve from this argument.

## 4. A second-order separation on one curve

For $h=1+t,b=t,w=0$, dots now denote ordinary derivatives at zero. With the chosen factorial normalization the second derivative of the period against $W_1(R)$ pairs the flat class with
$$
 W_3(R\dot G^2)+W_2(R\ddot G).
$$
Here $\dot G=-2T+A$ and
$$
 \ddot G=-2U+2s_y p_y-2s_x p_x-6p_y^2-12p_x^2+6M .
$$
The code differentiates the defining family itself.

For each of the twelve remaining characters $\chi$, represented with first residue zero, use the test monomial of exponent vector $\chi\bmod3$. It has degree six. To compute the first term let $L_{3,\chi}(e)$ be the functional on $W_3(X^e)$ for the same class as $L_\chi$. Nonmatching labels give zero by symmetry. For a matching label with $e_i\ge5$, reduction using $\partial_i F=6X_i^5-10M/X_i$ gives
$$
 L_{3,\chi}(e)=\tfrac53 L_{3,\chi}(e+\mathbf1-6\mathbf e_i)
 +\tfrac{e_i-5}{6}L_\chi(e-6\mathbf e_i).
$$
At $e_i=5$ omit the second term. The factor $1/6$ in the derivative term uses the factorial normalization. The character is preserved. No exponent vector of degree eighteen with this character can be bounded by four. Indeed the only common shifts with all residues at most four permute $0,2,4$, whose repeated sum is twelve. The recurrence must therefore cycle in a finite set. A cycle of length $k$ has multiplier $(5/3)^k\ne1$, determining its value uniquely. The checker repeats the computation with opposite choices of the reducible index.

Let $B$ be the resulting matrix of twelve second derivatives on the twelve extra columns. The only nonzero entries of $288B$ are $-140,-63,196$, each occurring twelve times, and
$$
 \det(288B)=7^{16}\,271^4\ne0 .
$$
The second derivative on $c$ vanishes by W. The first-order kernel description now proves that precisely its line survives among the original 136 columns. This is a linear test on the flat cohomology classes. The second derivatives impose no direct construction of a family of cycles.

## 5. A positive construction target with seven obstruction dimensions

Here is a sufficient next test tailored to this germ. Let $K$ be the semidirect product of the diagonal cube roots with product one in each triple modulo common scalars, and the subgroup of $S_3\times S_3$ of even total permutation sign. Its order is $27\cdot18=486$. The group fixes the family and $c$. The ten-dimensional fixed slice of V also works for $K$. Within each triple, exponents in $\{0,\ldots,4\}$ congruent modulo three include two equal entries. The stabilizer thus contains an odd permutation, so passing to even total permutations does not split the monomial orbits. The ten orbit sums have period matrix of rank seven, verified again in the checker. The three tangent directions above span its kernel.

**Conditional criterion.** Suppose a $K$-equivariant vector bundle $E$ on the central fourfold satisfies
$$
 \operatorname{ch}_2(E)=a\eta^2+\lambda c,\quad
 a,\lambda\in\mathbf Q,\quad \lambda\ne0,\qquad
 \dim H^2(X,\mathcal E nd(E))^K=7 ,
$$
where $\eta$ is the hyperplane class. Then $c$ has algebraic representatives with rational coefficients throughout a neighborhood in the marked three-parameter germ.

**Argument.** Use seven complementary coefficients in this fixed slice and three free coordinates projecting isomorphically on the tangent kernel. By [Buchweitz and Flenner, Corollary 4.3](https://arxiv.org/pdf/math/9912245#page=29) the image of the obstruction to deforming $E$ in a base direction under the first semiregularity component equals contraction of the direction with $\operatorname{ch}_2(E)$, up to sign. The ambient term contributes zero. The seven complementary directions consequently have independent obstructions, which are invariant and form a basis under the dimension hypothesis.

Prescribe the three free coordinates as formal variables. As in [the two-direction argument of AF, §3](../papers/equivariant-bundle.md#3-formal-equivariant-deformation-with-two-adjustable-coefficients), lift the bundle and the remaining coefficients inductively modulo powers of the maximal ideal. In each small step the obstruction lies in this invariant space tensored with the new homogeneous terms. Averaging over the finite group is exact. Changing the seven coefficient lifts changes the obstruction by the first-order map tensored with those terms, so it can be canceled at every order.

A large fixed twist of the central bundle has vanishing higher cohomology and is generated by finitely many sections. Lift the sections successively using $H^1=0$ and use Nakayama for generation. This gives a formal point over three variables in the relative Quot scheme, with the three prescribed free coordinates. Work in an affine chart about the central quotient. By [analytic Artin approximation, Theorem 2.1 in Rond](https://arxiv.org/pdf/1506.04717#page=15) there is a convergent solution of its finite equations agreeing through degree one. Include the equalities prescribing the free coordinates in those equations. Equivariance is no longer needed. Local freeness persists near the central fiber by flatness, openness and properness of the family. Untwisting gives a family of bundles. Their Chern characters are flat and of Hodge type, so the resulting graph lies in the marked Hodge germ. Its rank is three there. The smooth germ description in W gives the conclusion.

The missing object is the bundle with these simultaneous properties. A direct sum retaining an obstructed translate as a summand cannot work. Additivity of the Atiyah class makes the summand obstruction a diagonal block of the full obstruction. In particular a summand with nonzero primitive second Chern character proportional to one of the individual translates fails along the mixed tangent by §2. One future test is a non-split extension with the correct total character, followed by a computation of invariant endomorphism cohomology. An extension need not meet that dimension bound. No such example is asserted.

## 6. Reproduction

Run `python3 -B checks/moving_class.py` for the moments, minors, ranks and second derivatives. Run `python3 -B checks/replay.py --family` for the separate check of the polynomial identities used in W, with the dependencies in the [repository instructions](../README.md). Neither calculation verifies the geometric comparison arguments or constructs the bundle in §5.
