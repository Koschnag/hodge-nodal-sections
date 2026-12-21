# An explicit primitive at the center and the moving residue line

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** [Central certificate](../checks/sextic_primitive.py) · [Moving calculation](../checks/marked_residue.py) · [Finite nodal test](nodal-pole-bound.md) · [Search problem](rational-primitive.md)

We construct a rational three-form on a dense open of the coefficient-ten fourfold. Its derivative represents the full marked class up to a nonzero constant. The class was already known to be algebraic at this point. We also give rational linear algebra for the **target** along the mixed curve, using [Supplement W](../papers/three-parameters.md). A primitive along that curve remains to be constructed.

## 1. A four-form with a necessary correction in the calculation

Put $M=\prod X_i$, $F=\sum_{i=0}^5 X_i^6-10M$, $q=X_0X_1+X_2X_3+X_4X_5$ and $\Omega=\iota_E(dX_0\wedge\cdots\wedge dX_5)$ for the Euler field $E$. Use a homogeneous vector $B$ of degree 11. The following two identities determine a certificate with integral coefficients and a homogeneous degree-12 polynomial $P$ of 106 terms.
$$
 B(q)=3F^2,\qquad F\operatorname{div}B-2B(F)=q^2P. \tag{1}
$$
Specifically, with $Y=B/q^2$ they give
$$
 d\left(\frac{\iota_Y\Omega}{F^2}\right)
   =\left(\frac{P}{F^3}-\frac6{q^3}\right)\Omega. \tag{2}
$$
The second term in (2) matters. The class on the ambient complement can have a contribution from the complement of the smooth quadric. This term has no residue along $F$ away from $q=0$. Requiring $B(q)=0$ would lose this solution. All projective forms in (2) have weight zero and are horizontal for the Euler field. The divergence identity follows from Cartan's formula.

Here are the data for $B$. Consider pairs $(i,e)$ meaning $X^e\partial_i$. Take orbits by permuting the three coordinate pairs and interchanging the entries within each pair independently. Order the orbits by their lexicographically first exponent at $i=0$, keeping $|e|=11$ with $e_0-e_1\equiv1$, $e_2-e_3\equiv e_4-e_5\equiv0$ modulo six. Sum each orbit **once per distinct term**. The coefficients in this order are

```text
3 0 54 3 3 0 -1 2 0 90 -11 -28 8 0 -26
0 50 -6 0 0 -90 0 0 0 0 3 -5 -40 0 0
```

One way to find the vector is a linear solve for $B(q)=aF^2$ and vanishing of the remainder of $F\operatorname{div}B-2B(F)$ modulo $q^2$, keeping $a$ free. The [checker](../checks/sextic_primitive.py) verifies (1) by exact polynomial division and clears (2) independently of the search.

## 2. Passing to an actual three-form

On $X_0\ne0$ take $N=C/X_0^{25}$, where $C_i$ are degree-20 polynomials with $\sum C_i F_i=X_0^{25}$. For the central $F$ the checker constructs them by repeatedly using
$$
 X^e=\tfrac16 X^{e-5\epsilon_j}F_j+\tfrac53 X^{e-6\epsilon_j+\mathbf1},
 \qquad e_j\ge5,
$$
starting at $X_0^{25}$. Some exponent is always at least five. A cycle of length $l$ is solved by division by $1-(5/3)^l$. Thus $N(F)=1$. For any smooth sextic the same Bézout identity exists since the Jacobian ring ends in degree 24.

Put $T(g)=\operatorname{div}(gN)$ and $\omega=\operatorname{Res}(\Omega/F)$. With residue convention $dF/F$ first, the answer on $F=0$ in this chart is
$$
 \boxed{\quad\beta=-\left.\iota_N d(\iota_N\iota_Y\Omega)\right|_X,\qquad
 d_X\beta=\tfrac12 T^2(P)|_X\,\omega.\quad} \tag{3}
$$
All restrictions in this formula are made after the contractions and derivatives. In particular use the six homogeneous variables until the final substitution $X_0=1$.

To check the formula, let $U=Y+PN/2$ and $\theta=\iota_N\iota_U\Omega=\iota_N\iota_Y\Omega$. Twice lowering the $F$-pole of (2) gives
$$
 W=\frac{\iota_U\Omega}{F^2}+\frac{T(P)\iota_N\Omega}{2F},
 \qquad
 dW=\left(\frac{T^2(P)}{2F}-\frac6{q^3}\right)\Omega .
