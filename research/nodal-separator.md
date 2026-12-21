# An explicit separator for the full nodal class

**Research log · 21 December 2026 · AI-assisted, unrefereed.** [Degree and common cubic arguments](three-summands.md) · [Exact separator](../checks/nodal_separator.py) · [Coordinate elimination](../checks/coordinate_section.py) · [Descent and the averaged question](ci-descent.md)

Let $X$ be the smooth sextic fourfold with
$$
F=\sum_{i=1}^6 z_i^6-10M,\qquad M=\prod_{i=1}^6 z_i,\qquad
p_j=z_{2j-1}z_{2j},\quad q=p_1+p_2+p_3.
$$
Write $\lambda$ for the **full** degree-twelve functional of [the nodal moment table](jet-tests.md#2-recovering-a-low-degree-supporting-equation-from-a-full-class).

**Claim in this draft.** No linear combination of at most three primitive projective complete-intersection classes on $X$ has functional $\lambda$. Coefficients may be complex. The result is a lower bound of four if such a representation exists at all. The diagonal average remains a separate problem. A surface supported on a nodal section can be algebraic without being a projective complete intersection.

The proof below works directly with homogeneous polynomials and the previously checked node and ideal data. The algebraic statement excludes the corresponding sum of functionals with complete-intersection annihilators arising from splittings of $F$. Its geometric interpretation uses the complete-intersection period formula. The identification of the target with a particular supported class uses the earlier nodal draft. We do not need its proposed numerical self-intersection.

## 1. Which cases need a separator?

By [the degree test, §§1–4](three-summands.md), the rank 300 excludes one or two terms. In a hypothetical triple of nonzero terms the only remaining types are
$$
333+333+333,\qquad 233+333+333 .
$$
Here $233$ denotes degrees $(2,4),(3,3),(3,3)$ in three complementary pairs. The argument there forces a common $D=q\ell$ for $\ell$ linear and nonzero. It is a minimal cubic generator in each of the three period ideals. For $233$, the quadratic generator cannot divide $q\ell$ by irreducibility of $q$ and the forbidden splitting in §2 of that note.

After adapting generators, [§5](three-summands.md#5-a-test-on-singular-schemes-of-modified-sextics) gives, separately for each summand, a list $h=(D,h_2,\ldots,h_6)$ with the same period ideal and a splitting
$$
F=aD^2+Q(h_2,\ldots,h_6),\qquad a\ne0 .
$$
The last expression is a sum of five cubic squares or a product of a quadric and a quartic plus three cubic squares. The forms in the list are a regular sequence. The argument below even allows different linear forms in the different lists.

## 2. A local determinant vanishing

Put $J_h=\det(\partial h_i/\partial z_j)$. It has degree twelve. At every node $s$ of $V(F,q)$ one has
$$
q(s)=0,\qquad dF(s)=\lambda_s\,dq(s),\qquad \lambda_s\ne0.
$$
These are equalities of homogeneous differentials at a representative of the point. Now
$$
dD(s)=\ell(s)dq(s)=\ell(s)\lambda_s^{-1}dF(s),\qquad
dF(s)=\sum_{j=2}^6 Q_j(h(s))\,dh_j(s),
$$
where $Q_j$ denotes the corresponding derivative. Thus the first row is a linear combination of the other five, including when it is zero. It follows that $J_h(s)=0$ at **all 432 nodes**.

The target is a weighted sum of evaluations at those points by [the node formula](../papers/nodal-quadric.pdf#page=5), equivalently by the finite table calculation in [hodge_inverse.py](../checks/hodge_inverse.py). The latter compares all 106 monomials whose exponents agree within each pair modulo six. On all other monomials the node sum vanishes by the inverse sixth-root scalings in each pair. Consequently $\lambda(J_h)=0$. This argument uses the actual adapted determinant polynomial. Individual point evaluations need not descend to the Jacobian quotient.

## 3. One polynomial separates all the surviving candidates

Let $S=\mathbf C[z_1,\ldots,z_6]$ and $R=S/(\partial F)$. This is an Artinian complete intersection with socle degree 24. Normalize the top functional $T$ by $T(M^4)=1$. Indeed the six rules
$$
z_i^5=(5/3)\prod_{j\ne i}z_j
$$
reduce any degree-24 monomial to a multiple of $M^4$ or to zero. A repeated exponent vector gives zero since the accumulated positive power of $5/3$ differs from one. The top space has dimension one, so $M^4$ is nonzero.

For a triple of indices $abc$ let $m_{abc}$ denote the sum of *distinct* permutations of $p_1^a p_2^b p_3^c$. Define
$$
P=-9m_{024}+9m_{033}-99m_{114}+133m_{123}-266m_{222}.
$$
The two exact identities are
$$
3T(PA)=29792\,\lambda(A)\quad(A\in S_{12}),\qquad
\lambda(P)=\frac{105}{4}.
$$

One can obtain $P$ by inverting the nineteen by nineteen trace pairing on bounded pair monomials and clearing denominators. Verification needs no matrix inversion. The [checker](../checks/nodal_separator.py) tests the first identity on **6,188** monomials, including those outside the bounded Jacobian basis. It checks all **255,024** products of a partial derivative with a degree-nineteen monomial against the reduction rule. For the second identity just use the five table values with multiplicities $6,3,3,6,1$.

For any of the candidate lists $h$, the associated functional $\nu$ is proportional to
$$
A\longmapsto T(J_h A).
$$
For the usual paired list see [Villaflor Loyola, Theorem 1.2](https://arxiv.org/pdf/1812.03964#page=2). To see directly why the adapted list works, write $\nabla F=B h$ using the transposed derivative matrix and the constant invertible matrix of the quadratic form, including the $fg$ block if present. Then $\det B$ is a nonzero constant times $J_h$. The comparison of Koszul resolutions for $(\partial F)\subset(h)$ gives multiplication by $\det B$ as an injection $S/(h)\to R$ up to degree shift, as in [the period-ideal argument](period-square.md#the-standard-period-identity-used-here). In particular $T(J_h\,\cdot)$ is a nonzero functional annihilating the degree-twelve part of $(h)$. This part is a hyperplane since the quotient has socle degree twelve. The assertion follows independently of which generators of the same ideal gave the original cycle.

By §§2–3 every candidate satisfies
$$
\nu(P)\ \propto\ T(J_h P)=\tfrac{29792}{3}\lambda(J_h)=0.
$$
A sum of three would therefore give zero on $P$, contradicting $105/4$. This closes both cases in §1. The proof does not exclude an individual splitting or show that four terms suffice.

**Scope beyond triples.** The same vanishing holds for any number of summands admitting the adapted form of §1, even with no shared hyperplane. Any representation of the full target must have at least one summand outside this subclass. Mere membership of a cubic $q\ell$ arising from a lower-degree generator need not give the adapted form. Averaging the target moves the nodes, so a determinant vanishing on this one node set need not pair to zero with the average.

## 4. Independent calculation for one coordinate hyperplane

Before using the determinant test we also examined the singular schemes required by [the previous test](three-summands.md#5-a-test-on-singular-schemes-of-modified-sextics). Here is a separate exclusion for an **individual splitting** when $\ell$ is proportional to any one coordinate. By symmetry and scaling take $\ell=z_1$.

For every $a\in\mathbf C$ the singular scheme of $V(F-a(qz_1)^2)$ has length at most **72**. In particular it cannot contain a complete intersection of points of length 216 or 243. No statement about other hyperplanes follows from this calculation.

Every singular point has $qz_1\ne0$, since the original sextic is smooth. Set $z_1=1$, $z_2=t$. In either of the remaining pairs $(x,y)$ a zero entry forces both entries zero by the partial derivatives. In a nonzero pair take $u=xy$ and $x$ as coordinates. The equation for the derivative in $x$ at fixed $u$ gives $x^{12}=u^6$. For each sign $e=\pm1$ the sheet $x^6=e u^3$ is étale of degree six. There $x^6+y^6=2eu^3$. Eliminating the stationary $x$ is valid scheme-theoretically since this derivative has simple roots for $u\ne0$. Use $v,d$ for the last pair, with a sign of zero indicating an inactive pair, whose product is set to zero.

With $q=t+u+v$ the reduced equation is
$$
f=1+t^6+2eu^3+2dv^3-10tuv-aq^2 .
$$
Use $f$ and its partials in $t$ and each active product variable. Invert $q$ and the active products via one auxiliary variable. For an inactive pair the mixed normal Hessian entry is $-10tu-2aq$ when the other product is $u$, or $-2aq$ if both are inactive. Adding that entry to the corresponding system gives the unit ideal. The normal equations thus eliminate the inactive pair without extra length. Indeed they are linear combinations of its two coordinates with a matrix invertible at the point.

The [elimination code](../checks/coordinate_section.py) computes rational Gröbner bases with $a$ a variable. In lexicographic order with $a$ last, pure-power leading monomials for the other variables give monic triangular relations. Their bounds hold after every specialization of $a$. The univariate elimination polynomials for the five rows below are pairwise coprime. The two one-active signs have the same polynomial.

| Active signs, allowing pair exchange | Degree in $a$ | Reduced fiber length bound per ordered sign choice | Total length bound including sheets and choices |
| --- | ---: | ---: | ---: |
| none | 3 | 2 | 2 |
| one of either sign | 12 | 1 | 24 |
| $+,+$ | 21 | 2 | 72 |
| $-,-$ | 18 | 2 | 72 |
| $+,-$ | 27 | 1 | 72 |

At most one row can occur at a given $a$. These bounds count scheme lengths, including multiplicities. This computation is independent of the exclusion of triples in §3.

Run `python3 -B checks/nodal_separator.py` and `python3 -B checks/coordinate_section.py` after installing the pinned requirements. The checks cover finite identities and elimination. The mathematical implications above require separate review.
