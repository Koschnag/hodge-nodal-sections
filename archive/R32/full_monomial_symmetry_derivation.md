# R32 — Full projective monomial stabilizers of smooth conics

**Date:** 5 December 2026. Exact internal mathematical derivation. No novelty, external review, or formal-proof claim.

This note extends the precise symmetry scope of R31. It does not classify general conics.

## 1. Statement

Let \(K=\mathbf C(s)\), \(F=\overline K\), and
\[
\eta(s)=\frac{ks^5-1}{5s^6},\qquad k\ne0.
\]
Let \(Y_\eta:\sum z_i^5-5\eta\prod z_i=0\), let \(U\) be its coordinate torus, and let \(\pi:U\to N\) be the quotient used in R24–R31.

Write
\[
H=\{(\zeta_1,\ldots,\zeta_5)\in\mu_5^5:\prod\zeta_i=1\}/\mu_5
\simeq(\mathbf Z/5)^3,\qquad G=H\rtimes S_5.
\]
This is the standard projective monomial symmetry group; its order is \(125\cdot120=15000\). No assertion that this is the full abstract automorphism group of every special quintic is needed.

**Geometric claim.** Every nontrivial stabilizer in \(G\) of a torus-meeting smooth generic conic contains an involution. In particular, every smooth conic \(C\subset Y_{\eta(s),F}\) meeting \(U\) and having a nontrivial stabilizer in \(G\) is an \(H\)-phase image of a conic having nontrivial stabilizer in the pure coordinate permutation group \(S_5\).

The converse is immediate by conjugating a nontrivial permutation by the phase. Thus, for torus-meeting conics, the two collections actually agree. Conics not meeting \(U\) have zero quotient class.

Consequently, if \(W_G\) is the rational span of all quotient classes of smooth conics with nontrivial \(G\)-stabilizer, then
\[
W_G=W_{\mathrm{sym}},
\qquad
\boxed{W_G^{\operatorname{Gal}(F/K)}=0}
\]
by the explicitly inherited R31 theorem. The new proof does not assert \(W_G=0\), nor anything about conics with trivial \(G\)-stabilizer.

## 2. Reduction to prime order, with the projective phase quotient retained

The stabilizer of a conic in the finite group \(G\) is finite. If it is nontrivial, Cauchy's theorem supplies an element of prime order \(p\). Since the prime divisors of \(|G|\) are 2, 3 and 5, these are the only cases.

For calculations, fix a primitive fifth root \(\zeta\) and identify
\[
H=\{w=(w_0,\ldots,w_4)\in\mathbf F_5^5:\sum w_i=0\}/\langle(1,1,1,1,1)\rangle.
\]
This quotient is essential: a lift may be a scalar even though it represents the projective identity. The proof below works in \(H\), not in an incorrectly enlarged diagonal group.

For a permutation \(\sigma\), write its linear action on \(H\) as \(\sigma w\). Multiplication is
\[
(w,\sigma)(v,\tau)=(w+\sigma v,\sigma\tau).
\]

### Prime order 2 or 3

The projection of a prime-order element \(g=(w,\sigma)\) has the same order \(p\): \(H\) has exponent 5, so it has no nontrivial element of order 2 or 3. The equality \(g^p=1\) means
\[
N_\sigma w:=\sum_{j=0}^{p-1}\sigma^j w=0
\quad\text{in }H.
\]
Because \(p\) is invertible in \(\mathbf F_5\), set
\[
b=-p^{-1}\sum_{j=0}^{p-1}j\,\sigma^j w.
\]
The identity
\[
(1-\sigma)\sum_{j=0}^{p-1}j\sigma^j=N_\sigma-p
\]
gives \(b-\sigma b=w\). Therefore
\[
(b,1)^{-1}(w,\sigma)(b,1)=(0,\sigma).
\]
Every such mixed element is \(H\)-conjugate to a pure permutation. If it fixes \(C\), the conjugate conic is fixed by that pure permutation and lies in the R31 symmetry collection.

This proof handles transpositions, double transpositions and three-cycles. It does not invoke an unsupported coprime argument for order 5.

## 3. Mixed elements projecting to a five-cycle

Let \(g=(w,\sigma)\) project to a five-cycle. Choose a determinant-one diagonal lift with fifth roots of unity on the diagonal. Its fifth power as a linear monomial matrix is exactly the identity: the cycle traverses all five diagonal entries, whose product is 1. Thus no order-25 issue appears in this case.

