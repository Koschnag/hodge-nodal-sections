# Supplement W. The marked Hodge locus is smooth of dimension three

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** This note gives a proposed exact answer to the local question in [V](hodge-germ.md). The class is the primitive part of the full transported graph sum in [S](split-transport.md). Its projection and the question of an algebraic representative on the target are separate issues.

## 1. The family and the statement

Put $s=\sum x_i^3$, $t=\sum y_i^3$, $p=x_0x_1x_2$, $q=y_0y_1y_2$ in the two ordered blocks. Write $U$ for the sum of $X_i^3X_j^3$ over the six pairs within blocks. Use three independent parameters $h,b,w$ and set
$$
c=hw,\qquad d=bw,\qquad u=h-d.
$$
Thus $hd=bc$. Write the sextic as $F=\sum X_i^6-G$ where
$$
\begin{aligned}
G={}&(1-u^2)U+d st+3b sq+3c tp\\
 &+((u-d)b-c^2)tq+((u-d)c-b^2)sp\\
 &-(6uc+3b^2+3cd)q^2-(6ub+3c^2+3bd)p^2\\
 &+(h^3+b^3+c^3+d^3+9h)pq .
\end{aligned}
$$

The line $b=w=0$ recovers [R](horizontal.md) with $u=h$. The point $o=(1,0,0)$ gives $X_{10}$. The three derivatives of $G$ at $o$ are $-2T,A,B'$ of V. In particular the map to the 426-dimensional transverse slice of V is an immersion at $o$.

**Proposition.** Near $o$ the displayed family parametrizes the entire marked Hodge locus of $c_1$ in that slice. The analytic germ defined by the period equations is smooth of dimension three, including its scheme structure. Here $c_1$ denotes the value at parameter 1 of the primitive section in S, before applying the sixth-root average.

The proof constructs a flat section from equations involving just two derivatives of the first period tests. A rank calculation for the graded connection is what permits passage to all orders. We give both the argument and an exact polynomial certificate. No variational statement for algebraic cycles is used.

## 2. A small variation of Hodge structure

Use primitive degree-four cohomology. Take invariants under the diagonal cube roots whose product in **each** block is one, modulo common scalars, and the sign part for $S_3\times S_3$. Denote this rational direct summand by $E'$. The projectors commute and are self-adjoint. All these operations are available on the full displayed family. One need not assume symmetry under block interchange away from the original curve.