$$
Here $U(F)=F\operatorname{div}(B)/(2q^2)$. Thus $dF\wedge\iota_U\Omega$ is divisible by $F$, using $dF\wedge\Omega=6F\,dX_0\wedge\cdots\wedge dX_5$. Since $N(F)=1$, $\iota_U\Omega-dF\wedge\theta$ is also divisible by $F$. So $W'=W+d(\theta/F)$ has at most a simple pole along $F$, and so does its derivative. Its residue is $\iota_N(FW')|_X=\iota_N d\theta|_X$. Residue anticommutes with $d$, giving (3). The two pole reductions on the input separately show that the right side represents the restriction of $\operatorname{Res}(P\Omega/F^3)$.

The coefficients of $\theta$ have numerator degree $20+11+1=32$ and denominator $X_0^{25}q^2$. Differentiation gives degree at most 34 over $X_0^{26}q^3$. The final contraction gives degree at most **54** over $X_0^{51}q^3$. On the affine chart $X_0=1$, the coefficients of $T^2(P)$ are polynomial. This is a factored formula, with no numerical integration or unspecified choice of period.

## 3. Identifying the class and combining 18 terms

By (2) the projective residue restricts to zero on $X-(X\cap\{q=0\})$. This uses the residue map for the complement of the smooth divisor $X-\{q=0\}$ in $\mathbf P^5-\{q=0\}$. By the [nodal section calculation](../papers/nodal-quadric.pdf) the supported primitive image lies in the single $(2,2)$ line. In particular there is no undetermined higher-filtration component once the middle moments are matched.