Every ambient projective fixed point of \(g\) is an eigenpoint of this lift. Its five coordinates are nonzero. After scaling one coordinate to 1, all coordinates are fifth roots of unity, since the eigenvalue and all diagonal entries are fifth roots of unity. Thus at such a point
\[
z_i^5=1\quad\text{for all }i,\qquad \prod_i z_i=\theta\in\mu_5,
\]
and the quintic equation evaluates to
\[
5-5\eta\theta.
\]
An ambient fixed point belongs to \(Y_\eta\) only if \(\eta=\theta^{-1}\), hence only if \(\eta^5=1\). This is impossible for the nonconstant generic parameter.

A nontrivial order-five automorphism of a smooth conic, geometrically \(\mathbf P^1\), has fixed points over the algebraic closure. A trivial action would force its spanning plane into one ambient eigenspace; each ambient eigenspace of the monomial five-cycle has dimension one, so this is impossible. Consequently there is no smooth conic stabilized by such \(g\) over the generic nonconstant parameter.

**Important distinction.** Mixed five-cycles need not be \(H\)-conjugate to the pure five-cycle. For the standard cycle, the quotient \(H/(1-\sigma)H\) has order 5. The five classes can require different values \(\eta\in\mu_5\). The correct generic obstruction is \(\eta^5=1\), not always \(\eta=1\).

The exact group verifier checks all 3000 twisted five-cycles and all 15000 eigenpoints. It finds five phase-conjugacy classes of 25 twists each for a fixed five-cycle, and verifies the obstruction directly.

## 4. Nontrivial pure phase elements

Let \(1\ne h\in H\) stabilize a smooth conic \(C\). If a coordinate is identically zero on \(C\), then \(C\cap U=\varnothing\) and the quotient class is zero. Assume from now on that every coordinate form is nonzero.

The restriction of \(h\) to \(C\) cannot be projectively trivial: a nontrivial diagonal phase has no fixed point in the coordinate torus. Thus it induces an order-five automorphism of \(\mathbf P^1\).

Diagonalize this action on \(\mathbf P^1\). The three monomials \(X^2,XY,Y^2\) of its \(\mathcal O(2)\)-embedding have distinct eigencharacters. Allowing the scalar linearization, their exponents are
\[
a,\quad a+d,\quad a+2d
\qquad\text{in }\mathbf F_5,\quad d\ne0.
\]
Each of the five nonzero coordinate quadratics must therefore be a nonzero scalar multiple of one of these three monomials. Each group is occupied because the conic spans a plane, so the five coordinate forms span all of \(H^0(\mathbf P^1,\mathcal O(2))\).

Let \(n_0,n_1,n_2>0\) be the three group sizes, with \(n_0+n_1+n_2=5\). The determinant-one condition on the original phase lift gives
\[
0=\sum_i w_i
=5a+d(n_1+2n_2)
\quad\text{in }\mathbf F_5.
\]
Since \(3\le n_1+2n_2\le7\), it follows that \(n_1+2n_2=5\). Thus the only possible triples are
\[
(n_0,n_1,n_2)=(1,3,1)\quad\text{or}\quad(2,1,2).
\]

The first triple is impossible. The coefficient of \(X^{10}\) in the quintic identity would be the fifth power of the sole nonzero coordinate coefficient in the first group, and cannot vanish. Equivalently, the same obstruction appears at \(Y^{10}\).

After reordering coordinates, the remaining case has the form
\[
(z_1,z_2,z_3,z_4,z_5)
=(aX^2,bX^2,cXY,dY^2,eY^2),
\qquad abcde\ne0.
\]
The full quintic identity is exactly
\[
(a^5+b^5)X^{10}
+(c^5-5\eta abcde)X^5Y^5
+(d^5+e^5)Y^{10}=0.
\]
Consequently \(a^5+b^5=d^5+e^5=0\). Put
\[
\rho=-a/b\in\mu_5,\qquad \xi=-d/e\in\mu_5.
\]
The conic's spanning plane is
\[
z_1+\rho z_2=0,\qquad z_4+\xi z_5=0.
\]
It contains the isolated boundary line obtained by adding \(z_3=0\). Thus R24 applies directly.

