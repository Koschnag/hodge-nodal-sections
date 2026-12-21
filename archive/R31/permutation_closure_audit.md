# Independent logical audit: closure for nontrivial permutation stabilizers

This audit checks the group-theoretic and geometric closure only. It accepts the explicitly identified R24/R28/R30 Chow statements and R31 chart computations as dependencies; it does not reprove them. No logical gap was found in the following restricted conclusion.

Let `K=C(s)` and let the Dwork parameter `eta(s)` be the actual nonconstant parameter. Let `Wsym` be the rational span of quotient classes of smooth conics with nontrivial stabilizer in the **pure permutation group S5**. Then the cited results imply

\[
W_{\mathrm{sym}}^{\operatorname{Gal}(\overline K/K)}=0.
\]

The same class span covers their constant phase translates because the quotient map is phase-invariant. This does not classify every conic whose stabilizer in the full semidirect product contains a nontrivial mixed phase-permutation element.

## Invariant planes and order two

A smooth conic spans a unique projective plane. Any automorphism stabilizing the conic also stabilizes its plane. For a double transposition the ambient plus and minus eigenspaces have dimensions 3 and 2. A 3-dimensional invariant vector subspace therefore has dimensions `(3,0)`, `(2,1)` or `(1,2)` in these eigenspaces.

- `(3,0)` is pointwise fixed by an odd transposition.
- `(1,2)` contains the full minus eigenline, which is an isolated boundary line covered by R24.
- `(2,1)` has exactly one invariant and one anti-invariant linear equation. Cases where either paired difference is zero have an odd pointwise stabilizer. Otherwise the coefficient of z5 in the invariant equation is either nonzero (original Walcher chart with all R31 parameter boundaries) or zero (the independently computed projective boundary). These alternatives are exhaustive.

A smooth invariant conic in the `(2,1)` plane must have an even defining quadratic with nonzero squared-minus-coordinate coefficient. An odd defining quadratic factors as minus coordinate times a linear form; an even quadratic without that squared coefficient is binary and splits over the algebraic closure. Thus the ansatz is geometrically complete for this case.

## Order three

A 3-cycle has ambient eigenspace dimensions 3, 1, 1. If its projective action on the conic is trivial, it is trivial on its spanning plane: a projective transformation fixing every point of a spanning nonsingular conic is the identity on the plane. The plane must lie in an ambient scalar eigenspace; only the 3-dimensional fixed eigenspace can contain it. Hence it is pointwise fixed by a transposition among the three cycled coordinates, giving zero class.

If the induced action is nontrivial, it has order three on P1. Its action on the complete degree-two linear system has the three distinct weights `1,omega,omega²` up to common scalar. Therefore the plane has one vector in each ambient eigenspace. Rescaling its two nontrivial eigenvectors gives exactly

\[
(at+u+v,\ at+\omega u+\omega^2v,\ at+\omega^2u+\omega v,\ bt,\ ct).
\]

The odd transposition `(23)` acts as `u<->v`. A character-zero quadratic is a linear combination of `t²` and `uv`, hence is fixed by this odd transposition and has zero quotient class.

A character-one or character-two smooth conic has equation `Q=alpha*t*u+beta*v²` or its swap `Q'`, with both coefficients nonzero by smoothness. The two quadrics are distinct irreducibles. Since the restricted quintic is invariant under the odd swap, both divide it, and their product divides it. The product has character zero. The residual linear form must also have character zero and is therefore a scalar multiple of `t`. This would make the restricted quintic divisible by `t`. But its exact restriction at `t=0` is

\[
15uv(u^3+v^3)\ne0.
\]

This contradiction excludes the nonzero-character cases, independently of all choices of `a,b,c` and `eta`.

## Order five

A 5-cycle has five 1-dimensional ambient eigenspaces. It cannot act projectively trivially on a spanning plane. Its nontrivial action on a smooth conic is an order-five automorphism of P1 and therefore has two fixed points over the algebraic closure. These must be ambient eigenpoints. Up to permutation and scale, each eigenpoint has coordinates

\[
(1,\rho,\rho^2,\rho^3,\rho^4),\qquad\rho^5=1.
\]

At every such point the Dwork equation is `5-5eta`. Thus a stabilized conic would force `eta=1`, impossible over the actual nonconstant parameter field. No order-five invariant conic occurs there.

## Group closure and Galois invariants

An odd stabilizer element directly makes the quotient class zero by the prior sign-action theorem. Otherwise a nontrivial stabilizer is a subgroup of A5. Cauchy's theorem supplies an element of prime order 2, 3 or 5; these are exactly the types above. No classification of all finite subgroups of PGL2 is needed.

For the resulting **span** statement one must use finite-orbit averaging. A sum of invariant-free subspaces is not declared invariant-free without explanation. Each stabilizer family for a fixed permutation is Galois-stable, since the permutation is defined over the constant field. Every conic is defined by finitely many algebraic coefficients and has a finite Galois orbit. An invariant class is a finite rational combination of such generator classes. Collect their finite orbits and average over the resulting finite Galois quotient. The averaged generator in every double-transposition family is zero by the cited span theorem; order-three and odd-stabilizer generators are individually zero; order-five generators do not exist. Thus the invariant class is zero. This also handles possible extra Chow relations and requires no global finite-dimensionality assertion.

The audit supports exactly this geometric and arithmetic closure. It gives no claim that every individual double-transposition conic is Chow-zero, no classification of conics with trivial permutation stabilizer, and no conclusion on all mixed phase-permutation stabilizers or on the general Hodge conjecture.
