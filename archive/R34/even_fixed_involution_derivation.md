# R34 — Exclusion of a double-pair shape involution with even fixed form

## Statement

Work over an algebraically closed field of characteristic zero. Let five binary
quadratics have ten distinct projective roots, span the full three-dimensional
quadratic space, and have fifth powers of rank four. Suppose their unique
projective fifth-power relation has all five coefficients nonzero and their
product belongs to their fifth-power span.

Then there is no nonidentity involution of the parameter line which permutes
their five projective form lines as two pairs and one fixed line, with the fixed
quadratic in the positive eigenspace of the normalized quadratic action.

This is a classification of one possible root-shape involution, not a proof
that every five-form configuration has an involution. No Chow statement is
used. Together with the separate odd-fixed and single-transposition arguments,
it excludes all parameter-line involutions from the remaining full-support
five-form stratum.

## 1. Complete normalization

Normalize the nonidentity parameter involution to (x,y) -> (x,-y). Its action
on binary quadratics has a two-dimensional even eigenspace and the odd line
spanned by xy. The fixed form is even by the present hypothesis.

Scale the members of each exchanged pair so that the action literally swaps
them. Each pair is S+D, S-D, with S even and D a nonzero odd form. The odd
parts of the two pairs are proportional, so common scaling of the second pair
makes both odd parts the same D. If both pair means were proportional to the
fixed form, the five forms would span only two dimensions. Thus choose one
pair whose mean is independent of the fixed form.

Call these two even quadratics U (fixed form) and V (first mean). The five
forms can therefore be written, without losing any case, as

    U, V+D, V-D, T+D, T-D,    T=d U+e V,
    D²=R=a U²+b UV+c V².

U,V are a basis of the even space. Substitution of abstract U,V into the actual
quadratics is injective on their polynomial ring: they are an invertible linear
change of x²,y². Thus polynomial coefficient comparisons in U,V are valid.
This is a basis change in the invariant quadratic space, not an assertion that
an arbitrary GL2 transformation of the quotient lifts to PGL2 on (x,y). The
general quadratic R is retained throughout.

## 2. Consequences of the full-support relation and product condition

The unique fifth-power relation is even because its nonzero U⁵ coefficient
is fixed by the involution. Hence its coefficients are equal on each pair.
Put

    A=V⁵+10 V³R+5 VR²,
    B=T⁵+10 T³R+5 TR²,
    P=U(V²-R)(T²-R).

The even part of the fifth-power span is span(U⁵,A,B), and the full-support
relation expresses B in span(U⁵,A). U⁵ and A are independent: A is divisible
by V, whereas U⁵ is not; A cannot be identically zero because that would make
(V+D)⁵ and (V-D)⁵ proportional and hence the two quadratics proportional.
Thus product membership gives

    P=k U⁵+delta A.

Here delta is nonzero. Otherwise P would be a multiple of U⁵, incompatible
with ten distinct roots of the five factors.

Evaluating at U=0 now gives

    1+10c+5c²=0,
    e(e⁴+10c e²+5c²)=0.

The first equation follows from P(0,V)=0 and delta!=0; the second from
B in span(U⁵,A). Factoring the second using the first yields

    e(e²-1)(e²-5c²)=0.

The coefficient of U V⁴ in P is (1-c)(e²-c), which is nonzero: otherwise
U shares a root with a paired form, contrary to the ten-root condition.
Its coefficient in A is 10b(1+c). Therefore b!=0. Set U_new=b U and rescale
the fixed coordinate accordingly; this makes b=1, replaces a by a/b² and d
by d/b, and preserves all hypotheses.

Changing T to -T just exchanges and rescales the second pair, so the signs
of nonzero e are equivalent for this calculation. Write r²=5 and
c=-1+2r/5. Its other root is accounted for by r -> -r. It remains to examine

    e=0,    e=1,    e=r c=2-r.

Every denominator below is nonzero by the preceding equations and open
conditions; no parameter-dependent denominator is discarded.

## 3. Exact two-equation contradiction in each remaining case

After b=1, compare coefficients of U^j V^(5-j) in P=k U⁵+delta A for
j=1,2,3,4. The first two comparisons determine

    delta=(1-c)(e²-c)/(10(1+c)),
    a=[2de(1-c)-(1+e²-2c)-5 delta]/[10 delta(1+c)].

The last two comparisons are

    E3=(1-c)d²-2de+1-a(1+e²-2c)-10 delta a=0,
    E4=-d²+2a-2ade-5 delta a²=0.

Substitution of the displayed a leaves two polynomials in d over Q(r).
Their exact resultants, with the stated normalization, are:

| e | Res_d(E3,E4) | Norm to Q |
|---|---:|---:|
| 0 | (1175+525r)/8 | 625/16 |
| 1 | 225+100r | 625 |
| 2-r | 150+50r | 10000 |

Every norm is nonzero. Hence neither conjugate c and none of the possible
e values allows a common zero. This contradicts product membership and
completes the asserted exclusion. Even the remaining coefficients of the
pure B relation are unnecessary for this contradiction.

## Verification and limits

The accompanying exact SymPy program expands all pair sums and products,
checks the four coefficient equations, computes all three resultants over
Q(sqrt(5)), checks their norms, and also checks gcd(E3,E4)=1. It does not
numerically approximate roots. This is a symbolic algebra certificate of
the displayed calculation, not formal proof-assistant verification.

No assertion is made that the full-support five-form stratum is empty in
the absence of a parameter-line involution. The argument does not treat
other finite shape automorphisms or configurations without any symmetry.