Let $F^a$ denote the Hodge filtration, and write $\langle\, ,\,\rangle$ for the cup pairing. We use the normalized residues
$$
W_e=r!\operatorname{Res}\frac{X^e\Omega}{F^{r+1}},\qquad |e|=6r.
$$
In this note $W_e$ also denotes its projection when working in $E'$. The entries of $e$ must agree modulo three within each block. Sorting the two triples separately gives representatives. There is no ordering between the triples. The sign of $\Omega$ accounts for the equal values on permuted monomials. The Jacobian basis with all exponents at most four works at $o$ by reduction at 5, as in [R, §2](horizontal.md). Work throughout on a connected Zariski open neighborhood of $o$ where smoothness and all needed nonzero minors persist. The graded dimensions of $E'$ in decreasing filtration are
$$
1,\ 10,\ 19,\ 10,\ 1.
$$
For example a single sorted block with entries at most four has counts $1,2,3,2,1$ in degrees $0,3,6,9,12$. Convolution gives the displayed dimensions. Use the [Griffiths residue description](https://arxiv.org/pdf/1307.1250#page=8) for the filtered basis and reduction. The formulas for derivatives also follow directly by differentiating these rational forms.

Let $\omega=W_0$ and let $H$ run through the ten degree-six basis monomials. Use $W(H)$ for the corresponding first-pole derivatives, so $\omega,W(H)$ span $F^3$. For coordinate derivatives $\partial_i$ on the parameter space put $G_i=\partial_iG$ and $G_{ij}=\partial_i\partial_jG$. Then $\nabla_i\omega=W(G_i)$ and
$$
\nabla_i W(H)=W(G_i H),\qquad
\nabla_j\nabla_i W(H)=W(G_iG_jH)+W(G_{ij}H).
$$
Here $W$ on a homogeneous polynomial uses its own degree to choose the factorial. The connection is flat and compatible with the pairing.

## 3. The ranks that will be used

Write $\theta_i$ for the graded connection in direction $i$. At $o$ the three maps
$$
D_i=\theta_i:\operatorname{gr}^3 E'\longrightarrow\operatorname{gr}^2 E'
$$
are multiplication by $G_i$ in the graded Jacobian basis. The following are exact ranks.

* Each $D_i$ has rank 10. The matrix with the three blocks side by side has rank 18.
* The map from three copies of $\operatorname{gr}^3 E'$ to three copies of $\operatorname{gr}^2 E'$ given by
$$
(v_i)_{i=1}^3\longmapsto(D_i v_j-D_j v_i)_{i<j}
$$
has rank 29 in a domain of dimension 30.

For the computation, a monomial with exponent at least five at index $j$ is replaced in the Jacobian quotient by $5/3$ times the monomial with exponent vector $e-6\epsilon_j+\mathbf1$. Any cycle of positive length $m$ has zero class since $(5/3)^m\ne1$. This gives the three rational matrices without any period input. The [checker](../checks/three_parameters.py) computes their ranks and verifies the tangent identifications against V.

The second rank remains exactly 29 nearby. The triple $(\theta_i\omega)_i$ is a nonzero kernel element by commutativity of multiplication, and it remains so near $o$. These three individual vectors in $\operatorname{gr}^3$ are linearly independent. The first combined rank remains at least 18. The section constructed below will force equality.

## 4. A certificate with two derivatives

We seek a section $\sigma$ determined up to a multiple of $\omega$, using the following pairing equations for all ten $H$ and all $i,j$.
$$
\begin{aligned}
\langle \sigma,F^3\rangle&=0,\\
\langle \sigma,\nabla_i W(H)\rangle&=0,\\
\langle \sigma,\nabla_j\nabla_i W(H)\rangle&=0.
\end{aligned} \tag{1}
$$
We also require $\langle\sigma,W_{222222}\rangle(o)\ne0$. All vectors paired in (1) lie in $F^1$. The pairing identifies the dual of $F^1$ with $E'/F^4$.

Here is the linear system in detail. Use zero on the two highest filtration pieces as in (1). For $r=2,3$ give each invariant monomial orbit of degree $6r$ a variable $Y_e$. There are 58 and 188 orbits respectively, including the nonbasis terms. For each nonbasis term choose the first index $j$ attaining its largest exponent and set $z=e-6\epsilon_j$. If $G=\sum_f g_f X^f$ then impose
$$
6Y_e-\sum_{f_j>0} f_j g_f Y_{z+f}=(e_j-5)Y_z .\tag{2}
$$
Omit the right side for $e_j=5$ or $r=2$. This is reduction by the $j$th partial with the factorials cancelled. There are 39 and 178 such rows. These chosen reductions suffice. At $o$ modulo 5 the coefficient submatrix on the nonbasis slots in each degree is diagonal with entries 6. Thus for any prescribed basis values the reductions uniquely recover the actual remaining evaluations on the open set where these minors are invertible. This reasoning also applies to sorted representatives, since each chosen identity is a valid one before sorting.

Extend $Y$ linearly to homogeneous polynomials and impose
$$
Y(G_i H)=0,\qquad Y(G_iG_jH)+Y(G_{ij}H)=0\quad(i\le j).\tag{3}
$$
Equations (2) and (3) give a polynomial matrix $\mathcal M$ with $39+178+30+60=307$ rows and 246 columns. The certificate in §7 constructs an integer polynomial vector $Y$ with $\mathcal M Y=0$ identically and $Y_{222222}(o)\ne0$. This gives an algebraic lift $\sigma$ as in (1), for instance by prescribing value zero on the final basis term at $r=4$ and using the cup pairing.

## 5. Why two derivatives suffice here

By filtration orthogonality $\sigma\in F^2$. Its middle image $\bar\sigma$ annihilates the three images in §3 under the nondegenerate pairing on $\operatorname{gr}^2$. It is nonzero at $o$ by the normalization, so the common annihilator is a line after shrinking. At $o$ it contains the middle image of the known class $c_1$ of S. Indeed the three tangent directions belong to the kernel in V. Equivalently $c_1$ pairs to zero with every $W(G_i H)$ there. Its image is nonzero by S and R. Consequently $\langle\sigma,\sigma\rangle(o)\ne0$ by proportionality in the middle quotient and the nonzero square of $c_1$. Contributions in $F^3$ pair trivially with $F^2$.

Shrink again, take a connected component of the finite étale cover adjoining a square root of the norm, and divide $\sigma$ by that root. Equations (1) are unchanged and the norm is now one. Differentiating the first equation of (1) shows $\nabla_i\sigma\in F^2$. For the top form use $\nabla_i\omega\in F^3$, and for each $W(H)$ use the second equation. Differentiating that second equation and applying the third shows that the middle image of $\nabla_i\sigma$ is in the same one-dimensional annihilator. Constancy of the norm implies $\langle\nabla_i\sigma,\sigma\rangle=0$. Thus
$$
\nabla_i\sigma\in F^3.
$$

Put $v_i=[\nabla_i\sigma]\in\operatorname{gr}^3$. Flatness gives $D_i v_j=D_j v_i$ by reducing the commutator modulo $F^3$. By the rank-29 calculation there is a single function $f$ such that $v_i=f\theta_i\omega$ for all $i$. It is algebraic on the open set, using any nonvanishing coefficient of the generator. Hence $\tau=\sigma-f\omega$ satisfies $\nabla_i\tau=a_i\omega$. Flatness once more gives $a_j\theta_i\omega-a_i\theta_j\omega=0$ in $\operatorname{gr}^3$. Independence of the three directions implies all $a_i=0$. This produces a single-valued, nonzero horizontal section $\tau$ on the cover.

## 6. The marking and the entire local germ

The previous step gives a complex flat section. To identify its Betti value, apply [Deligne's fixed part theorem, Théorie de Hodge II, 4.1.1](https://www.numdam.org/item/PMIHES_1971__40__5_0/) to the smooth projective family on the connected algebraic cover and take the rational summand $E'$. The complex invariant space is the complexification of a constant rational Hodge substructure. Its graded connection vanishes. At a point over $o$ there is no constant $(4,0)$ vector since $\theta_h\omega\ne0$, and no constant $(3,1)$ vector since $D_h$ is injective. Conjugation removes the opposite types. Thus every invariant vector is of type $(2,2)$.

In particular $\tau(o)$ and $c_1$ are of type $(2,2)$ and have proportional nonzero middle images. Projection of the $(2,2)$ summand to $\operatorname{gr}^2$ is injective. Rescale $\tau$ by a complex constant to agree with $c_1$ at the chosen point. The result is rational Betti by flat transport. The class therefore stays Hodge on the displayed family near $o$. It also stays absolute Hodge on the connected cover by [Principle B](https://www.jmilne.org/math/Documents/Deligne82.pdf#page=20), using the initial absolute Hodge class of S and the compatible étale components of the rational Betti section. The finite cover does not affect the local statement at a chosen point above $o$.

Finally [V, §2](hodge-germ.md) gives 423 independent linearizations of the period equations on the full 426-dimensional slice. Those equations alone define a smooth threefold germ by the implicit function theorem. The family here is contained in it, has dimension three and has invertible differential onto its tangent space. It therefore fills that germ. Every remaining period equation vanishes identically on this smooth germ, proving the scheme assertion as well. Swapping the two extra directions is allowed. No choice of a generic path through a possibly singular locus is needed.

## 7. Reproducing the polynomial certificate

Run `python3 -B checks/three_parameters.py`. This uses SymPy, NumPy, a C17 compiler and the GMP development library. For optional parallel evaluation with a compiler supporting OpenMP run

```sh
FAMILY_OPENMP=1 OMP_NUM_THREADS=4 python3 -B checks/three_parameters.py
```

The following data specify the certificate without storing hundreds of expanded polynomials.

1. In [family_anchor.json](../checks/family_anchor.json) each of four lists defines a polynomial in $h,b,w$. An entry $[i,j,k,a]$ means $a h^i b^j w^k$. For the four polynomials $P_1,\ldots,P_4$ prescribe
$$
Y_{222222}=2^{10}3^9 7^4 P_1 P_2^2 P_3^3 P_4^4 .
$$
This particular scale clears divisions in the reconstruction. Only the nonzero value at $o$ and the verified identities enter the proof. The factors were found by modular series expansion and rational interpolation along lines through $o$. Their discovery needs no assumption of uniqueness or exactness of an interpolation guess.
2. Expand at $z=h-1$ with the other variables $b,w$ unchanged. Select 246 independent constant rows including the normalization. Modular pivots are merely a selection procedure. The [Python code](../checks/three_parameters.py) verifies the inverse over $\mathbf Q$ and emits it with a common denominator. The sparse matrix of the original equations has 118 monomial blocks with 40,905 entries.
3. Reconstruct in increasing total degree in $(z,b)$ and then increasing $w$ degree. Use the selected constant inverse on the known right side, subtracting contributions from nonconstant blocks. Terms with positive $(z,b)$ degree involve an earlier total degree, and pure $w$ terms involve an earlier $w$ degree. The proposed vector is truncated at total $(z,b)$ degree 115 and $w$ degree 115 separately. Every division is tested for exactness.
4. The [C checker](../checks/family_kernel.c) verifies **all** original rows coefficient by coefficient with arbitrary-precision integers. Each matrix block has total $(z,b)$ degree at most six and $w$ degree at most six. The checker uses zero for proposed coefficients outside the stated box and verifies the residual through degree 121 in both bounds. This covers $122\binom{123}{2}=915366$ coefficient positions, including the outer terms that could invalidate a truncated solution. A circular buffer keeps just the needed total degrees. At a fixed total degree the different powers of $b$ are independent for parallel computation.

The check establishes a polynomial vector for (1)–(3). The passage to a flat rational Hodge class and the equality of germs are the geometric argument in §§5–6. The new family gives more places to search for cycles. It does not by itself establish the existence of an algebraic representative at $o$.