Compute the normalized socle trace of $PX^e$ for each bounded exponent of degree 12. This means taking the coefficient of $M^4$ after Jacobian reduction, with a nontrivial cycle giving zero. The [residue pairing](https://arxiv.org/pdf/1812.03964) on the middle quotient is proportional to this product pairing, with the same constant throughout. The trace at $X^e=M^2$ is **$-4256$**. Dividing by this value reproduces all 1,751 [single-section moments](../checks/hodge_inverse.py).

Next take the six matchings and weights of [the degree-36 product](rational-primitive.md#4-a-starting-denominator-of-degree-36). Permute the coordinate pairs to the matching and multiply the second entry of each pair by the respective phases $(1,\zeta_3^b,\zeta_3^{-b})$. Transform the scalar numerator by substitution and the vector by the corresponding inverse differential on components. This convention compensates the permutation sign on $\Omega$. Average over $b=0,1,2$ and use the weights $1,1,1,-4/3,-1/3,-1/3$. Denote the resulting polynomial by $P_*$ and the product of the 18 quadrics by $Q_0$. With the same normal field $N$ in every term, (3) is linear in $Y$ and $P$. The checker compares the normalized traces of $P_*$ with the [independently specified marked table](../checks/horizontal.py) on all 1,751 bounded basis monomials. They agree, including the non-invariant entries. The phase averages are rational.

Putting (3) over $Q_0^3$ adds $3(36-2)=102$ to the numerator degree. Thus affine three-form coefficients of degree at most **156** suffice for this representative. In the notation of the [affine test](rational-primitive.md#2-a-polynomial-test-on-the-sextic), contraction with each $D_{ij}$ gives the corresponding complementary coordinate three-form up to sign. This gives the same bound on the ten numerators.

There is also a smaller denominator bound without the same degree estimate. Each single section has only ordinary double points, so [local pole reduction](nodal-pole-bound.md#1-the-local-calculation) gives a primitive with denominator $q_i^2$ on the affine chart. Adding those 18 primitives gives denominator $Q_0^2$. The union itself has nonisolated singularities. The explicit third-power bound and the existence of second-power representatives are separate statements.

## 4. Recovering a representative over the mixed curve

Use $(h,b,w)=(1+s,s,0)$ and $F_s=\sum X_i^6-G$ from [W, §§1–3](../papers/three-parameters.md). For a sorted exponent $e$ let $[X^e]$ be the **average** over permutations within each triple. Write
$$
 W_r(e)=r!\operatorname{Res}\frac{[X^e]\Omega}{F_s^{r+1}},\qquad |e|=6r.
$$
Work in the projected summand $E'$ of W. Use the bounded bases there for $r=0,1,2,3$ of sizes $1,10,19,10$. We describe an exact rational recipe for a line representative, with derivative proportional to itself. It relies on the flat marked line established in the argument of W.

Reduce all $1+12+58+188=259$ sorted monomial slots into the 40 bounded coordinates by triangular blocks in pole order. Keep the identity on bounded rows. For each other row choose the first largest $e_j$, put $z=e-6\epsilon_j$ and solve
$$
 6W_r(e)-\sum_{f_j>0}G_f f_j W_r(z+f)=(e_j-5) W_{r-1}(z),
$$
omitting the last term if $e_j=5$. Here $G_f$ denotes a monomial coefficient and indices are sorted within blocks after each operation. Invertibility at zero follows by reduction modulo five. For $i=h,b,w$, compute the connection columns on $r\le2$ by reducing $\sum_f (\partial_iG_f)W_{r+1}(e+f)$. Take partial derivatives before restricting to the mixed curve. Write $L^i_{jk}$ for the block with output $j$ and input $k$, and $L=L^h+L^b$ for the curve direction.

Write $v=(c,b_1,a)$ in the three blocks of sizes $1,10,19$. With primes denoting $d/ds$, solve in this order.

1. Find $a$ in the common kernel of the three $L^i_{32}$, with coefficient at $M^2$ set to $-2128$. The stacked matrix has rank 18 at zero. The factor two from $W_2$ explains the normalization.
2. Solve $L_{21}b_1-\lambda a=-a'-L_{22}a$. The 11 columns are independent at zero.
3. Solve $L_{10}c=-b_1'-L_{12}a-L_{11}b_1+\lambda b_1$. This column is nonzero at zero.

All operations are over $\mathbf Q(s)$, using nonzero minors at zero and ordinary differentiation of the resulting rational functions. Existence for the overdetermined equations follows from W. A flat section of type $(2,2)$ throughout the three-parameter germ satisfies step 1 by transversality in all three directions. After scalar normalization its derivative along the curve is proportional to it. Reading the successive blocks gives steps 2 and 3. The ranks therefore determine its line uniquely near zero, and $c'+L_{00}c+L_{01}b_1+L_{02}a=\lambda c$ follows too.

An explicit input for the pole test is now
$$
 P_s=2\sum a_e[X^e]+F_s\sum (b_1)_e[X^e]+F_s^2 c,\qquad
 \xi_s=\tfrac12 T_s^2(P_s)|_{X_s}\,\omega_s
$$
on the affine chart, with $N_s(F_s)=1$ obtained as in §2 by solving for $X_0^{25}$. For the projective test use the normal field specified in [that test](nodal-pole-bound.md#3-one-homogeneous-linear-system-on-a-hypersurface). To make the actual numerator specialize to $P_*$, the central checker returns a degree-seven vector $H$ and verifies the polynomial identity
$$
 P_*-P_0=F\operatorname{div}H-2H(F).
$$
For each reduction of $W_r(e)$ at $j$, record the vector $-F^{2-r}X^{e-5\epsilon_j}\partial_j/6$ with that step's weight, including the geometric-series factor for cycles. This formula applies for $r=1,2$ since $(r-1)!=1$. The sum gives $H$. Now replace $P_s$ by
$$
 \widetilde P_s=P_s+F_s\operatorname{div}H-2H(F_s).
$$
This adds the exact differential $d(\iota_H\Omega/F_s^2)$ to the ambient form on each fiber. To have the normal field specialize as well, start with the central $C$ and solve for the discrepancy $X_0^{25}-C(F_s)$ using a fixed maximal nonsingular minor at zero of the degree-25 Jacobian multiplication map. The added coefficients vanish at zero. With these choices the affine target itself specializes to (3) summed over the 18 terms.

## 5. What was checked

Run `python3 -B checks/sextic_primitive.py` and `python3 -B checks/marked_residue.py`. The latter uses exact Taylor coefficients through order three at $s=0,5$. Both fibers have smooth Fermat reduction modulo five. It checks every unused equation of the linear solves, all 40 rows of the normalized horizontal equation at both points and the following two lower-pole values.
$$
 c(0)=-4,\qquad c(5)=10957340299074176/635854810339051921 .
$$
At zero the program also reduces the full polynomial $P_*$ **before** sorting, retaining the lower-pole terms, verifies the block symmetries and compares all 30 coordinates with the independent connection reconstruction. The two samples test the implementation. The function-field reasoning depends on W and on the ranks at zero.

No moving $Q_s$ has been found here. A fixed collection of separate quadrics faces the [individual first-order obstruction](moving-class.md). The next target is a coupled solution, with the initial denominator allowed to smooth, and an exact identity on the generic fiber. The [general existence issue](detection-in-families.md) persists even if that particular curve is settled.
