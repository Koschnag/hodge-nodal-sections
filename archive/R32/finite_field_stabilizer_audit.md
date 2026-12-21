# R32 — Finite-field stabilizer audit for the F7 scan

This is a proof of the symmetry test's scope, not a proof of absence or lifting of conics.

Let \(C\subset\mathbf P^4_{\mathbf F_7}\) be a smooth conic given by an embedding
\[
[X:Y]\longmapsto[Q_1(X,Y):\cdots:Q_5(X,Y)],
\]
where the nonzero binary quadratics \(Q_i\) have coefficients in \(\mathbf F_7\), no common zero, and span a three-dimensional space. Assume the ten coordinate roots are pairwise distinct. More generally, the argument below needs only at least three distinct points in their union.

Every root lies in \(\mathbf P^1(\mathbf F_{49})\). Suppose a geometric projective monomial symmetry \(g=h\sigma\in H\rtimes S_5\) stabilizes \(C\). Since the parameterization is an embedding, \(g\) induces a unique Möbius map \(m\) of \(\mathbf P^1\). It permutes the union of coordinate roots, because the equation of each coordinate divisor is sent to a nonzero phase times another coordinate equation.

Choose three distinct roots. Their three images are again distinct \(\mathbf F_{49}\)-points. A projective transformation is uniquely determined by these ordered triples, and the transformation between two such triples is defined over \(\mathbf F_{49}\). Thus
\[
m\in\operatorname{PGL}_2(\mathbf F_{49}).
\]

Choose a representing matrix \(M\in\operatorname{GL}_2(\mathbf F_{49})\). The coordinate identities have the form
\[
Q_i\circ M=r_i\,Q_{\sigma(i)},\qquad r_i\in\mathbf F_{49}^{\times}.
\]
The scalars belong to \(\mathbf F_{49}\) by comparison of any nonzero coefficient. Projective equality with the action \(h\sigma\) gives
\[
r_i=\kappa h_i
\]
for a single common nonzero scalar \(\kappa\) over the algebraic closure. That scalar is constant: both coordinate tuples consist of degree-two homogeneous forms with no common factor, so a nonconstant rational common multiplier cannot occur. It follows that
\[
\frac{h_i}{h_j}=\frac{r_i}{r_j}
\in\mu_5\cap\mathbf F_{49}^{\times}.
\]
Since \(|\mathbf F_{49}^{\times}|=48\), this intersection is \(\{1\}\). All \(h_i\) are equal, and the phase is projectively trivial. Therefore
\[
\operatorname{Stab}_{H\rtimes S_5}(C)
=\operatorname{Stab}_{S_5}(C)
\]
for every conic in this scan's declared open set.

For \(\eta\ne0\) and \(\eta^5\ne1\), checking the **25 pure permutation involutions** is sufficient to detect any nontrivial geometric monomial stabilizer. The geometric prime-order argument from the full monomial audit remains valid in characteristic 7:

- the group primes are 2, 3 and 5, distinct from 7;
- an order-three invariant smooth conic acquires an odd involution, since its nonzero-character alternative contradicts the nonzero polynomial \(15uv(u^3+v^3)\), whose coefficient is \(1\) modulo 7;
- a five-cycle would require an ambient eigenpoint lying on the quintic, forcing \(\eta^5=1\).

Thus any nontrivial pure permutation stabilizer contains an involution. There are ten transpositions and fifteen double transpositions.

## Limits

The characteristic-7 assertion here is purely geometric. It does **not** transfer the older characteristic-zero Chow or elimination theorems to characteristic 7. A finite-field scan, even exhaustive in this open set, proves no absence over characteristic zero. A characteristic-zero existence conclusion needs an appropriate lift or other independent certificate.

The distinct-root condition excludes the paired I0 situation: there only two coordinate-root points occur, so the three-point descent argument does not apply and nontrivial phase stabilizers can exist. This illustrates the genuine limitation of the three-point argument: ten distinct roots are sufficient, not necessary, but at least three distinct roots are needed for this proof.
