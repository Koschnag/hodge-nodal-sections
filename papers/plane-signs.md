# Supplement N. Determining the signs of the projected specialization

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** We give necessary conditions. Existence of an algebraic lift is open.

## 1. Statement

Use $X=X_{10}$, $Y=X_0\bmod 5$, $P$, $a,b,c$, $e_i$ and $D=D_5(S)$ from [J](fermat-five.md) and [K](five-period.md). For an integral surface of degree at most $10^{15}$ on $X_{\mathbf C}$ the projected specialization must satisfy

$$
P_5[S_5]=\frac{m}{36}(2e_0-5e_1+e_2)
        =\frac{m}{9}(7a-6b+3c),\qquad m=D/3 .
$$

This selects one of the four possibilities in K. [O](plane-candidate.md) further gives $3\mid m$. As in K, if any such surface has nonzero projection, the direction then holds for all rational surface cycles by linearity and the dimension bound.

## 2. Two divided period tests on the full class

Write $F=\sum_{i=0}^5 X_i^6-10M$, $M=\prod X_i$, using $X=(x,y)$ in two blocks of three. Work over $k=\mathbf F_{25}$ and its Witt vectors $W$. Write $\bar t=t^5$ on $k$. A plane on $Y$ has a coordinate graph chart $y=Lx$. Expanding the sixth powers gives $\bar L^t L=-I$. Conversely this identity implies that the plane lies on $Y$. Even over an algebraic closure, taking fifth powers and using invertibility gives $L^{[25]}=L$ entrywise.

In an ordered chart put

$$
R=k[x_0,x_1,x_2]/(x_0^5,x_1^5,x_2^5),\quad
\tau(f)=[x_0^4x_1^4x_2^4]f,\qquad
o_L=\frac{F(x,\widetilde L x)}5\bmod (5,x_i^5)\in R_6 .
$$

Here $\widetilde L$ is any lift to $W$. Changing the lift alters the quotient modulo 5 by a sum of $x_i^5$ times linear forms. For a sextic $G$ define

$$
l_L(G)=\frac{\tau(o_L G(x,Lx))}{\det\bar L},\qquad
b_L=\frac{\tau(o_L^2)}{\det\bar L}.
$$

If the chart orders the six ambient coordinates differently, multiply both by the sign of that reordering, from the volume form. All explicit matrices in the sign and construction tests use the same order.

**Test.** Suppose a sum of plane classes with integral coefficients $n_L$ specializes from an algebraic class on $X$, allowing an ambient summand on either side. Then

$$
\sum n_L l_L(G)=0\quad\text{for every sextic }G,\qquad
\sum n_L b_L=0 .
$$

It suffices that the equality on $Y$ holds in rational crystalline cohomology. A nonzero rational multiple of a liftable class is also allowed on the generic side. In particular denominators can be cleared *before* applying the test to a proposed direction.

