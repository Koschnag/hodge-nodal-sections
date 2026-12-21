# Construction log and next search on the coefficient-ten sextic

**21 December 2026 · AI-assisted, unrefereed.** The run started from [a0adf34](https://github.com/Koschnag/hodge-nodal-sections/commit/a0adf34eeaaef7d01799825be327b9cccb685448). The original allocation and the coefficient formulas are retained below for reproducibility.

## Results and restart point

* [AA](../papers/dihedral-exclusion.md) closes the dihedral cubic search over $\mathbf C$ in the draft. The two five-variable systems and one determinant cover all ten axis partitions without a rank assumption. The usable primes were 839 and 3329. The 2311 boundary test failed. A cyclically stable span without reflection symmetry is still open.
* [AB](../papers/split-minimum.md) constructs 135 distinct planes representing **one third** of the old class in cohomology. It proves saturation with the ambient class and minimality within integral plane sums on that primitive line. The proof classifies all 1296 split planes. A single set of 27 coordinate graphs fails the first derivative test. Every reduced minimizing union has an embedded obstruction. No surface on the target has been constructed.
* [AC](../papers/split-incidence.md) narrows the reduced plane complete intersections of equation degrees at most three to three cubics and $n=1$ up to sign. All three residual degree-18 populations failed the incidence test.

```sh
python3 -B checks/split_minimum.py
python3 -B checks/split_incidence.py
python3 -B checks/dihedral_exclusion.py
```

### First search to run next

Seek a **mixed** class at $3i$ supported on graphs from different coordinate systems. A union of planes can serve as a starting point for the complete-intersection route below only if its whole class stays Hodge. The following finite search focuses on reduced unions with a nonzero averaged primitive class. It does not cover irreducible or nonreduced surfaces.

1. Enumerate the graph matrices by `frames()` in [split_minimum.py](../checks/split_minimum.py). For computation in characteristic zero retain the permutation, phase, sign and triangle in §3 of AB. Work over $\mathbf Q(i,\sqrt3)$. Retain each cube-root orbit label and the five signed coordinates of AB. Seek an indicator vector of degree $D=d_1d_2d_3$ for $1\le d_j\le3$ and with the sum of the five-vectors equal to $(n,n,n,n,n)$. An odd permutation allows $n>0$. Require $D\equiv n\bmod 2$ and $D>5n$ by AB for a reduced embedded lift. Here the bound on the $d_j$ defines the first search window. It does not assume that complementing a factor preserves a plane decomposition.
2. Start at $D=27$ with $n=1$. Use `populations(n,(27-5*n)//2)` and the `Table` class in [split_incidence.py](../checks/split_incidence.py). Require six line neighbors, twelve point neighbors and eight disjoint neighbors for every selected plane. Count a line shared by several planes once per neighbor. For each graph $L$ use [S](../papers/split-transport.md) to compute the column indexed by the 462 sextics $P$ with entries $\det(L)\tau(P(x,Lx)H(x,Lx))$, where $H=6iU+18M$. Seek subsets with zero column sum. Reduce at good primes to reject impossible subsets, and verify survivors in the number field. Use the character decomposition of $H_3$ to separate the systems. A partial enumeration cannot certify nonexistence.
3. For each survivor compute the saturated ideal of the union. Test the minimal generators, codimension, multiplicities and the identity $F_{3i}=\sum a_j b_j$. Verify the derivative in the six-form ideal and the nonzero pairing. Determine the full flat Hodge subspace by connection equations before applying a variational theorem. Single derivatives are exclusion tests.
4. A separate route uses the class $\gamma_a=[\Gamma]+a h^2$ of degree $135+6a$. Its square is $5103+270a+6a^2$ and the rank stays 423. Thus the reduced dimension for the pairs below is $\chi(F)-2340-135a-3a^2$. For a concrete candidate first compute the Hilbert polynomial and this number, then the actual obstruction and semi-regularity maps. The numerical test alone gives no pair. The reduced union (1) of AB is obstructed.
5. Keep the original-coordinate verifier for a direct asymmetric or cyclic cubic construction. A positive identity on $X_{10}$ would settle the specific algebraicity test. The general problem still needs the reduction in [B](../papers/simultaneous-equivalence.md) or another argument covering arbitrary smooth projective varieties.

## What counts as a win

Work over $\mathbf C$ on $X_{10}\subset\mathbf P^5$ with
$$
F_{10}=\sum_{j=0}^5 X_j^6-10\prod_{j=0}^5 X_j .
$$
**First choice.** Produce six cubic forms over an explicit number field with
$$
F_{10}=g_1h_1+g_2h_2+g_3h_3 . \tag{1}
$$
This has a short independent verification. The six cubics cannot vanish at a common projective point because that point would be singular on $X_{10}$. They form a regular sequence. Thus $V(g_1,g_2,g_3)$ is a complete intersection surface of degree 27 on $X_{10}$, counted with its scheme multiplicities. By [J](../papers/fermat-five.md) its intersection signal $D_5=2\deg(S_5\cdot T)-9\deg S$ is odd and its invariant primitive projection is nonzero. Verify that implication separately from the coefficient identity. See [M](../papers/four-symmetry.md) for the equivalent Gram formulation.

**Other acceptable win.** An algebraic cycle with nonzero projected class, proved directly or by transport as below. The full Hodge conjecture still requires a general argument. [B, §2](../papers/simultaneous-equivalence.md) records the quantifier over all varieties. Do not start that argument by assuming an algebraic representative.

## Why these two approaches

* The three-parameter construction in [W](../papers/three-parameters.md) identifies a local Hodge locus in the draft. It does not construct an algebraic surface. The line approach has zero total contribution by [Y](../papers/line-exclusion.md). [Z](../papers/conic-exclusion.md) settles the marked conic component and its translates. Other conics remain possible. Repeating those searches is low priority.
* The direct search below uses a five-cycle on five coordinates and an even reflection. [M](../papers/four-symmetry.md) excludes a larger four-coordinate permutation symmetry. [Q](../papers/cubic-reduction.md) excludes a specific kind of integral reduction. AA gives the separate dihedral obstruction.
* [Zheng, Theorem C and Example 1.1](https://hexagonmath.org/pdf/2612.04681v1#page=3) distinguishes very general parameters from the volume class on every smooth sextic. The latter is a tensor on the fifth power. It does not supply our surface at $\psi=5/3$.
* [Bae, Kool and Park, Corollaries 4.28 and 5.14](https://arxiv.org/pdf/2208.09474#page=89) offer a second route through a semiregular complete intersection on the split fiber. This has a precise additional condition on the **whole** class. The split rank check below matters for choosing the right input.

## Original four-hour allocation

These were the proposed time limits. The determinant method in AA supersedes the rank-by-rank schedule. Stop early for a verified positive identity. Preserve each exact input and the last completed calculation before switching.

| Elapsed time | Work | Evidence to keep |
| --- | --- | --- |
| 0–15 min | Rebuild the 62 equations, run controls, assign a construction pass and a separate verification pass. | Revision, tool versions, emitted JSON digest and exact control results. |
| 15–65 min | Use the distinguished partition below. Start with the rank-three branch, then the proportional rank-four branch. Eliminate linear unknowns exactly. | Pivot minors, saturation conditions, residual equations, and any exceptional branches. |
| 65–135 min | Handle independent quadratics for the distinguished partition. Start the mixed partition from the same formulas. | Coefficients in explicit fields, branch ledger and exact substitutions. |
| 135–185 min | Finish promising branches. Try finite fields to choose pivots and find candidate seeds. Lift surviving seeds only when all residual equations are tracked. | A candidate over a number field or precise surviving equations. Record each nonzero denominator. |
| 185–220 min | If no viable direct candidate remains, run the split-fiber test below on a bounded list of new mixed complete intersections. If a candidate exists, use this time for exact reconstruction. | Either a geometric candidate with its first-order test or the first failing coefficient on each proposed construction. |
| 220–240 min | Independent replay in original coordinates, proof audit and a restart packet. | Exact witness or a scoped negative result, open branches, next command and resource use. |

After three attempts on the same branch without a new verified equation, a smaller unresolved system or a candidate, move to the next branch. If a branch hits a resource limit, save it as unresolved. A negative result for the whole chart requires every rank stratum, including zero pivots, to be covered in characteristic zero.

## Reproduce the original inputs

From the repository root, with the Python dependencies installed, run

```sh
python3 -B checks/gram_witness.py
python3 -B checks/dihedral_start.py
python3 -B checks/split_planes.py
python3 -B checks/split_preflight.py
python3 -B checks/dihedral_start.py --emit > dihedral.json
```

The [generator](../checks/dihedral_start.py) writes all 62 rows. Each entry `[m,x,y]` contributes $mxy$ to the left side of its row. Exponents are in the declared coordinate order. The generator expands the Fourier substitution independently in the fifth cyclotomic ring at all 462 sextic positions. It also tests the left-hand products on the Fermat control. The finite computations are preliminary checks. AA now excludes solutions in this chart.

## Direct construction in two branches

### The symmetry and the target

Let $\zeta$ be a primitive fifth root of unity. Set
$$
X_j=r+\sum_{a=1}^4\zeta^{ja}y_a\quad (j=0,\ldots,4),\qquad X_5=v.
$$
The reflection $\rho$ interchanges $y_1,y_4$ and $y_2,y_3$. Weight is the sum of the $y$ indices with multiplicity modulo five. Call total degree in the four $y$ variables the moving degree. Try
$$
F_{10}=AB+C\,\rho(C)+D\,\rho(D) .\tag{2}
$$
Here $A,B$ are reflection-invariant weight-zero cubics, and $C,D$ have weights one and two. AA proves that this chart covers every stable span for the specified group. Other symmetry groups remain open.

The four input spaces have dimensions $10,10,11,11$. The target has $7,0,10,8,15,12,10$ equations in moving degrees zero through six. Indeed the sixth powers select weight zero, and the product of the first five coordinates is the determinant of the circulant with entries $w_{i-j\bmod5}$ for $w=(r,y_1,y_2,y_3,y_4)$. Only one row per reflection orbit is needed. A positive control at coefficient zero comes from $U_j$, the weight-$j$ part of $(r+\sum y_a)^3$. Take $A,B=v^3\pm\sqrt{-5}U_0$ and $C,D=\sqrt{10}U_1,\sqrt{10}U_2$.

### Why ten partitions reduce to two

On $y=0$ the two binary factors $A_0,B_0$ can be made monic in $v$ by reciprocal scaling. Their product is
$$
v^6-10vr^5+5r^6 .
$$
For $b=(5+\sqrt5)/2$ put
$$
a_b(v,r)=v^3+(5-2b)v^2r+bvr^2-br^3 .
$$
The distinguished partition is $a_b a_{5-b}$. For the mixed branch choose a root $\alpha$ of $a_b(t,1)$ and a root $\beta$ of $a_{5-b}(t,1)$. Exchange the linear factors $v-\alpha r$ and $v-\beta r$ by exact division. Retain the field equations for these roots.

Here is the orbit argument. The sextic in $t$ is Eisenstein at 5 and has discriminant $2979200000$. Its Galois group is transitive and preserves the unordered pair of triples by the displayed factorization. At 31 the squarefree factorization has degrees $1,1,1,3$, verified by the generator. The Frobenius cycle type gives a three-cycle on one triple fixing the other pointwise. Transitivity supplies a conjugate three-cycle on the opposite triple. They act transitively on the nine ways to exchange one root from each triple. Equations (2) in Fourier coordinates have rational coefficients, including the reflection. Exchanging $A,B$ is harmless. Hence the existence question over the algebraic closure has two branches. For a finite certificate, solutions of an algebraic system over a number field can be sought over its algebraic closure.

### Linear elimination before the nonlinear search

Write $C=q_1(r,v)y_1+\cdots$ and $D=q_2(r,v)y_2+\cdots$, where $q_i$ are binary quadratics. On binary forms use coefficients in ascending powers of $v$.

1. **Moving degree two.** For each of $y_1y_4,y_2y_3$ solve
   $$
   A_0 B_{2,j}+B_0 A_{2,j}=H_2-q_j^2,\qquad H_2=150r^4+50vr^3.
   $$
   Here $A_{2,j},B_{2,j}$ are linear in $r,v$. The four columns $rA_0,vA_0,rB_0,vB_0$ are independent by coprimality. With $\ell$ their one-dimensional annihilator, require $\ell(q_j^2)=\ell(H_2)$. This level is nonzero. Eliminate eight variables, keeping the two scalar equations.
2. **Moving degree three.** For each of the two reflection orbits the linear columns, up to order, are
   $$
   A_0,\ B_0,\ rq_1,\ vq_1,\ rq_2,\ vq_2
   $$
   with the same right side $H_3=300r^3-50vr^2$. The two six-variable sets are disjoint. Call the column rank $s$. Independent $q_1,q_2$ give $s=4$. If they are coprime their linear multiples fill the binary cubics. With a common linear factor their multiples span the three-dimensional space divisible by that factor, and at least one of $A_0,B_0$ is outside it. Proportional quadratics require $q_2=\pm q_1$ by step 1. Independent sign changes of $C,D$ allow $q_2=q_1$.
3. **Exceptional case first.** A consistent rank drop forces $s=3$, because $A_0,B_0,H_3$ are independent. If $L$ annihilates these three cubics, solve $L(rq)=L(vq)=0$ for the single projective direction $q$. Scale using step 1. The generator checks the required nonvanishings at the split prime 839 on **all ten** partitions. All six roots reduce distinctly, so the nonzero minors and the two nonzero quadratic evaluations persist in characteristic zero. For the distinguished rank-three branch start directly with
   $$
   q_1=q_2=\sqrt{76/34385}\,(325r^2-110rv+134v^2).
   $$
   The checker uses $L=(-2,-12,-5,25)$ and $\ell=(9,11,1,-5,25)$ and verifies the direction and scale exactly. In degree three retain six free coefficients in this case, or four when $s=4$.
4. **Moving degree four.** The eight remaining coefficients of the pure $y$ cubics of $C,D$ appear linearly. On five monomial orbits the numbers of columns are $1,1,2,2,2$ in some order. A two-column orbit uses $q_1,q_2$, up to factors one or two. The rank is eight when they are independent and five when proportional. Keep every compatibility equation. In the independent case choose charts for the nonzero two-row minors. In the proportional case retain three free coefficients.
5. **Moving degrees five and six.** Impose all 22 equations and back-substitute into every earlier row. Before the remaining compatibility tests the independent case has at most $4+4=8$ free parameters. The proportional rank-four case has at most $2+4+3=9$. The exceptional rank-three case has at most $0+6+3=9$. These counts describe the search space, without asserting that any solution exists. Use exact arithmetic in Singular, Sage or equivalent software. For each chart keep both the inverted minors and the rank-drop cases. A finite-field point or a floating-point residual is a lead. It cannot certify (1).

### Independent acceptance test

Undo the Fourier transform with $r=\sum_{j=0}^4X_j/5$ and $y_a=\sum_{j=0}^4\zeta^{-ja}X_j/5$. Use one number field for every coefficient. Save a JSON object with exactly two keys.

* `modulus` is the monic irreducible polynomial in ascending powers of the field generator, for example `[1,0,1]` for $\mathbf Q(i)$.
* `cubics` is a list of six sparse objects in order $g_1,h_1,g_2,h_2,g_3,h_3$. A key such as `"210000"` denotes $X_0^2 X_1$. Its value is a nonempty list of rational coefficients in ascending powers, with length at most the field degree. Use integers or quoted fractions.

Run `python3 -B checks/gram_witness.py candidate.json`. The [checker](../checks/gram_witness.py) multiplies the original forms in the number field and checks all 462 positions at coefficient ten, independently of symmetry. Running it with no file checks a Fermat example, the missing product at ten and a perturbed coefficient. A second pass should verify smoothness, the complete-intersection argument, the odd-degree detector and the input interpretation. Do not execute code supplied inside a candidate.

## Backup route through the split fiber

Use [R](../papers/horizontal.md) with $F_u=\sum X_j^6+(u^2-1)U-(u^3+9u)M$, $u_*=3i$ and endpoint $1$. Write $c_*=[\widetilde Z]-(405/6)h^2$ for the primitive component of the graph sum in [S](../papers/split-transport.md). The following preliminary tests narrow the search.

* [The split calculation](../checks/split_preflight.py) independently evaluates the tangent rank at $3i$. Starting with the 31 middle values checked by S up to scale, apply the ternary Jacobian relations to 148 invariant exponents in degree twelve. The matrix of $L(X^eX^f)$ on degree-six monomials has rank **423** both before and after restricting to the 426 basis terms. In particular this is a computation on the correct fiber.
* For a complete intersection $S=V(a_1,a_2,a_3)$ with $F_{u_*}=\sum a_j b_j$ and $1\le d_j=\deg a_j\le5$, all six forms are regular by smoothness. The tangent rank of $[S]$ is at most the degree-six dimension of the quotient by the six forms. Indeed each variation in their degree-six ideal comes by varying the factors and keeps the class Hodge to first order. The quotient dimension is the coefficient of $t^6$ in $\prod_j(1+\cdots+t^{d_j-1})(1+\cdots+t^{5-d_j})$, at most **141**. Since the ambient class contributes zero to the period form, such a surface cannot have class $\lambda c_*+a h^2$ with $\lambda\ne0$. Seek a mixed class, with additional primitive components.
* There is a second warning about dividing the graph sum. Two planes on the characteristic-five Fermat fiber meet the reduction of $\widetilde Z$ with intersection numbers 63 and 66. The matrices and multiplicity counts are in the checker. For any **integral algebraic cycle** of class $\lambda c_*+a h^2$ on the split fiber, spread out and specialize as in J. The ambient contributions on the two planes agree, hence $3\lambda$ is integral. AB realizes the limiting denominator three. In particular $c_*/27$ cannot be repaired by any ambient correction. For the unscaled class $\gamma=[\widetilde Z]$, [Bae–Kool–Park, Theorem 4.6](https://arxiv.org/pdf/2208.09474#page=8) gives reduced dimension $n-\gamma^2/2+\rho_\gamma/2=n-22752$ with $n=\chi(F)$ for their pairs. The square is 45927. A nonnegative value would still require an actual object and a proof of semiregularity or nonzero reduced virtual cycle.

**Task for this route.** Take new complete intersections on the split fiber outside the single-coordinate-system search excluded in AB. Verify the three equations and the decomposition of $F_{u_*}$. Test
$$
6iU+18M\ \in\ (a_1,b_1,a_2,b_2,a_3,b_3)_6 .
$$
This is the derivative of the family at $3i$ and the linear test for deforming the factorization. Next require $\langle[S],c_*\rangle\ne0$ using intersections or the [residue formula of Villaflor Loyola, Theorem 1.1](https://arxiv.org/pdf/1812.03964#page=1). For a survivor prove that its **entire** class extends to a rational Betti horizontal section of type $(2,2)$ on the smooth base, or on a connected finite étale cover containing points above both endpoints. Use an exact Gauss–Manin invariant subspace calculation or a checked algebraic solution. Finitely many Taylor coefficients alone do not prove this.

A complete intersection on this smooth Calabi–Yau fourfold has semiregular ideal by [Bae–Kool–Park, Corollary 4.28](https://arxiv.org/pdf/2208.09474#page=89). Given the stated horizontal extension, [Corollary 5.14 and Definition 5.11](https://arxiv.org/pdf/2208.09474#page=107) give algebraicity on the other fibers. On a cover, average the transported classes over the sheets. Their pairing with $c_u$ is constant on the connected cover and nonzero. Project the average to the one-dimensional space of global fixed sections of the summand in R. This preserves that pairing. The resulting section is proportional to $c_u$ and projects nontrivially at $1$ by R and S. Algebraicity at $1$ is preserved by the geometric averages. This proves the conditional implication. No mixed survivor is supplied here.

## Dispatch prompt

> Read AA, AB and AC before searching. On the split sextic enumerate the remaining degree-27 configurations for $n=1$. Prove completeness of any symmetry reduction. Use the exact line, point and disjointness constraints to prune the search, then the full first derivative and the saturated ideal. Record every residual case. For a surviving complete intersection check the whole flat class along R. Keep a direct cubic witness in the original coordinates if one is found. A separate reviewer should try to falsify each implication. No numerical approximation, finite Taylor test or mere equality of transported cohomology classes certifies an algebraic surface on the target.
