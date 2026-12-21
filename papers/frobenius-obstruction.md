# Supplement G. Two Frobenius operators constrain every algebraic correspondence on the invariant summand

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** This note addresses the single smooth fourfold $X=X_{5/3}$ with equation $\sum x_i^6=10\prod x_i$. It eliminates the proposed skew test on this fiber and gives a replacement criterion for rationality. The argument does not assume the Hodge conjecture, the Tate conjecture, a global automorphy identification or an algebraic volume tensor.

## 1. Statement

Let $V=H^4_{\rm prim}(X,\mathbf Q)^G(2)$, where $G$ consists of the product-one diagonal sixth roots modulo scalars. The twist gives Hodge types $(j,-j)$ with $-2\le j\le2$, each once. Denote the intersection form by $q$ and the rational algebraic projector in [Supplement C](invariant-test.md) by $P$. The group average is Galois invariant. Write $\mathcal B$ for the image on $V$ of all $PCP$, where $C$ ranges over rational linear combinations of codimension-four algebraic correspondences on $X_{\mathbf C}\times X_{\mathbf C}$. We consider their cohomological actions.

**Proposition.** Either $\mathcal B=\mathbf Q I$ or $\mathcal B\simeq\mathbf Q\times\mathbf Q$ acting by scalars on orthogonal summands of dimensions one and four. In the second case the line is of type $(0,0)$. Every element is selfadjoint. In particular

$$
P(C-{}^t C)P=0\quad\text{on }V,\qquad \mathcal D(C)=0
$$

for every algebraic correspondence, even one defined only on this special fiber. Thus the sufficient criterion of Supplement C cannot succeed at coefficient 10. The argument for the Fermat positive control is unaffected.

## 2. Obtaining the traces directly from a finite quotient

We give details to separate the computation from any conjectural identification of a hypergeometric motive. The good primes used below are 17 and 31. They do not divide $6(10^6-6^6)$. Smoothness follows from the partial derivatives. Use $\ell=41$ for cohomology and geometric Frobenius $F_p$. For the point counts only, work before the Tate twist.

Use the finite map over the finite field

$$
X\longrightarrow Y,\qquad [x_i]\longmapsto [y_0:\ldots:y_5:z]
=[x_0^6:\ldots:x_5^6:\textstyle\prod_i x_i],
\qquad \sum_i y_i=10z,\quad\prod_i y_i=z^6.
$$

It is proper with finite geometric fibers. Every geometric point of $Y$ lifts by choosing sixth roots. When $z\ne0$, one choice can be adjusted to achieve the prescribed product. When $z=0$, a zero coordinate permits adjustment of the product of multipliers without changing the lift. The geometric fibers are precisely the $G$-orbits, also on the boundary.

