# Two exclusions and a coefficient bound for the diagonal average

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** [Exact checks](../checks/averaged_triples.py) · [Earlier 27 patterns](three-summands.md) · [Invariant generator](invariant-lattice.md)

We work on $X_{10}$ and use the types $abc$ of [the three-summand test, §1](three-summands.md#1-a-pairing-bound-that-permits-cancellations). The target is a **nonzero** class on the invariant primitive Hodge line. Its normalized period functional is $\lambda_0$. The first two exclusions use only the moment and complete intersection calculations. The arithmetic bounds in §§2–3 additionally use the proposed integral results specified there.

## 1. The 120 monomials have image of dimension at least two in each summand

Let $S=\mathbf C[z_1,\ldots,z_6]$, $M=\prod z_i$, $F=\sum z_i^6-10M$, and $J$ the gradient ideal of $F$. Put
$$
K=\operatorname{span}\{m_{ijk}=z_i^3z_j^2z_k\mid i,j,k\ \text{distinct}\}\subset S_6 .
$$
Recall $I_{\lambda_0,6}=J_6+K$ and $h_{\lambda_0}(6)=306$. For a projective complete intersection summand of nonzero primitive class write $B=S/I$ for its period algebra. This is Artinian Gorenstein of socle degree twelve, cut out by six regular forms of degrees at most five, with $J\subset I$ by differentiating the splitting of $F$. Its middle dimension is at most 141.

First $\dim(S/(J+(K)))_{12}=1$. Indeed the degree-twelve monomials divisible by some $m_{ijk}$ vanish. In each remaining monomial with an exponent at least five replace a fifth power of a variable of maximal exponent by $5/3$ times the product of the other five variables. The [finite check](../checks/averaged_triples.py) iterates this rule on all 6188 inputs, detects any loop and finds only zero or a multiple of $M^2$. The value of $\lambda_0$ on $M^2$ is nonzero and it kills the degree-twelve part of the ideal. The code also checks consistency of the ratios on all 28 monomials in the component of $M^2$. If the image of $K$ in $B_6$ vanished, the top functional of $B$ would be proportional to $\lambda_0$, contradicting the different middle dimensions.

Now suppose the image is spanned by $e\ne0$, and write $m_{ijk}=a_{ijk}e$ in $B_6$. Choose $a_{ijk}\ne0$ and let $T=B/(0:e)$. The following equalities in $T_1$ follow by multiplying the monomials by one variable.
$$
a_{ijk}z_j=a_{jik}z_i,\quad
a_{ijk}z_k=a_{ikj}z_j,\quad
a_{ijk}z_l=a_{ijl}z_k\quad(l\notin\{i,j,k\}).
$$
Thus $\dim T_1\le1$. In the one-variable case the restrictions of the six defining forms cannot all vanish since they have no common projective zero. At least one kills a power of degree at most five. In either case $T_6=0$, contradicting the perfect degree-six pairing of $B$ with $e$. This proves the claimed lower bound.

For any triple with nonzero coefficients the earlier radical bound gives
$$
2\ \le\ \dim\operatorname{im}(K\to B_{i,6})\
\le\left\lfloor\frac{\sum_j h_j(6)-306}{2}\right\rfloor
$$
for each summand. The right side is zero for $222+222+233$ and one for $123+223+333$. These are the only two of the previous 27 patterns removed by this test. **25 patterns remain open**, including $333+333+333$.

## 2. A restriction on sums and conjugate traces

Use the proposed generator $A$ of [the integral invariant lattice](invariant-lattice.md) with $A^2=16416$. We now also use the normalization from [Supplement T, §3](../papers/formal-lift.md#3-removing-the-degree-cutoff). For an integral surface cycle $Z$ of degree $d$ the diagonal average of its primitive part is
$$
P[Z]=n(Z)A/144,\qquad n(Z)\in\mathbf Z,\qquad n(Z)\equiv d\pmod2 .
$$
Indeed $16416/144^2=19/24$, and the sign is fixed by the choice of $A$. The saturation argument alone does not give this formula for individual projections. By the [complete intersection norm bound](ci-descent.md#4-a-bounded-arithmetic-test-for-a-new-cubic-candidate), $|n(Z)|\le11$ for every projective complete intersection on $X$. Swapping partners in a defining pair reverses the primitive class. We may always start with smaller degrees in the pairs and signed coefficients.

Suppose $\sum c_i[Z_i]_{\rm prim}$ is a nonzero invariant class, $c_i\in\mathbf Z$. The integral class $\sum c_i[Z_i]$ is itself invariant, so saturation forces
$$
6\mid\sum_i c_i d_i,\qquad
\sum_i c_i n(Z_i)=144u\quad\text{for some }0\ne u\in\mathbf Z .
$$
Consequently $\sum |c_i|\ge14$. In particular no sum of at most thirteen projective complete intersections with unit weights, including an unweighted sum of conjugates, can have a nonzero primitive part wholly on this line. This statement concerns the sum **before** applying the diagonal projector. It allows individual classes to have nonzero projection.

## 3. A finite bound for three arbitrary coefficients

Suppose a triple gives the target up to a nonzero scalar, allowing complex coefficients. Two terms could have middle rank at most $282<306$. Therefore the three primitive classes are independent. They and $A$ are rational Betti classes, so the coefficients after fixing target $A$ are unique and rational. Clear denominators and divide by their common gcd to get a primitive integer vector $c$, up to simultaneous sign. By §2 the target multiple is then integral.

Set $y_i=[Z_i]_{\rm prim}-n_i A/144$ with $n_i=n(Z_i)$. These three residual vectors span a two-dimensional space and every pair is independent. Indeed the kernel of projection off the line in the three-dimensional span is exactly the line, and its coefficient vector has no zero coordinate. Hodge–Riemann gives a positive definite pairing on the real primitive $(2,2)$ space. The scaled Gram matrix has entries
$$
G_{ij}=24(y_i\cdot y_j)=24[Z_i]\cdot[Z_j]-4d_i d_j-19n_i n_j .
$$
The diagonal is known since the self-intersection of type $abc$ with $d=abc$ is $d(ab+ac+bc-6(a+b+c)+36)$. The off-diagonal entries lie in specified residue classes modulo 24. Write the diagonal as $a,b,c'$ and the off-diagonal as $d,e,f$ in positions $12,13,23$ respectively. The strict pair minors bound all three off-diagonal entries. The determinant equation is
$$
af=de\pm\sqrt{(ab-d^2)(ac'-e^2)} .
$$
Enumerate $d,e$, test the square and solve for $f$. Divide the nonzero cofactor vector $(df-be,de-af,ab-d^2)$ by its gcd to recover the primitive relation. Apply both congruences and the nonvanishing in §2.

For $3\mid d_i$ one may reverse the primitive sign at fixed degree in this numerical test, replacing the lift by $(d_i/3)H-[Z_i]$ and reversing the corresponding coefficient. This preserves all required integrality and norms. For the other degrees the enumeration includes both signs. The numerical lifts need not be effective. The script orders indices only within repeated types.

The minimum possible $\max_i|c_i|$ in this arithmetic test is **seven**. Only $223+223+223$ and $223+333+333$ attain it among the 25 patterns. For example the first allows $(n_1,n_2,n_3)=(8,8,10)$ with diagonal $(1088,1088,404)$, off-diagonal $(-1024,-368,160)$ and relation $(7,6,4)$, giving $u=1$. These numbers are a consistency example. No corresponding surfaces have been constructed. Every one of the 25 patterns passes some numerical test case, so further exclusions need additional input.
