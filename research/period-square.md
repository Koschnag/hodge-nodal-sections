# Can one recover a complete intersection from the period ideal?

**Research log · 21 December 2026 · AI-assisted, unrefereed.** [Exact tests](../checks/period_square.py) · [Earlier inverse calculations](jet-tests.md) · [Motion and its limits](reduced-obstruction.md)

This note studies a restricted inverse problem on smooth hypersurfaces. The input is the exact primitive period functional, up to scale, and the hypersurface equation. The proposed recognition test constructs a single projective complete-intersection cycle when it applies. It allows scheme multiplicities. It does not decide whether a class is a sum of such classes, or whether general Hodge classes are algebraic.

## 1. Input and criterion

Let $p\ge 1$, $n=2p+2$, $S=\mathbf C[x_1,\ldots,x_n]$ and $X=V(F)\subset\mathbf P^{n-1}$ be smooth of degree $d\ge3$. Let $\alpha$ be a nonzero primitive complex $(p,p)$ class. Set $N=(p+1)(d-2)$. In the residue description let $\lambda:S_N\to\mathbf C$ be its pairing with middle residues. This functional kills the degree-$N$ Jacobian ideal and determines $\alpha$ by the nondegenerate primitive pairing. Define the homogeneous ideal $I$ by

$$
I_j=\{a\in S_j:\lambda(a b)=0\ \text{for all }b\in S_{N-j}\}
\quad(0\le j\le N),\qquad I_j=S_j\quad(j>N).
$$

The algebra $S/I$ is Artinian Gorenstein of socle degree $N$ by the perfect pairings in complementary degrees. We work in the polynomial ring, before taking the quotient by the Jacobian ideal.

**Proposed recognition criterion.** The line of $\alpha$ is the line of the primitive projection of a projective complete intersection of dimension $p$ on $X$ if and only if

1. $I$ has exactly $n$ minimal homogeneous generators, and
2. $F\in I^2$ in $S$, the ordinary ideal square.

The first check amounts to counting the dimensions of $I_j/S_1 I_{j-1}$ through $N+1$, starting with $I_0=0$. The second is linear membership of $F$ in $\sum_{j=1}^{d-1} I_j I_{d-j}$. Knowing $F\in I$ is automatic by Euler's identity. It would be insufficient. If $\alpha$ is rational, proportionality to a nonzero rational projected cycle gives a rational proportionality factor. The projection just subtracts a rational multiple of a linear-section class.

### The standard period identity used here

For $F=\sum_{i=1}^{p+1}f_i g_i$, with all factors homogeneous of positive degrees adding to $d$ in each pair, the period ideal of the primitive class of $V(f_1,\ldots,f_{p+1})$ is

$$
(f_1,g_1,\ldots,f_{p+1},g_{p+1}).
$$

