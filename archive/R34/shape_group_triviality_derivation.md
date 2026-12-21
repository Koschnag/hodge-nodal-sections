# R34 — The remaining full-support lower-rank stratum has trivial shape group

## Theorem and assumptions

Let K be an algebraically closed field of characteristic zero. Let f_1,...,f_5
be binary quadratics satisfying all of the following:

1. Their ten projective roots are distinct.
2. They span the three-dimensional space of binary quadratics.
3. V=span(f_1^5,...,f_5^5) has dimension four.
4. The unique relation among the five fifth powers has all five coefficients
   nonzero.
5. P=f_1...f_5 belongs to V.

Define the shape group Gamma as the group of PGL2 transformations which
permute the five projective lines K f_i. Then Gamma is trivial.

Consequently, any actual conic obtained from such forms by nonzero coordinate
scalings has trivial stabilizer in the projective monomial group
G=(mu_5)^3 semidirect S5. This is a necessary property of any remaining point;
the theorem does not prove that the stratum has a point, nor that it is empty.

## 1. Finiteness and possible prime orders

Gamma acts on the ten distinct roots, preserving their partition into the
five unordered root pairs. This action is faithful because a projective
linear transformation fixing three distinct points is the identity.
Therefore Gamma embeds in the wreath product C2 wr S5, whose order is
2^5*120=3840. Every prime divisor of |Gamma| is 2,3, or 5.

It is not necessary to assume that Gamma acts faithfully on the five form
lines at this stage. That unjustified shortcut is explicitly avoided.
Cauchy's theorem says that a nontrivial Gamma would have an element of
order two, three, or five.

## 2. Order two is completely excluded

Normalize a parameter involution to (x,y)->(x,-y). The even quadratic
eigenspace has dimension two, the odd one dimension one. On the five
form lines an involution has one of three permutation types.

### Identity permutation

At most one of the five distinct form lines can be odd. The three-dimensional
form span forces exactly one odd form, since otherwise all five would lie
in the even two-dimensional space. In a full-support relation its fifth
power is then the only odd summand and has nonzero coefficient, impossible.

### One transposition

The separate proof `single_transposition_derivation.md` is exhaustive for
the three fixed form lines and the exchanged pair. If one fixed form is
odd, the odd part of the relation would force the even mean of the pair
to vanish, making its members proportional. If all three fixed forms are
even, the legitimate invariant-space basis normalization makes them
U,V,U+V, while retaining D² as an arbitrary binary quadratic in U,V.

Product membership determines the pair product as
kappa(U²+UV+V²). The exact ideal calculation, with direct Bezout
certificates and the complementary normalization chart, forces three
possibilities. Every one has a fifth-power relation supported on only
four forms, contradicting the full-support assumption.

### Two transpositions

There is one fixed form. If it is odd, the complete normalized calculation
in `paired_involution_and_ulas_derivation.md`, section 2, gives either
proportional forms or a four-support relation. If it is even, the proof in
`even_fixed_involution_derivation.md` covers every normalization chart:

    U, V+D, V-D, (dU+eV)+D, (dU+eV)-D,
    D²=aU²+bUV+cV².

The rank-three form span ensures the first mean V may be chosen independent
of U. Coefficient comparison forces b!=0, allowing b=1, and reduces to
three cases over Q(sqrt(5)) up to sign and conjugation. Each is excluded by
a displayed nonzero resultant. Hence this final involution case is empty.

These are all involution permutation and eigencharacter cases.

## 3. Odd prime orders

For order three, diagonalize the parameter action. Its quadratic
eigenlines are x²,xy,y²; only xy is squarefree. An order-three permutation
of five lines is either the identity or a three-cycle with two fixed
lines. Either would require at least two distinct squarefree eigenlines,
impossible.

For order five, the permutation must be a five-cycle by the same eigenline
observation. Scale the forms to the orbit

    q_j=a zeta^(2j)x²+b zeta^j xy+c y²,

where zeta is primitive of order five. Disjoint roots force a,c!=0, and
the three-dimensional form span forces b!=0. Fourier transforming the
five orbit columns q_j^5 groups the coefficients of q_0^5 by x-exponent
modulo five. The supports of these five Fourier columns are disjoint.

Classes 0,1,4 are nonzero by c^5,5bc^4,5a^4b. Vanishing of class 2 would
require ac+2b²=0 and 2ac+b²=0 (coefficients of x²y⁸ and x⁷y³), impossible
since their linear coefficient matrix has determinant -3. Class 3 gives
the identical two factors using x³y⁷ and x⁸y². Thus all five Fourier
columns are nonzero, making the fifth powers independent. This contradicts
dimension four. The root verifier `odd_prime_symmetry_verify.py` checks
the displayed expansions and residue classes exactly.

All three possible prime orders are excluded. Therefore Gamma is trivial.

## 4. Faithful restriction of the monomial stabilizer

An actual conic is parametrized by Q_i=A_i f_i, with all A_i nonzero. Its
coordinate forms span the full quadratic space, so this is a Veronese
embedding followed by a linear plane embedding. Any projective monomial
automorphism preserving the conic induces a parameter automorphism and
permutes the projective f_i lines; hence it maps into Gamma.

This restriction has trivial kernel. If the induced parameter automorphism
is the identity, the ambient linear transformation fixes every conic point
projectively. Its restriction to the plane spanned by the nondegenerate
conic must be scalar. Consequently Q_sigma(i) is proportional to Q_i for
every coordinate. Distinct projective form lines force sigma=id, and then
all diagonal phases are the same common scalar. The projective monomial
element is the identity.

Thus the actual G-stabilizer injects into Gamma and is trivial.

## Dependencies and meaning

This theorem depends only on the explicit algebraic involution exclusions,
the elementary finite-group argument above, and the rank-four/full-support
assumptions. It does not depend on prior Hodge, period, Chow, or Galois
claims. The transfer from a lower-rank conic to assumptions 3–4 uses the
separately preserved R33-A Wronskian lower bound and the separation between
four-support and five-support relations.

Combining that separation with R33-A's classification gives a precise
distinction on the stated rank-three B stratum: the four-support branch
has known monomial involutions; every possible full-support branch has
trivial shape and monomial stabilizers. This distinction is not a
classification of the latter branch itself.