**Comparison.** We use the necessary direction of crystalline comparison for algebraic cycles as in [K, §2](five-period.md). For a cycle initially over a finite extension, take its normalized trace to $W[1/5]$. All plane classes above are defined over $k$, so a specialization equal to this sum keeps the same class under that trace. One can also make this argument with numerical equivalence on $Y$. Indeed the plane pairing has full cohomological rank by [Shimada, Theorem 1.1](https://www.math.sci.hiroshima-u.ac.jp/shimada/preprints/FermatLattice/FermatLattice.pdf#page=2), hence determines the crystalline class by the cycle pairing and smooth proper comparison. For a cycle over $\mathbf C$ first spread as in J. The [commutative diagram of Maulik–Poonen, §9.2](https://arxiv.org/pdf/0907.4781#page=22) implies that the transported sum belongs to $\operatorname{Fil}^2$. No variational Hodge conjecture is assumed.

**Expansion at a lift containing one plane.** For each $L$ separately take the smooth lift defined by

$$
F'=F-5H,\qquad H=F(x,\widetilde Lx)/5
$$

with $H$ regarded as an ambient sextic in the first block. The plane lifts on $F'$. Transport along $F'+tH$ to $t=5$. On the smooth coefficient space use the same section $\omega$ given by adjunction, the residue of the projective volume form divided by the defining sextic. Write $\nabla_G$ for the Gauss–Manin derivative in the constant coefficient direction $G$. On the target, pair the transported class with $\nabla_G\omega$ and $\omega$, which are in $\operatorname{Fil}^3$ and $\operatorname{Fil}^4$. The pairings on the full sum must be zero.

For a single plane the constant terms in both expansions vanish. So does the first derivative for the top form. After division by 5 in the first expansion and by $25/2$ in the second, the reductions are the plane traces at $F'$ of

$$
\nabla_H\nabla_G\omega,\qquad \nabla_H\nabla_H\omega .
$$

Here are details on precision. The horizontal comparison is the same constant-reduction disk construction as in K, now for $t=5s$. Its Taylor coefficients before division by factorials are integral after taking the plane trace. In fact the connecting map of the absolute de Rham complex modulo two base differentials relative to $W$ defines the integral connection on relative hypercohomology. Iterate it on the adjunction section, restrict at the center and pull back to the lifted plane. The trace on $H^4_{\rm dR}(\mathbf P^2/W)$ is integral. This reasoning only needs the images of these integral classes over the fraction field. It does not require an integral residue basis for the fourfold. The estimate $v_5(5^j/j!)\ge 3j/4$ shows convergence and removes every term of order $j\ge3$ modulo $125$. The quadratic term is divisible by 25.

**Computing a second derivative.** The graded connection is cup product and contraction by the Kodaira–Spencer class, from the connecting sequence of differentials. See [Katz–Oda](https://www.its.caltech.edu/~matilde/GaussManinKatzOda.pdf) and the [description on the graded pieces](https://people.maths.ox.ac.uk/horawa/math_731_Hodge.pdf#page=111). One may compute this formula on the fraction field and reduce the following integral expression. On the plane the trace uses only the part in $H^2(\Omega^2)$. Contraction with the top form kills a tangent vector to the plane in either of the two normal slots. Thus the relevant classes are the images of the two Kodaira–Spencer classes in $H^1(N)$, with $N$ the normal bundle in the lifted hypersurface. They are the connecting images of the restricted perturbations in

$$
0\longrightarrow N\longrightarrow\mathcal O(1)^3
 \xrightarrow{(f_0,f_1,f_2)}\mathcal O(6)\longrightarrow0,\qquad
f_i=(\partial_{y_i}F')|_{\Pi}.
$$

This follows by taking local ambient motions canceling the perturbation and passing their differences to normal components. The same sign enters twice. Adjunction identifies $\det N$ with $\mathcal O(-3)$ by the chosen volume. More explicitly the local lifts of a restricted sextic $g$ on $f_i\ne0$ are $g\,\mathbf e_i/f_i$. Wedge the two Čech differences on the triple intersection and append a lift of 1 in the determinant sequence. This gives the cocycle $g h/(f_0 f_1 f_2)$ for the two inputs $g,h$, up to a common orientation sign. The linear change from $(x,y)$ to $(x,y-\widetilde L x)$ has determinant one.

Modulo 5 the three $f_i$ equal $\bar L x^{[5]}$. Changing the three denominators to $x_i^5$ multiplies the residue by $1/\det\bar L$. Equivalently, apply the constant change of basis to the middle bundle in the determinant sequence. The trace of the resulting Laurent cocycle picks the coefficient of $(x_0x_1x_2)^{-1}$, giving $\tau$. The two formulas above follow with a single common unit sign. This also computes the trace of *any* mixed second derivative modulo 5 by using its two restricted sextics. Ambient classes contribute zero to these primitive periods.

## 3. Evaluation and signs

Use the matrices $A,B,C,\bar C$ from J and write $u^2=2$. In the table $a+5b$ encodes $a+bu$ with digits from 0 to 4.

| Graph | $l_L(M)$ | $b_L$ |
| --- | ---: | ---: |
| $A$ | 4 | 2 |
| $B$ | 0 | 3 |
| $C$ | 22 | 4 |
| $\bar C$ | 7 | 4 |

For the first test with $G=M$ and for the second test, the primitive invariant projector can be dropped from an input plane. Both target forms are invariant under the product-one diagonal group, and primitive. This uses the symmetry **at the target**. The different auxiliary lifts need not preserve it.

If $m\ne0$, multiply the proposed direction of K by $36/m$ and expand it in $a,b,c$. The coefficients are $12-15\epsilon+\eta,\ 27\epsilon+3\eta,\ 12\eta$. The last coefficient is used on both $C$ and $\bar C$. This rescaling takes place in rational cohomology. The displayed integral combination then supplies the actual test input, even when $5\mid m$.

| $(\epsilon,\eta)$ | First test | Second test |
| --- | ---: | ---: |
| $(+,+)$ | 0 | 2 |
| $(+,-)$ | 1 | 3 |
| $(-,+)$ | 0 | 0 |
| $(-,-)$ | 1 | 1 |

Only $(-,+)$ remains, proving §1. The computation avoids reducing $e_1$ itself modulo 5, which would require handling a denominator divisible by 5.

Run `python3 -B checks/plane_periods.py`. The [checker](../checks/plane_periods.py) expands the divided sextic, both traces and all four sign tests. It also recomputes 463 traces in each of 75 alternate graph charts after exchanging one input and one output coordinate. The comparison and trace arguments are mathematical inputs to the computation.
