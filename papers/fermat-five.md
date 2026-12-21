# Supplement J. One intersection in characteristic five detects the missing surface class

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** This note gives a test for a proposed cycle, including on the cube. It does not construct a positive example on the fourfold.

## 1. The test

Write $X$ for $\sum x_i^6=10\prod x_i$ and use the five-dimensional summand $V$, form $q$ and algebraic projector $P$ of [G](frobenius-obstruction.md). In formulas with two blocks of coordinates use $(x_0,x_1,x_2,y_0,y_1,y_2)$. The fiber $Y$ at 5 is the smooth Fermat sextic. On $Y$ put

$$
T=\{y_0^3=3x_0^3,\ y_1^3=3x_1^3,\ y_2^3=3x_2^3\},\qquad U=2[T]-9h^2 .
$$

Indeed $3^2=-1$ in the ground field. The surface $T$ is a complete intersection of degree 27 in projective space, with 27 distinct plane components over $\mathbf F_{25}$, each generically reduced. The coefficients in $U$ are ordinary integers.

**Proposition.** Let $S$ be a codimension-two cycle on $X$ with rational coefficients and degree $d=S\cdot h^2$. Let $S_5$ be its specialization as specified below. Define

$$
D_5(S)=\deg(S_5\cdot U)=2\deg(S_5\cdot T)-9d .
$$

Then $P[S]\ne0$ if and only if $D_5(S)\ne0$. In particular **an integral cycle of odd degree would suffice**, with no smoothness requirement on its components. A positive or a negative value detects the class equally well. The intersection number is an integer for integral cycles, even if the intersection has excess dimension. It is not a count of rational points.