More strongly, the allowed phase
\[
\operatorname{diag}(1,\rho,(\rho\xi)^{-1},1,\xi)\in H
\]
maps this plane to \(z_1+z_2=z_4+z_5=0\). On the original paired plane the quintic factors as
\[
z_3\left(z_3^4-\frac{5\eta}{\rho\xi}z_1^2z_4^2\right).
\]
Since \(\eta\ne0\), each smooth conic factor is one of
\[
z_3^2\pm\sqrt{\frac{5\eta}{\rho\xi}}\,z_1z_4.
\]
After the phase change, such a conic is invariant under the pure double transposition \((12)(45)\). This proves the stronger geometric inclusion in the R31 collection, not merely an isolated Chow-vanishing statement.

These are precisely phase images of the familiar I0 configuration. No new family is asserted.

## 5. Completion and a smaller exact symmetry-removal problem

The prime-order cases prove the geometric claim in §1. All phase conjugations and permutations have coefficients in \(\mathbf C\), hence are defined over the actual base \(K\). The quotient map is phase invariant, so the equality \(W_G=W_{\mathrm{sym}}\) is compatible with Galois action.

The R31 vanishing theorem now applies directly. Its dependencies on the prior R24/R28/R29/R30 Chow and base-change arguments remain unchanged. The general Hodge conjecture, the algebraicity of \(v_{11}\), and conics with trivial monomial stabilizer remain open.

There is also a stronger concrete simplification for the general-conic elimination problem, pointed out by root and checked here. Every torus-meeting smooth conic with nontrivial \(G\)-stabilizer over the generic parameter is fixed by an **involution**:

- A prime-order-two stabilizer is already an involution.
- A prime-order-three stabilizer is \(H\)-conjugate to a pure three-cycle. The R31 argument proves more than Chow vanishing: the conjugate conic is actually stabilized by an odd transposition. If the three-cycle acts trivially, the whole plane is pointwise fixed by a transposition; if it acts nontrivially, the only possible eigenconic has equation \(\alpha t^2+\beta uv\), fixed by the odd transposition \(u\leftrightarrow v\). The other two character spaces are impossible by the nonzero \(t=0\) quintic restriction. Conjugating this transposition back gives an involution in \(G\).
- A pure phase stabilizer forces the I0 configuration, which has an \(H\)-conjugate double-transposition stabilizer.
- A mixed five-cycle stabilizer is impossible.

The exhaustive exact group calculation gives:

| Objects in \(G\) | Number |
|---|---:|
| Involutions | 425 |
| Of these, projecting to a transposition | 50 |
| Of these, projecting to a double transposition | 375 |
| Elements of order 3 checked for phase conjugacy | 500 |

Therefore **425 involution fixed loci alone suffice** to describe the union of all nontrivially monomial-stabilized smooth conics in the torus-meeting generic setting. No additional order-three fixed loci are needed. An initial count of 675 loci (425 involutions and 250 order-three subgroups) was valid but redundant; this stronger geometric observation removes all 250 redundant order-three loci.

Every involution is \(H\)-conjugate to a transposition or double transposition. Thus the complement of these 425 loci is exactly the locus of conics with trivial full monomial stabilizer, within the declared torus-meeting smooth generic setting.

This is a finite reduction of the symmetry-removal task. It does not compute the saturated complement of those fixed loci, prove that it is empty, or establish that a nonsymmetric component exists. In particular, it does not replace the general-conic coefficient equations with a solved classification.

## 6. Reproduction and limits of computer checking

Run:
\[
\texttt{python full\_monomial\_symmetry\_verify.py}.
\]

The final program was executed successfully with exit code 0. It uses exact arithmetic, enumerates the projective phase quotient explicitly, and checks:

1. All 925 prime-order elements with permutation order 2 or 3, including explicit conjugating phases.
2. All 3000 twisted five-cycles, and their 15000 ambient eigenpoints.
3. The five distinct phase-conjugacy classes for a five-cycle.
4. Every allowed three-weight multiplicity pattern.
5. The exact quintic coefficient identity for the pure-phase case, the paired-plane factorization, the determinant-one phase normalization and the resulting double-transposition invariance.
6. The coordinate identities in the order-three argument that force an actual odd involution stabilizer.

The program writes full_monomial_symmetry_certificate.json; the successful output is in full_monomial_symmetry_verify.log. The \(\mathbf P^1\)-representation argument, Cauchy's theorem and the inherited Chow result are mathematical proofs and dependencies, not formally certified by this finite program.
