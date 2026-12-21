# Supplement U. One intersection on a fivefold

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** This reduces algebraicity along the family of [R](horizontal.md) to a specific numerical question. The intersection witness is still missing.

## 1. A homologically nonzero surface cycle

Homogenize the parameter $u=v/w$ in R. In $\mathbf P^5\times\mathbf P^1$ take the closure of the family,
$$
w^3\sum X_j^6+(v^2w-w^3)U-(v^3+9vw^2)M=0.
$$
Take a projective resolution $T$ of this fivefold, unchanged over the smooth family. Write $j:\mathcal X_{3i}\hookrightarrow T$ for the fiber inclusion, and use $c_*=[\widetilde Z]-(405/6)h^2$ of [S](split-transport.md) as a rational algebraic cycle. Define
$$
d=j_*c_*\ \in CH^3(T)_{\mathbf Q}.
$$
We use the same letters for their cohomology classes.

By the [global invariant cycle theorem](https://webusers.imj-prg.fr/~fouad.elzein/Hodge.pdf#page=275), some $\beta\in H^4(T,\mathbf Q)$ restricts to $c_*$, since it is a monodromy invariant by S. Hence
$$
\int_T\beta\,d=\int_{\mathcal X_{3i}}c_*^2=45927-405^2/6=37179/2>0.
$$
In particular $d$ is homologically nonzero. The theorem supplies a cohomology class $\beta$ without a cycle representative specified.

## 2. A necessary and sufficient test for the whole family

The following three statements are equivalent.

1. There is a rational codimension-two cycle $A$ on $T$ with $\deg(A\cdot d)\ne0$.
2. On the smooth family there is a rational algebraic cycle whose fiber class is $c_u$ for all $u\in B$, with restriction interpreted by refined pullback.
3. On the geometric generic fiber there is a rational algebraic cycle representing the transported class, in the sense that it spreads over a finite cover of a nonempty open set with this fiber class.

To prove $1\Rightarrow2$, restrict $A$ to the smooth family. Its fiber cohomology class is a global flat section. Apply the primitive projector and the two group averages defining $E$ in R. These act by relative algebraic correspondences. For example subtract the fiber degree times $h^2/6$ before averaging. All three are self-adjoint and fix $c_*$. Hence the pairing at $3i$ remains $\deg(A\cdot d)$. The one-dimensional fixed part of R shows that the resulting section equals
$$
\frac{\deg(A\cdot d)}{37179/2}\ c_u .
$$
Rescale the cycle by the inverse rational coefficient. Restriction gives $2\Rightarrow3$. For $3\Rightarrow1$ take the normalized trace down the finite cover after shrinking to an étale locus, then take the closure in $T$. Its cohomology restricts to a flat section on all of $B$ and agrees with $c_u$ on an open subset. The projection formula gives the required nonzero intersection even if the closure has excess intersection at $3i$.

Thus a **single** nonzero intersection of complementary dimensions suffices. Failure for every $A$ would give a homologically nonzero, numerically trivial cycle $d$. Either an explicit witness or the equality of numerical and homological equivalence for this particular cycle would settle the family question. Restricting a witness to $u=1$ after the stated averages and then applying $P$ yields the missing algebraic direction on $X_{10}$. Algebraicity on just this one fiber could also hold independently of statement 2.

## 3. One inverse Lefschetz image that would suffice

Let $L$ be cup product with a rational ample divisor class on $T$. Its restriction to the split fiber is a multiple of the hyperplane class by weak Lefschetz, so $Ld=0$ by primitivity and the projection formula. Hard Lefschetz gives a unique
$$
\alpha=L^{-1}d\in H^4(T,\mathbf Q).
$$
It is of type $(2,2)$ and primitive since $L^2\alpha=0$. By the Hodge–Riemann relations $\int_T\alpha\,d=\int_T\alpha^2 L>0$. An algebraic representative of **this value** of the inverse would therefore work in §2. Hard Lefschetz alone gives the cohomological inverse. No algebraicity of the inverse is assumed.

Simple candidates illustrate the restriction. Products of divisors restrict to ambient classes. Cycles supported in other fibers restrict to zero at $3i$, and the self-intersection formula gives zero for cycles pushed from that fiber since its normal line is trivial. All these tests give zero. A useful candidate must have a horizontal component whose primitive restriction pairs nontrivially with the explicit graph sum.

[Supplement X](split-lines.md) pursues this test with limits of families of lines, computing the contributions from 405 particular planes. [Supplement Y](line-exclusion.md) shows that the full intersection vanishes for each horizontal component arising from a family of lines.
