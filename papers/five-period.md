# Supplement K. A degree bound turns two 5-adic congruences into a norm formula

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** The conclusion is conditional only on the stated geometric input, a surface on the fixed fourfold. The calculation does not prove that a nonzero projected class lifts from characteristic five.

**Follow-up.** [Supplement T, §3](formal-lift.md) removes the degree bound using a different argument.

## 1. Statement

Use $X,Y,T,U,P,e_0,e_1,e_2$ as in [Supplement J](fermat-five.md). Let $S$ be an integral surface on $X_{\mathbf C}$ of degree $d\le10^{15}$. Put $v=P[S]$ and $D=D_5(S)=2\deg(S_5\cdot T)-9d$. Write its projected specialization as $x e_0+y e_1+z e_2$.

**Proposition.** There is an integer $m=D/3$. For some signs $\epsilon,\eta\in\{1,-1\}$,

$$
(x,y,z)=\frac{m}{36}(2,5\epsilon,\eta),\qquad
q(v,v)=\frac{19D^2}{1944}=\frac{19m^2}{216},\qquad m\equiv d\pmod2 .
$$

Thus $\deg(S_5\cdot T)$ is divisible by three. If one such surface has $D\ne0$, its specialization fixes the sign pair for **all** projected algebraic surface classes on this fourfold, by one-dimensionality. In that event the norm identity holds for all rational surface cycles without a degree bound, by linearity of the class and of $D$. This argument by itself does not give a surface with $D\ne0$.

For example, the [marked conic surface](../archive/continuation/notes/Gradintervall.md) lies in the degree range using the archived bound $54864$. It remains necessary to specialize the correct component, with multiplicities, and compute its intersection. Specializing the entire incidence scheme would not perform that step.

## 2. Periods of a projected cycle

Write the pencil as $F_k=\sum X_i^6-kM$ with $M=\prod X_i$. The coefficient $k$ equals six times the parameter used in G. We work over $\mathbf Q_5$ with degree-four cohomology **before** the Tate twist. By [Supplement I, §5](odd-tensors.md) a rational cycle defined over $\mathbf Q$ represents $v$. Its specialization gives a crystalline class $v_0$ with Frobenius eigenvalue 25. This use of descent permits working on the unramified base irrespective of the initial field of definition of $S$.

The coordinates in J also describe $v_0$ in crystalline cohomology. For detail, on the lifted Fermat fiber consider the operator $g$ multiplying $y_0$ by a primitive sixth root. The five characters occur with multiplicity one, by the residue calculation below. Frobenius permutes them by inversion over an extension containing $\mu_6$, by functoriality and the fifth-power action on the automorphisms. Here we extend the **linear** Frobenius of the space over $\mathbf Q_5$ by scalars. Thus the eigenvalue-25 space has dimension at most three. The three algebraic classes in J are in that space and their intersection matrix is nonsingular. Their pairings with $v_0$ agree with the numbers in J by compatibility of cycle classes with products, trace and specialization. The same applies to the change of sign on $y_0$. This argument requires no identification between the full étale and crystalline spaces by means of algebraic cycles.