For a cycle over a number field take closures over a local ring at a prime above 5 and use the special-fiber cycle with its multiplicities. One may pass to a finite extension. For a complex cycle first spread its finitely many components and specialize over $\overline{\mathbf Q}$ with the same Betti classes and degrees, as in G, §4. Integral coefficients can be retained. By smooth proper base change and compatibility of cycle classes with specialization, the projected specialization is the class obtained by specializing a representative over $\mathbf Q$ of $P[S]$ from [I, §5](odd-tensors.md). Here and below equality refers to cohomology. The comparison can first be made at any auxiliary prime different from 5. Thus $D_5(S)$ is independent of the choices. In particular these assertions do not require a smooth reduction of the surface itself. See [Fulton, *Intersection Theory*, §20.3](https://doi.org/10.1007/978-1-4612-1700-8) and [Milne, *Lectures on Étale Cohomology*](https://www.jmilne.org/math/CourseNotes/LEC.pdf).

## 2. A three-dimensional space on the Fermat fiber

Use cohomology twisted by 2, and write $P_5$ for the specialization of $P$. The finite group average is available since $5\nmid6$. On the invariant primitive space, scaling $y_0$ by a primitive sixth root has the five nontrivial sixth roots as eigenvalues, each once. This follows by lifting the Fermat model and the action, using the five residues in I, §2. Frobenius exchanges each character with its inverse since $5\equiv-1\bmod6$. The fixed space therefore has dimension at most three.

For a matrix $M$ with $\bar M^t M=-I$, where the bar denotes fifth power, let $\Pi_M$ be the plane $y=Mx$. It lies on $Y$ by expansion of the Hermitian form. Write $a=P_5[\Pi_A]$, $b=P_5[\Pi_B]$, $c=P_5([\Pi_C]+[\Pi_{\bar C}])$, where

$$
A=2I,\qquad
B=\begin{pmatrix}1&2&2\\2&1&3\\2&3&1\end{pmatrix},\qquad
C=\begin{pmatrix}1+4u&2+u&1+2u\\2+u&1+4u&4+3u\\4+2u&1+3u&4+2u\end{pmatrix},
\quad u^2=2 .
$$

These three classes are Frobenius-fixed. For any two of the four individual planes the projected pairing is the average intersection with the 1296 diagonal translates minus $1/6$. Use representatives with first coordinate 1 and product 1, written $(g_x,g_y)$. Put

$$
r=3-\operatorname{rank}(M\operatorname{diag}(g_x)-\operatorname{diag}(g_y)N).
$$

The projective intersection of $\Pi_M$ and $g\Pi_N$ has dimension $r-1$. The clean intersection calculation in I, §2 gives $0,1,-4,21$ for $r=0,1,2,3$ also in this characteristic. The Gram matrix in the order $A,B,C,\bar C$, multiplied by 1296, is

$$
\begin{pmatrix}
216&120&-24&-24\\
120&200&-30&-30\\
-24&-30&56&21\\
-24&-30&21&56
\end{pmatrix}.
$$

Combining the last two entries gives determinant $125/69984$ for the actual three-by-three Gram matrix. Thus $a,b,c$ span the fixed space. Set

$$
e_0=6a,\qquad e_1=-3a+\tfrac{27}5 b,\qquad e_2=a+3b+12c.
$$

Their matrix is $\operatorname{diag}(6,3,15)$. Repeating the pairing with a change of sign on $y_0$ in the second plane gives $\operatorname{diag}(-6,-3,15)$. This involution preserves the fixed space, so acts there by $-1,-1,+1$.

**Identifying the test class.** Replacing one cubic equation of $T$ by the opposite sign gives, together with $T$, the complete intersection on $Y$ of the other two cubics. This sum has class $9h^2$. Indeed upon imposing those two equations the remaining sextic is the product of the two opposite cubics, with each resulting plane counted once. The same relation holds for any choice of initial signs. Thus the primitive part changes sign at every single switch. The diagonal group permutes sign patterns with an even number of switches, since its product is one. Every individual plane in $T$ belongs to the orbit of $\Pi_A$ since the three phase ratios are cube roots of unity and their product is a square in $\mu_6$. Consequently $[T]-9h^2/2=27a$ and

$$
U=54a=9e_0,\qquad q(U,U)=486 .
$$

Scaling $y_0$ by a primitive sixth root switches one sign, so $e_0$ spans the character of order two. The other fixed lines $e_1,e_2$ come from the character pairs of orders six and three respectively, by the involution calculation and orthogonality.

## 3. Why one number suffices

The specialized class $v=P_5[S_5]$ is Frobenius-fixed by I. Write $v=x e_0+y e_1+z e_2$. Its coordinates are rational because its pairings with the basis are intersection numbers of rational cycles and the Gram matrix is invertible over $\mathbf Q$. Then

$$
D_5(S)=54x,\qquad q(v,v)=6x^2+3y^2+15z^2.
$$

If the original projected class is nonzero its square is $114r^2$ for some nonzero rational $r$, by I, §2. Indeed the exterior product of the class with itself gives the required nonscalar correspondence. The square is unchanged under specialization. If $x=0$ we obtain $y^2+5z^2=38r^2$. The left side, if nonzero, has even 19-adic valuation because $-5$ is a nonsquare modulo 19. Divide out the smaller of the two valuations before reducing. The right side has odd valuation, a contradiction. Conversely a zero projected class pairs to zero with $U$. This proves the proposition.

## 4. Four linear intersection tests on the cube

Let $Z$ be a codimension-six cycle on $X^3$ with rational coefficients. On $Y^3$ use the four degree pairings of $Z_5$ with

* $U\boxtimes U\boxtimes U$,
* the three placements of $U\boxtimes P_5$, where $P_5$ is used as a codimension-four correspondence on the other two slots.

**The projected tensor is nonzero if and only if at least one of these four numbers is nonzero.** This replaces a quadratic self-intersection with linear tests against fixed special-fiber cycles. By I, §7 nonvanishing gives an algebraic vector on the original fourfold. A sufficient condition for an integral input is odd multidegree $\deg(Z\cdot h_1^2 h_2^2 h_3^2)$, since $U\equiv h^2\bmod 2$ as an integral cycle class.

**Proof.** Each placement of the second kind pairs $U$ with a contraction of the projected tensor by $q$. The contraction is algebraic on the original fiber, so §3 detects it. If all three vanish and the tensor is nonzero, I, §7 gives an algebraic vector $v$ spanning the line and the trace-free four-term expression. In the following calculation, $v$ denotes its specialization. Put $s=q(v,v)$ and $t=q(v,U)$. We have $s=114r^2$ and $t\ne0$. Writing $Q^{-1}$ for the inverse metric, the trace-free expression is proportional to

$$
7v^{\otimes3}-s\sum_{i=1}^3 (v\otimes Q^{-1})_i .
$$

Indeed each contraction gives $7s v-s(5+1+1)v=0$. Pairing with $U^{\otimes3}$ gives $t(7t^2-3s\cdot486)$. Vanishing would force $(t/r)^2=3\cdot114\cdot486/7$, which has odd 7-adic valuation. This proves detection. For a nonzero tensor on the cube no field-of-definition condition is needed, by the low-degree argument of I.

The four tests are minimal among rational linear functionals on the full projected algebraic tensor space if a nonzero algebraic vector exists. In that case the four independent tensors of I, §7 are all algebraic. Without such a vector that space is zero.

## 5. Concrete checks with the two degree-12 surfaces

Use the [archived surfaces](../archive/continuation/notes/Explizite-primitive-Flaechen.md) $S_\lambda$ cut out by $\sum x_i^2=\sum y_i^2=0$ and $\prod x_i=\lambda\prod y_i$ for $\lambda=3,1/3$. The equations also give the special-fiber cycles at 5. Over the product of smooth direction conics the relative scaling has finitely many choices where the products are nonzero. Where both vanish there are just the joins of two finite sets and their endpoints. Hence the special intersection in projective space has the expected dimension two, giving flatness over the local ring by the complete intersection criterion.

For $S_3$ use $T$ and for $S_{1/3}$ its variant with all three signs switched, whose primitive test class is $-U$. In the respective planes $y_i=\kappa\zeta_i x_i$, with $\kappa=2,3$ respectively and $\zeta_i^3=1$, the product equation becomes $x_0x_1x_2=0$ times a unit. Indeed $\lambda\kappa^3=-1$ in both cases. If $x_i=0$ the two remaining coordinates are nonzero with squared ratio $-1$. The other quadratic equation then requires equality of their two phases. This gives two reduced points for each matching pair. The product cuts the smooth first conic transversally at these points. Thus the intersections on the smooth fourfold are proper with length one at each point on each plane. Add contributions by plane, including points lying on several planes.

There are six planes contributing zero, eighteen contributing two and three contributing six. The degree is $54$, so $2\cdot54-9\cdot12=0$ for both surfaces. Accordingly neither surface crossed with the diagonal gives a positive cube example. The entire primitive square of their difference is 384, illustrating why the projection matters.

Run `python3 -B checks/fermat_five.py`. [The finite checker](../checks/fermat_five.py) verifies the four Hermitian matrices, all group ranks and both controls. For a quantitative refinement see [Supplement K](five-period.md).
