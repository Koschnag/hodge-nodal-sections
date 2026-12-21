# A first-order construction on Fermat hypersurfaces in every even dimension

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** [The incidence condition and the split fourfold](plane-transfers.md) · [Finite controls](../checks/fermat_transfer.py) · [General existence problem](detection-in-families.md)

## 1. Statement

Let $r\ge2$, $d\ge3$ and
$$
 X=\{F=\textstyle\sum_{j=1}^{2r}X_j^d=0\}\subset\mathbf P^{2r-1}_{\mathbf C}.
$$
By a standard plane we mean an $(r-1)$-plane obtained by pairing the $2r$ labels and imposing $Y_j=\lambda_j X_j$ in each pair with $\lambda_j^d=-1$. Write $\eta$ for the hyperplane class. Put $D=d-2$, $N=rD$ and $l=N-d$.

**Proposed theorem.** Suppose $Z$ is a sum of all the standard planes with strictly positive integral multiplicities. For every homogeneous $H$ of degree $d$ for which $[Z]^\circ$ stays Hodge to first order on $F+\epsilon H=0$, the Chow form of $Z$ admits a first-order motion satisfying the [linear-section incidence condition](plane-transfers.md#2-a-precise-incidence-condition). The construction uses individual plane motions and variations of linear or quadric sections. Within this construction the linear compatibility conditions are exactly the first period conditions.

Consequently any rational class in the span of standard planes has such a representative after multiplication by a positive integer and addition of a multiple of $\eta^{r-1}$. Indeed for a fixed matching the sum over all phases is the complete intersection of the first $r-1$ pair equations $X_j^d+Y_j^d=0$ on $X$. The last equation follows from $F=0$. The components are generically reduced and each has degree one. This sum has class $d^{r-1}\eta^{r-1}$. Clear denominators and add enough of these sums to make every coefficient positive. The primitive direction and the period condition are unaffected up to the common scaling.

In prime degree or degree four this applies to every rational middle Hodge class of the Fermat fiber by [Shioda, Theorem III and the following corollary of Ran](https://gdz.sub.uni-goettingen.de/download/pdf/PPN235181684_0245/PPN235181684_0245.pdf#page=188). The joins used there give the paired planes above. Algebraicity on those central fibers is already known. The conclusion here concerns first-order motions in the ambient Chow variety. In particular it does not assert persistence on a general Hodge locus. The gap between tangent directions and actual families is substantial, as illustrated by [Duque Franco and Villaflor Loyola on nonreduced Hodge loci](https://arxiv.org/abs/2112.14818).

## 2. Linear algebra on the planes

For each plane $P$ use its first coordinates $x_1,\ldots,x_r$ in a chosen ordering of its pairs. Infinitesimal linear changes to the plane contribute all multiples of $x_j^{d-1}$ by linear forms to $dF$ on it. Put
$$
 A_P=\mathbf C[x_1,\ldots,x_r]/(x_1^{d-1},\ldots,x_r^{d-1}),\qquad
 W=\bigoplus_P(A_P)_d .
$$
The dual space can be written $\bigoplus_P(A_P)_l$ by the perfect pairing
$$
 \langle g,f\rangle=\sum_P\kappa_P\,[x_1^D\cdots x_r^D](g_P f_P).
$$
Negative graded components are zero. Here $\kappa_P$ is the sign of the permutation to paired order times $\prod_j\lambda_j$, up to a single nonzero constant independent of all choices. Indeed the normal derivatives in coordinates $Y_j-\lambda_j X_j$ are $d\lambda_j^{d-1}x_j^{d-1}$. Taking the complete intersection residue multiplies by the inverse product of the constants, a common factor times $\prod_j\lambda_j$. Permuting the volume form supplies the sign. Equivalently use [Villaflor Loyola, §8](https://arxiv.org/pdf/1812.03964#page=19). Reversing a pair gives the same functional after the variable change, since $\lambda_j^d=-1$.

Let $\mathcal R_l$ be the image of the simultaneous restriction of degree-$l$ polynomials in the ambient coordinates to the rings $A_P$. For a class with multiplicities $m_P$ and $f_P=m_P H|_P$, the infinitesimal Hodge condition is
$$
 \langle g,f\rangle=0\quad\text{for all }g\in\mathcal R_l . \tag{1}
$$
This is the pole-$r$ period formula applied to the numerators $GH$, $\deg G=l$, from differentiating the pole-$(r-1)$ periods. The lower pole orders give no other first derivatives by type. The degree $l=(r-1)d-2r$ is essential. There is no assumption that the restriction of the global Jacobian ring in that degree is injective.

## 3. Two types of subcycle motions

The following supports $Y$ have dimension $r$ in the ambient projective space. For each of them vary $Y\cap V(F)$ to $Y\cap V(F+\epsilon h)$ for an independent degree-$d$ form $h$. These are actual ambient complete intersection variations, with a flat family near zero since the defining forms stay a regular sequence. On every component involved the normal velocity has $dF$ equal to $-h$ there. Leave the residual cycle stationary.

* **One free pair.** Fix the linear relations in $r-1$ pairs. The resulting linear space $Y$ cuts out all $d$ choices of the last phase.
* **A switch of two pairs.** Fix the other $r-2$ relations and call the four free coordinates $X,Y_1,Z_1,W_1$. Impose the quadric $Z_1W_1=\xi XY_1$ with $\xi^d=1$. The cut by $F$ consists of the following two sets of $d$ planes.
$$
 \begin{aligned}
 Z_1&=\lambda X,& W_1&=(\xi/\lambda)Y_1,\\
 Z_1&=\lambda Y_1,& W_1&=(\xi/\lambda)X,\qquad \lambda^d=-1 .
 \end{aligned}
$$
There are $2d$ distinct planes and the proper complete intersection has degree $2d$, proving the cycle identity, also when the supporting quadric is a cone. The two pairings can be any distinct matchings of the four labels, by choosing the partition into the two sides appropriately.

Let $B$ be the span in $W$ of the resulting contributions. The central cycle of each cut is ambient on $X$, of class $\eta^{r-1}$ or $2\eta^{r-1}$. Applying the period formula to this cycle with numerator $Gh$ proves $\mathcal R_l\subset B^\perp$. We prove the reverse inclusion using characters.

## 4. One free pair removes all wrapped exponents

Use the full diagonal group $\mu_d^{2r}$, acting on tuples of local polynomials by changing coordinates and planes. Work in a character of weight $a=(a_1,\ldots,a_{2r})$, $0\le a_i\le d-1$. Our convention is $g_{\sigma P}(\sigma x)=\sigma^a g_P(x)$. The defining orthogonality conditions are invariant because the period pairing changes only by a common volume character and the set of motions is stable. Thus we can argue character by character.

For one fixed matching write the weights in paired order as $(a_j',b_j')$. Simultaneous scaling of both coordinates of any pair fixes the plane. Consequently in that matching only one monomial can occur,
$$
 g_P=C_{\mathcal M}\left(\prod_j\lambda_j^{b_j'}\right)\prod_j x_j^{c_j},
 \qquad c_j\equiv a_j'+b_j'\pmod d,\quad
 0\le c_j\le D,\qquad\sum c_j=l .
$$
If the exponent conditions fail, the matching contributes zero. The scalar is independent of the phases by transitivity.

Suppose $a_j'+b_j'\ge d$ in some pair with a legal $c_j$. Test against the one-free-pair motion there. In the varying pair take the exponents of $h$ to be $D-c_j-t,t$ with $t=d-1-b_j'$. Both are nonnegative since $c_j=a_j'+b_j'-d$ and $a_j'\le d-1$. In each other pair take the first-coordinate exponent $D-c_i$ and second-coordinate exponent zero. The total degree is $rD-l=d$. The phase power on the varying pair, including $\kappa_P$, is $1+b_j'+t=d$. All $d$ summands are the same nonzero multiple of $C_{\mathcal M}$. Orthogonality forces $C_{\mathcal M}=0$.

Thus a surviving character must have $\sum a_i=l$, and only matchings with **every pair sum at most $D$** can occur. Call these matchings admissible. On each admissible matching the possible tuple is now a scalar times the ordinary restriction of the single monomial $X^a$. This description is independent of the orientation of its pairs.

## 5. The quadrics equate the remaining scalars

Suppose two admissible matchings differ by a switch on four labels. Write the weights in the order $X,Y_1,Z_1,W_1$ as $a,b,c,e$. Admissibility of both matchings says
$$
 \max(a,b)+\max(c,e)\le D .
$$
Choose $t=\max(c,e)$. For the quadric motion of §3 use a monomial $h$ with exponents on the four labels
$$
 (D-t-a,\ D-t-b,\ t-c,\ t-e)
$$
and complete every other pair to exponent $D$ as in §4. These are nonnegative and total degree $d$. In $X^a h$ (using the full weight vector for the superscript), the four exponents become $D-t,D-t,t,t$. Each plane in the first ruling gives the same nonzero coefficient in the pairing, since $\lambda^t(\xi/\lambda)^t=\xi^t$ and the product of the two phase factors in $\kappa_P$ is also fixed. The same holds in the second ruling. Their totals are opposite by the already proved inclusion $\mathcal R_l\subset B^\perp$. Orthogonality therefore equates the two matching scalars.

The graph of admissible matchings under these switches is connected whenever nonempty. Fix an order refining the weights. If the largest label is paired to $j$ and the smallest to $k$, switch to largest with smallest and $j$ with $k$ unless the two extremes are already paired together. Both new pairs are admissible, since the weight of $k$ is at most that of the largest. Continue after removing the extreme pair. This connects every matching to the same greedy matching.

It follows that each character contributes either zero or the one common restriction of $X^a$. This proves
$$
 \boxed{B^\perp=\mathcal R_l .}
$$
In particular $\dim\mathcal R_l$ is the number of ordered vectors of $2r$ weights in $[0,D]$ of total $l$ for which pairing opposite ends of the sorted list is admissible.

## 6. Constructing the first-order motion

By duality (1) is equivalent to $f\in B$. Solve for the negative of $f$ in the subcycle columns of §3. Having done so, use individual plane motions to cancel the remaining linear multiples of the powers $x_i^{d-1}$. This gives the pointwise normal-velocity identity of [the incidence argument, §2](plane-transfers.md#2-a-precise-incidence-condition) and proves the assertion. When $l<0$ the individual motions already suffice.

The exact finite controls in `python -B checks/fermat_transfer.py` test the phase and exponent choices for degrees 3 through 16. They also enumerate matchings independently in twelve pairs of dimension and degree. On the sextic fourfold all 426 bounded weight vectors of total six are admissibly pairable. On the degree-nine fourfold only 5,426 of 5,432 bounded vectors of total twelve are. The six exceptions are the permutations of $(7,1,1,1,1,1)$. The argument in §§2–6 supplies the dimension-independent statement.

The general Hodge conjecture still requires an initial algebraic representative on arbitrary smooth projective varieties. Even for a given Fermat cycle the passage from this first-order construction to a genuine family is a separate problem.