By proper base change the higher direct images of the constant sheaf vanish and the invariant part of the degree-zero direct image is constant, as is seen on geometric stalks. Averaging is exact over $\mathbf Q_{41}$. Thus $H^*(Y_{\overline{\mathbf F}_p},\mathbf Q_{41})$ identifies with the $G$-invariants on $X$, compatibly with Frobenius even when it permutes the elements of $G$. No smoothness of $Y$ is required. Apply the [Grothendieck trace formula](https://stacks.math.columbia.edu/download/trace.pdf) to $Y$. By weak Lefschetz and duality on $X$, the ambient classes contribute $1+Q+Q^2+Q^3+Q^4$ over $\mathbf F_Q$, $Q=p^r$.

On $z=1$ let $N_Q$ count the ordered six-tuples with sum 10 and product 1. On $z=0$ the count by inclusion-exclusion in the hyperplane $\sum y_i=0$ is

$$
\sum_{i=1}^{5}(-1)^{i+1}\binom6i\frac{Q^{5-i}-1}{Q-1}.
$$

Subtracting the ambient contribution proves

$$
\operatorname{tr}(F_p^r\mid V_{\ell}(-2))=
N_Q-(Q^4-5Q^3+10Q^2-10Q+5).
$$

Here $V_\ell$ is the twisted realization. [The independent counter](../checks/frobenius_obstruction.py) groups triples by sum and product, using multiplication in the prime field and a quadratic polynomial basis for its degree-two extension. No choice of a hypergeometric parameter enters this calculation. The results agree with the [earlier table](../archive/continuation/notes/Galois-Abstieg-der-algebraischen-Richtung.md).

| $p$ | $N_p$ | $N_{p^2}$ | $A=\operatorname{tr}F_p$ | $B=\operatorname{tr}F_p^2$ |
| ---: | ---: | ---: | ---: | ---: |
| 17 | 61835 | 6856121715 | 154 | 219794 |
| 31 | 784508 | 848464471878 | 637 | 1727237 |

## 3. Two local splitting types, unchanged by passage to powers

Let $s=p^2$. The eigenvalues after dividing by $s$ are reciprocal in pairs by Poincaré duality and have complex absolute value one by the Weil conjectures on the smooth projective $X$. The determinant of the normalized operator is a sign. If it were negative, remove one eigenvalue $-1$ and write the remaining normalized polynomial as $x^4-u x^3+v x^2-u x+1$. Then $u=A/s+1$ and $2v=1+u^2-B/s^2$. The full normalized characteristic polynomial at 1 would equal

$$
2(2-2u+v)=\frac{s^2+(A-s)^2-B}{s^2}<0,
$$

with numerators $-118048$ and $-698740$. This is impossible by conjugate pairing on the unit circle. Hence the determinant is positive. Remove one eigenvalue $s$ before twisting. With $a=A-s$, the untwisted characteristic polynomial is $(x-s)f_p(x)$, with

$$
f_p=x^4-a x^3+\frac{s^2+a^2-B}{2}x^2-a s^2x+s^4.
$$

| $p$ | $f_p$ | Factorization modulo 41 |
| --- | --- | --- |
| 17 | $x^4+135x^3-59024x^2+11275335x+6975757441$ | $x^4+12x^3+16x^2+7x+16$ irreducible |
| 31 | $x^4+324x^3-349370x^2+299220804x+852891037441$ | $(x+10)(x+16)(x^2+11x-4)$ with irreducible quadratic |

For both quartics the $p$-adic valuations of the coefficients in descending order are $0,0,1,4,8$. The Newton polygon therefore gives distinct root valuations $0,1,3,4$. The extra root $s$ has valuation 2. No quotient of two distinct eigenvalues is a root of unity. This last assertion is about algebraic numbers and thus holds in the 41-adic realization as well. In particular every positive power has exactly the same distinct eigenlines and centralizer as $F_p$. Multiplying all eigenvalues by $1/s$ to twist does not affect that conclusion.

The reductions of the full quintics modulo 41 are square-free. The quartic irreducibility check at 17 uses $\gcd(f_{17},x^{41^2}-x)=1$ in characteristic 41. At 31 the quadratic has no root in the residue field. By Hensel lifting the respective centralizer algebras over $\mathbf Q_{41}$ are

$$
\mathbf Q_{41}\times K_4,\qquad
\mathbf Q_{41}^{\,3}\times K_2,
$$

where $K_i$ is unramified of degree $i$. Indeed a separable degree-five characteristic polynomial on a five-dimensional space gives the regular module over the product of its factor fields.

## 4. Why these tests apply to every complex algebraic correspondence

An algebraic cycle on a fixed smooth projective variety over $\overline{\mathbf Q}$ after extension to $\mathbf C$ can be spread out and specialized to a cycle over $\overline{\mathbf Q}$ with the same Betti class. See the [proof of Deligne, Proposition 1.5](https://www.jmilne.org/math/Documents/Deligne82.pdf#page=11). A finite collection of cycles is therefore realizable over some number field at the level of cohomology. The comparison for algebraic cycle classes and smooth proper base change identify the resulting actions with actions on the same $V_\ell$ used above. For background see [Milne, Lectures on Étale Cohomology](https://www.jmilne.org/math/CourseNotes/LEC.pdf) and [Kedlaya, §9](https://kskedlaya.org/weil-cohom/chapter-9.html).

Each such operator commutes with the Galois group of a finite extension. For each of the two fixed Frobenius lifts a positive power lies in this subgroup. This reasoning does not require the field of definition of the cycle to be unramified at either prime. The power argument in §3 puts the operator in both centralizers.

In the 17-centralizer an element acts on the four-dimensional factor by multiplication by $z\in K_4$. If $z\notin\mathbf Q_{41}$, all four eigenvalues there, counted with multiplicity, lie outside $\mathbf Q_{41}$. But every element in the 31-centralizer has at least three eigenvalues in $\mathbf Q_{41}$ counted with multiplicity. Therefore $z$ is scalar. The entire algebra acts by scalars on one common pair of summands of dimensions 1 and 4 over $\mathbf Q_{41}$.

These summands are orthogonal. The simple normalized eigenvalue 1 pairs only with itself and the remaining factor is its orthogonal complement. Thus every action is selfadjoint. If some rational operator has two distinct eigenvalues, their multiplicities are 1 and 4. The characteristic polynomial is rational, so their unequal multiplicities force both to be rational. Interpolation gives rational algebraic projectors onto the two summands at the level of cohomology. Every other action is a rational linear combination of these projectors, since each acts by a scalar on each rational summand. Otherwise all actions are rational scalars. The identity belongs to the algebra. A one-dimensional rational Hodge substructure of weight zero has type $(0,0)$. This proves the proposition.

## 5. A replacement test and the gap it leaves

For $A=PCP$ define

$$
J(A)=5\operatorname{tr}(A^2)-\operatorname{tr}(A)^2.
$$

These traces are intersection degrees with the diagonal, using correspondence composition. The projector kills all other cohomology. If the eigenvalues on the two summands are $a,b$ respectively, $J=4(a-b)^2$. Thus **any nonscalar action certifies rationality of the middle line**. In the positive case the rank-one projector is recovered by

$$
H=A-\tfrac15\operatorname{tr}(A)I,\quad
\delta=\frac{5\operatorname{tr}(H^3)}{3\operatorname{tr}(H^2)},\quad
b=\frac{\operatorname{tr}(A)-\delta}{5},\quad
E=(A-bI)/\delta .
$$

Here $I$ is represented by $P$. The formulas follow by substituting the multiplicities, which gives $\delta=a-b$. The existence of such an $A$ has not been shown. An algebraic rank-one projector onto a rational line alone need not supply an algebraic vector by these operations.

**An extra support condition would suffice.** Suppose a representative of $C$ is supported over a proper closed subset of the second factor and $A\ne0$. Resolve the image of each irreducible component under second projection and take its strict transform over the open where that resolution is an isomorphism. The action then factors, component by component, through $H^{2m-4}(Y)$ for a smooth projective variety of dimension $m\le3$, followed by pushforward to $X$ and projection. Indeed a dimension-four component lifted to $X\times Y$ has codimension $m$ there. For $m<2$ this contributes zero. The other cases involve $H^0$ of a surface or $H^2$ of a threefold.

Consequently $A$ kills $H^{4,0}$, so by the proposition it is supported on the middle line and has rank one. The rational Hodge vector it produces lifts through the indicated sum of Hodge structures with their Gysin shifts by semisimplicity of polarizable rational Hodge structures. The lifts are of types $(0,0)$ and $(1,1)$, hence algebraic by the Lefschetz $(1,1)$ theorem in the latter case. Pushforward and $P$ are algebraic. Conversely, if $v\in V$ is a nonzero algebraic vector, a representing surface cycle crossed with itself gives such a correspondence, since $q(v,v)\ne0$ by Hodge–Riemann. This equivalence isolates an additional geometric obligation for any search using $J$.

Run `python3 -B checks/frobenius_obstruction.py` from the repository root. This checks the arithmetic and reconstruction identities. [TwoPrimes.lean](../checks/TwoPrimes.lean) supplies a second check of the coefficient tests modulo 41, the sign inequalities and an integer trace identity. Its finite enumeration tests every possible monic quadratic factor of the first quartic. The geometric and cohomological steps are arguments in prose.
