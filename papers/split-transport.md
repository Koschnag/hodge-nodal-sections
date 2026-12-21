# Supplement S. Algebraic normalization on a split fiber and absolute Hodge transport

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** This compares all primitive middle pairings at one algebraic point of the family in [R](horizontal.md). Algebraicity of the transported class at coefficient ten is open.

## 1. Two fibers of one family

Use $B,\mathcal X,E,q$ and $L$ of R, and put $u_*=3i$. Write $d^2=3$ and $\zeta=(-1+id)/2$. At $u_*$ the equation is $R(x)+R(y)=0$ with

$$
R(x)=\sum x_j^6-10\sum_{j<k}x_j^3x_k^3.
$$

At the unramified place above 5 choose $i\mapsto2$, $d\mapsto2v$ with $v^2=2$ in $\mathbf F_{25}$. The codes for elements $a+bv$ in [O, §3](plane-candidate.md) are the integers $a+5b$ with $0\le a,b<5$. In the following two matrices the codes have the **characteristic-zero** meanings $5=-1/d$, $14=-\zeta/d$, $11=-\zeta^2/d$.

$$
L_1=\begin{pmatrix}14&14&14\\11&14&5\\14&11&5\end{pmatrix},
\qquad
L_2=\begin{pmatrix}11&14&5\\5&5&5\\14&11&5\end{pmatrix}.
$$

Let $\sigma$ fix $i$ and negate $d$. Take the five matrices

$$
\mathcal L=(iI,L_1,\sigma L_1,L_2,\sigma L_2).
$$

All are invertible and satisfy $R(Lx)=-R(x)$ as polynomial identities. Therefore their graphs $y=Lx$ are planes on the split fiber. Take the four $H_3$ orbits of size 81 from the last four matrices and the three orbits of size 27 from $iI$ and its two cyclic row permutations. For the latter, the diagonal action changes the three nonzero entries by arbitrary cube roots, since squaring is bijective on $\mu_3$. The [exact check](../checks/split_planes.py) verifies the identities and the 405 distinct reductions using the same generators as O. Hence the sum $\widetilde Z$ specializes as a cycle to $Z$ of O. This uses the sum of the flat graphs separately.

Put $c_*=[\widetilde Z]-(405/6)h^2$. We claim that $q(c_*,-)$ is a nonzero multiple of the horizontal functional of R at $u_*$. The comparison below is in algebraic de Rham cohomology with the algebraic trace pairing. We use compatible cycle and comparison normalizations, or equivalently the Tate twist by 2 when passing to Betti classes.

## 2. A trace on a ternary Jacobian ring

Let $\tau$ be the degree-12 functional on the ternary Jacobian ring of $R$ with the following monomial values, invariant under permutations.

| Exponents | Value |
| --- | ---: |
| $(4,4,4)$ | $1$ |
| $(1,4,7)$ | $-5/4$ |
| $(1,1,10)$ | $-25/2$ |
| All other triples | $0$ |

The three partials of $R$ form a regular sequence by smoothness, also immediate by reduction at 5. The quotient has one-dimensional socle in degree 12. The checker verifies vanishing on all degree-seven monomial multiples of the partials. The table therefore gives a nonzero functional on that piece.

For $|e|=12$ and any one of the graphs we have

$$
q([\Pi_L],w_e)=C\,\det(L)\,\tau\!\left(x^{e_x}(Lx)^{e_y}\right)
\quad\text{for one }C\in\mathbf Q^\times\text{ independent of }L,e. \tag{1}
$$

Here is a derivation including the dependence on the matrix. Split $X^e$ into a product of two sextics and vary the defining polynomial by these two directions in the full sextic parameter space. The mixed second Gauss–Manin derivative of the top residue is $2!\operatorname{Res}(X^e\Omega/F^3)=w_e$. Pullback to the plane kills $F^3$, so the graded Kodaira–Spencer calculation in [N, §2](plane-signs.md) applies in characteristic zero. In the normal coordinates $y-Lx$, the three quintics in that calculation are $f_j=(\partial_j R)(Lx)$. The normal sequence is the kernel sequence for $\mathcal O(1)^3\to\mathcal O(6)$ with row $f^t$. The two connecting classes on the plane, wedged using adjunction, give the trace of the restricted product divided by $f_0f_1f_2$ in Čech cohomology. The change to these normal coordinates has determinant one.