Identify the cohomology of the two lifts at $k=0,10$ by crystalline comparison over their common reduction. The class $v_0$ transports horizontally to the de Rham cycle class at 10 and hence lies there in $\operatorname{Fil}^2$. The inputs are smooth proper comparison in families and the compatibility for specializations of cycles. See [Maulik–Poonen, Theorems 4.16 and 4.21, the diagram before Conjecture 9.2 and the proof of Theorem 9.11](https://arxiv.org/pdf/0907.4781#page=12) and [Costa–Sertöz, §§2.1.2–2.1.4](https://arxiv.org/pdf/2003.11037#page=7). Explicitly, on the formal disk $k=5t$ the reduced family is constant. The convergent isocrystal there is pulled back from the central fiber. Its constant sections correspond to horizontal sections for the Gauss–Manin connection. The hypersurface is smooth throughout this disk since $6$ and $6^6-k^6$ are units. Only rational comparison and the necessary filtration condition are used. No integral Griffiths basis assertion at small $p$ and no converse to the lifting condition are required.

Write $\Omega$ for the projective volume form and set

$$
w_j(k)=j!\operatorname{Res}\frac{M^j\Omega}{F_k^{j+1}},\quad w_j=w_j(0),\quad b_j=q(v_0,w_j).
$$

The first five $w_j$ form a basis on the primitive invariant part at zero. In the Fermat Jacobian ring the allowed exponents are $0,\ldots,4$, and invariance forces all six to be equal. The character of $g$ is the $(j+1)$-st power up to inversion. The Gauss–Manin derivative of $w_j(k)$ is $w_{j+1}(k)$. At zero Griffiths reduction gives

$$
w_{5+6r}=0,\qquad
w_{j+6}=\left(\frac{j+1}{6}\right)^6 w_j\quad (j\ge0).
$$

Indeed each reduction by the partial derivative $6X_i^5$ reduces the exponent by six, with the pole-order denominator canceled by the factorial normalization. The exponent 5 gives derivative zero in the numerator on reduction. See also [Pancratz–Tuitman, §3](https://arxiv.org/pdf/1307.1250#page=8).

The only possible nonzero pairings at zero are $q(w_j,w_{4-j})=(-1)^j C$ for a common $C\ne0$. Opposite characters are necessary, and the alternating signs follow by differentiating $q(w_j(k),w_{3-j}(k))=0$ for $0\le j\le3$ by filtration orthogonality. Therefore the squared contributions from the character spaces of orders two, six and three respectively are

$$
6x^2=b_2^2/C,\qquad 3y^2=2b_0b_4/C,\qquad 15z^2=-2b_1b_3/C .
$$

Here $e_0$ has character of order two. On its orthogonal complement the sign change $g^3$ separates the order-six and order-three pairs as in J. In the following we may assume $v\ne0$. Then $x\ne0$ by J and we divide all $b_j$ by $b_2$ so that $b_2=1$.

## 3. Frobenius coefficients and transport

For $0\le j\le4$ use the units

$$
\alpha_j=\left[
\sum_{r\ge0}\left(\frac{j+1}{6}\right)_r
 \sum_{i=0}^r\frac{5^i}{(j+5i)!(r-i)!}
\right]^6
$$

with rising factorial. [Pancratz–Tuitman, Definition 4.1 and Theorem 4.3](https://arxiv.org/pdf/1307.1250#page=15) apply to the central diagonal hypersurface with ambient dimension five, degree six and all coefficients one. The two exponent vectors in their notation have constant entries $j$ and $4-j$. The outer index condition becomes $m'=j+5r$. Their six factors agree, giving the sixth power above. The factorials cancel in our basis. Their $5^{-1}F_5$ on the complement corresponds by residue to Frobenius on the primitive hypersurface, because the complement has the extra Tate factor. Consequently

$$
\varphi w_j=(-1)^{5-j}5^{4-j}\alpha_j^{-1}w_{4-j}.
$$

Since $\varphi v_0=25v_0$ and the pairing scales by $5^4$, we obtain

$$
b_0=c_0b_4,\quad b_1=c_1b_3,\qquad
c_0=-25/\alpha_0,\quad c_1=5/\alpha_1.
$$

For $h=0,1$ the periods against $w_h(10)$ vanish since these forms lie in $\operatorname{Fil}^3$. Their Taylor expansions along the horizontal class give two rows $\sum_{j=0}^4 t_{hj} b_j=0$, where

$$
t_{hj}=\sum_{\substack{r\ge0\\6r+j\ge h}}
\left(\left(\frac{j+1}{6}\right)_r\right)^6
\frac{10^{6r+j-h}}{(6r+j-h)!}.
$$

The series converge on the indicated disk. This also follows directly from the valuation estimate below. Dividing row $h$ by $5^{2-h}$, the augmented row in the unknowns $b_3,b_4$ is

$$
5^{h-2}\bigl(t_{h3}+c_1t_{h1},\ t_{h4}+c_0t_{h0},\ -t_{h2}\bigr).
$$

## 4. Verified finite precision

[The exact rational checker](../checks/five_period.py) sums the Frobenius expression through $r=100$. For precision 64, [Pancratz–Tuitman, Proposition 4.10](https://arxiv.org/pdf/1307.1250#page=19) gives a sufficient cutoff in $m'$ of at most $\lceil25(64+3+4)/4\rceil-1=443$. The proof there bounds the omitted summands individually. The computation checks that all $\alpha_j$ are units and reduces them modulo $5^{60}$. In the scaled rows replacing these units by their residues preserves that precision. In row zero the $c_1$ term is multiplied by $t_{01}$ divisible by 5, and the $c_0$ term already carries 25. Row one loses only one factor of 5.

For transport use $0\le r\le15$. With $n=6r+j$, the term after row division has valuation at least $3(n-h)/4-2$, since $v_5(a!)\le a/4$ and the rising factorial is integral at 5. This exceeds 60 for $r\ge16$. All finite sums are taken as rational numbers before modular reduction. The two scaled rows modulo 5 are

$$
\begin{pmatrix}2&4&3\\1&0&3\end{pmatrix}.
$$

The minor is a unit. Solving modulo $5^{60}$ gives

$$
2b_0b_4\equiv25/8,\qquad -2b_1b_3\equiv5/8\pmod{5^{60}}.
$$

These are congruences. We next use the small height of the rational geometric input to deduce equalities for that input.

## 5. Integral coordinates and a geometric bound

Put $R=19440$ and $(A,B,C')=R(x,y,z)$. All three are integers. Indeed the three pairings with $a,b,c$ of J have denominators dividing $1296$ by the explicit average and the hyperplane correction for an integral cycle. Apply the basis change in J and divide by $6,3,15$ respectively. In particular $A=15\cdot1296q(v_0,a)$ is divisible by 5. Taking ratios of the three contributions in §2 and using §4 gives

$$
4B^2-25A^2\equiv0,\qquad 4{C'}^2-A^2\equiv0 \pmod{5^{60}}.
$$

For the second congruence, $5(4{C'}^2-A^2)=(-16b_1b_3-5)A^2$. Divisibility of $A$ by 5 compensates for division by 5.

**Bounding the self-intersection even for singular surfaces.** Blow up $S\times S$ along its diagonal with exceptional Cartier divisor $E$. Use $H=h_1+h_2$ on the blowup. The ambient diagonal minors generate its ideal before blowing up, after twisting by $(1,1)$. Thus $H-E$ is globally generated. Set $a_i=\int H^{4-i}(H-E)^i$. These integers are nonnegative and nonincreasing by effectiveness of $E$ and global generation of both factors. Since $E$ pushes to zero and $-E^2$ pushes to the diagonal with multiplicity one by generic smoothness of $S$,

$$
a_0=a_1=6d^2,\qquad a_2=6d^2-4d .
$$

Pull back the regular embedding $\Delta_X\subset X\times X$ along $S\times S\to X\times X$. By the refined intersection formula the square of $S$ is the degree-zero part of $c(T_X|_S)\cap s(\Delta_S,S\times S)$. The Segre class is obtained by pushing forward $E-E^2+E^3-E^4$. This uses the actual normal cone of the possibly singular diagonal of $S$. See [Fulton, *Intersection Theory*, §§4.2 and 6.1](https://doi.org/10.1007/978-1-4612-1700-8) and [Aluffi, §2](https://www.math.fsu.edu/~aluffi/papers/2018NObaSc.pdf#page=4). Since $c_1(T_X)=0$ and $c_2(T_X)=15h^2$, we get

$$
S^2=15d-\int E^4
=15d-a_0+4a_1-6a_2+4a_3-a_4
\le6d^2+23d .
$$

On this fourfold the middle Hodge classes split into the hyperplane square and primitive $(2,2)$ classes. The form is positive definite on this real space by Hodge–Riemann. The projection is orthogonal. Thus $q(v,v)\le S^2\le29d^2$. For a complex surface one can preserve the degree and the integral class under the spread used in J. The self-intersection bound can be applied to the original surface.

## 6. Passing to equality

Since $q(v,v)=6x^2+3y^2+15z^2$, the absolute value of either displayed integer difference in §5 is at most

$$
6R^2q(v,v)\ \le\ 6\cdot19440^2\cdot29\cdot(10^{15})^2 < 5^{60}.
$$

Both differences vanish. It follows that $y=\pm5x/2$ and $z=\pm x/2$. Substitution and $D=54x$ give $q(v,v)=19D^2/1944$. As $1296q(v,v)$ is integral by the group average, $38D^2/3$ is integral. Hence $3\mid D$. The parity follows from $D=2\deg(S_5\cdot T)-9d$. The zero case satisfies the same formulas. This proves the proposition.

## 7. A restriction on actual reductions, without a degree bound

For **any** nonzero projected algebraic surface class the two products in §4 have 5-adic valuations 2 and 1 respectively. This uses only the congruences, before invoking a height estimate. In particular all three components $x,y,z$ are nonzero.

This excludes a concrete class of candidate specializations. Suppose the special cycle is a combination of planes defined over $\mathbf F_5$, their diagonal sixth-root translates and ambient classes, or has the same cohomology class as such a combination. Then the original projection must vanish. In particular an integral cycle with such a reduction has even degree.

To see this, choose a coordinate projection identifying any plane over $\mathbf F_5$ with a graph as in J. Its graph matrix has $M^t M=4I$. A row of norm 4 either has one nonzero entry $\pm2$, or has entries with magnitudes $1,2,2$ in some order. A zero entry forces the monomial case by orthogonality and the two-dimensional norm equation. Otherwise the column norms force one entry $\pm1$ in each column as well. Permute to put these entries on the diagonal, adjust signs to make them 1 and make the rest of the first row 2. Orthogonality to the first row then forces exactly matrix $B$ of J. The monomial case reduces to matrix $A$ of J. [The checker](../checks/fermat_five.py) enumerates 48 and 192 matrices of the two respective types for a fixed choice of coordinate projection.

Permutations act by their sign on the invariant primitive space, by the residue calculation. Coordinate sign changes act through the identity or $g^3$. Thus the projected classes of the prime-field planes lie in the span of $e_0,e_1$. Further diagonal sixth-root translates may leave the Frobenius-fixed subspace but preserve the splitting by character orders. No such translate contributes to the order-three pair. This contradicts $z\ne0$ for a nonzero lift. For instance, the test cycle $T$ of J has nonzero primitive projection at 5 but its projected class cannot itself be the specialization of an algebraic class here. This argument places no such restriction on arbitrary planes over $\mathbf F_{25}$.

Run `python3 -B checks/five_period.py` after `python3 -B checks/fermat_five.py`. The numerical bound $10^{15}$ is a convenient conservative cutoff for this precision. Neither a congruence at fixed precision nor the existence of a crystalline candidate proves a nonzero lift.

[FiveBounds.lean](../checks/FiveBounds.lean) checks the integer step from congruences and the height inequality to equality, divisibility of the signal, and the odd-degree implication. Its hypotheses keep the cohomological and computational inputs explicit.

For an independent numerical cross-check, [the PARI/GP script](../checks/five_period.gp) solves the five equations together, retaining additional terms and working digits. Run `gp -q -f checks/five_period.gp`. The two observed residual valuations of 68 report the working precision. The bound proved here uses the 60-digit calculation and its tail estimates.