This is the forward complete-intersection calculation of [Movasati and Sertöz, Proposition 2.5 and Corollary 2.6](https://w3.impa.br/~hossein/myarticles/2020MovasatiSertoz.pdf#page=6). See also [Villaflor Loyola, Theorems 1.1 and 1.2](https://arxiv.org/pdf/1812.03964#page=1) for the Jacobian determinant and period formula. The kernel construction and this forward result are prior work. We make no priority claim for the recognition argument.

For clarity, the full list $h=(f_1,g_1,\ldots)$ has no common projective zero, since there all first derivatives of $F$ would vanish. It forms a regular sequence. For a smooth complete intersection the residue representative is proportional to $\det(\partial h/\partial x)$. In the Jacobian ring its annihilator is exactly the image of $(h)$. Indeed write $\nabla F=A h$ using the transposed derivative matrix and the pair swap. The map $S/(h)\to S/J_F$ given by multiplication by $\det A$ is injective up to twists. It is the map on top Ext induced by the surjection $S/J_F\to S/(h)$, computed by the two Koszul resolutions. Injectivity follows since lower Ext against $S$ vanishes for finite length modules supported at the origin. The determinant differs from the displayed one by a sign. Perfect pairing in the Jacobian ring gives the ideal identity.

For a possibly singular or nonreduced complete intersection use the same formula by specialization. Vary the $f_i,g_i$ in their vector spaces near the given tuple with $F$ varying by the sum of products. Smoothness of the ambient hypersurface is open. The $f_i$ stay a regular sequence by the preceding no-common-zero argument for the whole tuple, so their projective intersections are flat of constant complete-intersection Hilbert polynomial. General tuples nearby have smooth intersection by Bertini. Fundamental cycle classes specialize in the smooth proper ambient family with their scheme multiplicities, and the residue formula varies continuously. This proves the asserted version. Alternatively the period line on the smooth fibers is the annihilator of the degree-$N$ part of $(h)$, a hyperplane of constant dimension throughout this family. Nonvanishing of the specialization also follows by flat transport of the nonzero primitive class.

If one begins with a complete intersection with nonzero primitive projection, express $F$ in its defining ideal. All defining degrees are strictly below $d$. A nonzero constant coefficient in the expression would eliminate one defining equation in favor of $F$, leaving a complete intersection of divisors on $X$ with zero primitive projection. If a defining equation does not occur at all, the remaining pairs have a common projective zero and $X$ would be singular. This proves necessity.

## 2. Recovering a splitting from the square condition

Take minimal generators $h_1,\ldots,h_n$ of $I$, with degrees $a_i$. They form a regular sequence since $I$ has finite colength in the $n$-variable polynomial ring. The socle degree gives

$$
\sum_i(a_i-1)=N,\qquad \sum_i a_i=nd/2 .
$$

All $a_i<d$. In fact the degree-$(d-1)$ partial derivatives have no common projective zero. They cannot lie in an ideal generated by fewer than $n$ positive-degree forms. Split the list into low, middle and high degrees according as $a_i<d/2$, $a_i=d/2$ or $a_i>d/2$.

**Degree balance.** For every threshold $b>d/2$ occurring among the degrees one has

$$
\#\{i:a_i\ge b\}\le\#\{i:a_i\le d-b\}.
$$

To prove this, express $F$ as a sum of polynomial multiples of generator pairs using $F\in I^2$. A term involving a generator of degree at least $b$ must also involve one of degree at most $d-b$. Group all such terms by that low factor to write $F=\sum_{a_i\le d-b} h_i k_i+F_0$, where $F_0$ is in the square of the ideal of the generators of degree $<b$. If the inequality failed, the generators of degree $<b$ and all the $k_i$ together would number fewer than $n$. They would have a common projective zero, singular for $X$, a contradiction.

Order the positive excesses $a_i-d/2$ and the positive deficits $d/2-a_i$ separately in decreasing order. The inequality pairs each excess with a deficit at least as large. Their sums are equal, so there are no unused deficits and all paired values are equal. Thus the low and high degrees are complementary with multiplicity. There are an even number of middle generators.

**Constructing the equations.** Now take any degree-$d$ expression of $F$ in generator pairs. Assign each term containing a low generator to one such factor. What remains is a constant quadratic form in the middle generators. We have

$$
F=\sum_{\rm low} h_i k_i+Q(h_{\rm middle}),\qquad k_i\in I_{d-a_i}.
$$

This quadratic form must have full rank. Otherwise, after a linear change among the middle generators, the low generators, their partners $k_i$, and the active middle generators would again be fewer than $n$ forms with a common projective zero singular for $X$. Over $\mathbf C$ split the nondegenerate even-dimensional form into products of pairs of independent linear combinations. We obtain exactly $p+1$ pairs.

The resulting $n$ forms have no common projective zero by smoothness of $X$. Their ideal is contained in $I$. They form a regular sequence with socle degree $N$. A proper nonzero ideal in an Artinian graded Gorenstein algebra with degree-zero field contains its socle, by multiplying a nonzero homogeneous element as far as possible by the maximal ideal. Hence the surjection from this new quotient to $S/I$ cannot have a nonzero kernel. The two ideals agree. Taking one factor from each pair now produces the required projective complete intersection by §1. The period line is the original one, as the degree-$N$ hyperplane recovers it.

The criterion involves no degree search beyond the given period ideal. Computing these exact periods for a general variety is a distinct difficulty.

## 3. A recovery test with no linear annihilator

For a deterministic fixture use six variables $x_0,\ldots,x_5$, put $w_j=x_j^2$, $t=(w_3,w_4,w_5)^{\mathsf T}$ and

$$
Q=(w_0,w_1,w_2)^{\mathsf T}+C t,\qquad
C=\begin{pmatrix}1&1&1\\1&2&4\\1&3&9\end{pmatrix},
\qquad
F=\sum_{i=0}^2 Q_i\big(t_i^2+(i+1)Q_i^2\big).
$$

Here $t_0=w_3$. The starting complete intersection is known to the fixture generator. It supplies **only** the expanded equation and its moment table to the recovery function. To generate the table use the quotient by $(Q_0,Q_1,Q_2,t_0^2,t_1^2,t_2^2)$. In degree twelve the only parity sector contributing to the top is odd in all six $x_j$. After factoring out $\prod x_j$, substitute the first three $w$ variables by $-Ct$ and take the coefficient of $t_0t_1t_2$. Indeed the polynomial ring is free over the subring of squares with the square-free monomials as basis. This is the period functional up to scale by §1.

The ranks from degrees zero to six are

$$
1,\ 6,\ 18,\ 38,\ 63,\ 84,\ 92 .
$$

The three-dimensional degree-two kernel reconstructs the displayed quadrics by row reduction. The algorithm rewrites $F$ in these coordinates, splits terms by their first pivot and independently checks that each complementary quartic is in the degree-four kernel. All twenty maximal minors of the coefficient matrix of the three diagonal quadrics are nonzero. Any nonzero solution therefore has at least four nonzero coordinates and the Jacobian has rank three. The surface is smooth.

For smoothness of the sextic, on any specified nonempty set of nonzero coordinates a singular point would give a projective critical point of the cubic in the corresponding $w$ variables with the other variables set to zero. For all $63$ such restrictions the gradient ideal has zero-dimensional affine quotient modulo $101$. Hence the projective singular locus is empty over the complex numbers by properness over the localization at $101$. This is an exact good-reduction certificate.

## 4. A rational negative control

The phenomenon of fake linear cycles on the Fermat sextic is established by [Duque Franco and Villaflor Loyola](https://arxiv.org/abs/2112.14818). The following Fourier calculation illustrates the extra square test.

Take $F=\sum_{i=1}^3(x_i^6-y_i^6)$ and planes $x_1=r y_1,\ x_2=y_2,\ x_3=y_3$ for $r^6=1$. The primitive period functional on the first variable pair, in degree four, has entries proportional to $r^{k+1}$ on $x_1^k y_1^{4-k}$ with common normalization. This follows by the coordinate change $x_1\mapsto r x_1$, including its determinant on the residue volume. All three pair-degrees have to be four by the complete-intersection ideal formula. Put $a=(11+5\sqrt{-3})/14$, so $a\bar a=1$ and $a^6\ne1$, and take coefficients

$$
c_r=\frac16\sum_{j=1}^5 a^{j-3}r^{-j}.
$$

These are rational by conjugation and lie in $\mathbf Q(\sqrt{-3})$. Orthogonality gives $\sum c_r r^{k+1}=a^{k-2}$ for $0\le k\le4$. Thus the resulting rational linear combination of the six plane projections has period ideal

$$
(x_1-a y_1,x_2-y_2,x_3-y_3,y_1^5,y_2^5,y_3^5).
$$

Indeed the functional is the top coefficient after substitution in this quotient up to scale. This is a regular sequence. Yet on the plane defined by its linear part, $F$ restricts to $(a^6-1)y_1^6$, outside $(y_1^5,y_2^5,y_3^5)^2$. The square condition fails. The class is already algebraic as a sum.

## 5. A limitation on the coefficient-ten target

For sextic fourfolds a single projective complete-intersection projection has degree-six moment rank at most $141$. Its Hilbert series is the product of $1+t+\cdots+t^{a-1}$ over six complementary generator degrees. The possible pairs up to ordering are $(1,5),(2,4),(3,3)$. Checking all $27$ ordered triples gives the maximum at three pairs of cubics. Compare the [previously computed ranks](jet-tests.md) of $300$ and $306$ for the full and averaged coefficient-ten classes. Subadditivity of matrix rank shows that any expression of either as a sum of rational multiples of these projections needs **at least three** summands. This lower bound does not establish that such an expression exists. It says nothing against the earlier construction using a surface on a singular quadric section.

Run `python3 -B checks/period_square.py` from the repository root for the explicit computations and `python3 -B checks/hodge_inverse.py` for the earlier ranks.