Differentiating $R(Lx)=-R(x)$ gives $f=-L^{-t}\nabla R(x)$. Changing generators in the Koszul sequence multiplies the residue by $1/\det(-L^{-t})=-\det L$. The remaining trace for the three partials of $R$ is a fixed nonzero rational multiple of $\tau$. Indeed the Koszul resolution twisted to degree 12 has terms $\mathcal O(-3),\mathcal O(2)^3,\mathcal O(7)^3,\mathcal O(12)$. The connecting trace identifies the degree-12 quotient with $H^2(\mathbf P^2,\mathcal O(-3))$ by the line-bundle cohomology sequence. All data for this last trace are rational. This proves (1), absorbing the common orientation sign into $C$.

## 3. Comparing the complete middle piece

It suffices first to test the $H_3$-fixed basis vectors of pole order three. The group has determinant one, so every translate contributes equally. The contribution for $iI$ equals that for either cyclic row permutation on these tests. Indeed all six exponents have a common residue $j$ modulo three, and a monomial graph gives three exponents congruent to $2j$ in the ternary trace. The only possible nonzero case is $j=2$, forcing all six exponents to be 2 in our basis. Then the product and determinant are unchanged by cyclic permutation. Thus the three short orbits give the same total as 81 copies of $iI$ in the calculation.

The following table gives the sum of the five traces on the right of (1), omitting $C$. The full orbit sum has the extra factor 81. Use the ordered representatives from R.

| Representative | Sum $t_e$ |
| --- | ---: |
| $003333$ | $-2$ |
| $033033$ | $-i/2$ |
| $111144$ | $-1/2$ |
| $114114$ | $-2i$ |
| $222222$ | $i$ |

Run `python3 -B checks/split_planes.py`. It substitutes the five matrices in **all 31** invariant middle monomials with entries at most four, verifying both the table and

$$
L_{222222}(3i)=-14i/2187,\qquad
i L_e(3i)=t_e L_{222222}(3i).
$$

In these subscripts a string stands for the exponent tuple. Values on every other middle character vanish for both functionals by averaging. Both classes are primitive of type $(2,2)$, one by algebraicity after subtracting the ambient part and one by the fixed part argument of R. Hence their functionals vanish on $F^3$ and are determined by their pairings on $F^2/F^3$, by Hodge decomposition and nondegeneracy. This last step would fail for a general complex vector known only to annihilate $F^3$. It proves the claim of §1, with proportionality $-81\cdot2187 C/14\in\mathbf Q^\times$.

## 4. Consequences of transport

Let $c_u$ be the global flat section with value $c_*$ at $u_*$. It exists by §3 and R. It is Betti rational by transport of the rational plane class, and the de Rham formula for $q(c_u,-)$ is the indicated rational multiple of $L$. The class $z_u=c_u+(405/6)h^2$ is integral in Betti cohomology because its initial value is integral and transport preserves the integral lattice. It has degree 405 and square 45927 by the intersection calculation in O and smooth proper specialization. Its projection $Pz_1$ is nonzero by R.

Furthermore $c_u$ is **absolute Hodge** by [Deligne, Principle B, Theorem 2.12](https://www.jmilne.org/math/Documents/Deligne82.pdf#page=20). Indeed over the connected smooth complex base the de Rham section is algebraic, horizontal and in $F^2$. The rational Betti section gives the compatible étale sections by comparison, with a single denominator cleared at the initial fiber. At $u_*$ all components are those of an algebraic cycle. This checks the global-section and initial-value hypotheses after twisting by 2. The same conclusion holds for $z_u$ and for $Pz_1$, since the ambient class and the projector are algebraic.

These conclusions concern cohomology. Principle B transports absolute Hodge classes. Applying the analogous statement for algebraic cycles here would require a further argument. [T](formal-lift.md) studies what can be lifted formally, and [U](total-space.md) describes a sufficient geometric construction.
