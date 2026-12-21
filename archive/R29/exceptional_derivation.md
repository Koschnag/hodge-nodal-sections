# R29 auxiliary result — the exceptional compatibility fibres at Δ=0

Date: 5 December 2026. Independent exact calculation for the parent research iteration. This proves a finite-image result for this specified conic ansatz, not the general Hodge conjecture or a statement about all algebraic cycles.

## Statement

Work over C. Suppose the original quintic factorization F=Q C in R28 holds, with Q=x S²+ST+y T²+b D0², and A B≠0. Consider the exceptional first-stage compatibility locus

    x=y=q,    q²+q−1=0.

Then the possible triples (A,B,p) form a finite set. This statement includes solutions at which the SECOND reconstruction matrix is singular and includes any positive-dimensional fibres in the variables (b,e1,e2,r). Consequently no component of this locus dominates a base with nonconstant η, where the original definitions imply η⁵=p⁵/(A²B²). The additional open conditions r≠0 and a smooth conic may only remove candidates and are not needed for this finite-image conclusion.

## 1. Complete binary factorization parametrization

Set

    u=−(5p+80q)/2,
    w=(5/2)p(q+1)−80q−40.

All solutions of the D0⁰ coefficient equations, and no others, are parametrized by p,v with

    c1=u+v,    c2=w−(q+1)v,
    c3=w+(q+1)v,    c4=u−v,
    A=−(5/2)pq+qv+40q−24,
    B=−(5/2)pq−qv+40q−24.

Indeed the 4×4 tridiagonal matrix M has rank three: its null direction is (1,−(q+1),q+1,−1). Its symmetric restriction is invertible, with determinant 2q≠0. The coefficient vector (−80,−160+5p,−160+5p,−80) is symmetric. Solving this restriction gives u,w, while v is the complete antisymmetric freedom. The outer coefficients give A=16+qc1 and B=16+qc4. The standalone script additionally verifies all six D0⁰ coefficients directly from F−QC.

## 2. Necessary equations which remain valid at singular reconstruction

With the actual variables e1,e2 (not their Δ-scaled versions), the D0² equations are

    L (b,e1,e2,r)^t = R,

    L = [[c1,q,0,−10A],
         [c2,1,q,0],
         [c3,q,1,5p],
         [c4,0,q,5p]],
    R = (−5p,−5p,0,10B)^t.

Let θ=det L and let n_b,n_1,n_2,n_r be the four column-replacement determinants. Every solution satisfies θ(b,e1,e2,r)=(n_b,n_1,n_2,n_r), including at θ=0. Multiplying the D0⁴ equations by θ² gives the necessary polynomial equations

    f=n_b n_1−5A n_r²−5p n_r θ=0,
    g=n_b n_2−5B θ²−5p n_r θ=0.

No division by θ is used. Therefore extraneous candidates may be present, but no actual solution is lost. For the finite-image upper bound, necessary equations suffice.

## 3. Exact elimination with z=v²

Exact reduction modulo q²+q−1 yields

    f+g=625 F(p,v²),
    f−g=1250 v G(p,v²).

The full polynomials are as follows:

    F(p,z) = [(736q−468)p−32576q+20224] z²
       + [(-12104q+7641)p³+(1042480q−646144)p²
          +(-27340288q+16898560)p+222298112q−137388032] z
       +(46980q−29475)p⁵+(-6072480q+3761760)p⁴
       +(299958720q−185397440)p³+(-7145748480q+4416322560)p²
       +(82671288320q−51093667840)p−373519810560q+230847938560,

    G(p,z) = (24q−12)z²
       + [(-502q+267)p²+(23680q−14592)p−375296q+231936]z
       +(2184q−1200)p⁴+(-197000q+121408)p³
       +(7599296q−4696384)p²+(-136552448q+84393984)p
       +922861568q−570359808.

For concise factorization notation put

    K1=p−352/31+(608/31)q,
    K2=p−16/3+8q,
    C3=p³+(-250353+502110q)p²/2081
          +(11750208−19143200q)p/2081
          +(-156024576+252488960q)/2081,
    L1=p−256/31+(400/31)q,
    C2=p²+(-22976+14624q)p/739+(170752−265984q)/739.

The exact identities are

    Res_z(F,G)=(26002401792−42072847872q) · p² K1⁴ K2 C3,
    F(p,0)=(46980q−29475) · L1 K2² C2.

Both scalar prefactors are nonzero for both roots of q²+q−1. All K_i,L1,C2,C3 are monic polynomials in p of the displayed positive degrees. These are exact rational polynomial identities in the number field, not fits to sample values.

## 4. Finiteness proof, including both exceptional subdivisions

If v=0, then F(p,0)=0, so p belongs to a finite set. This case is retained explicitly before dividing by v.

If v≠0, both F(p,z) and G(p,z) vanish for z=v². The nonzero resultant above restricts p to finitely many values. Moreover the leading coefficient of G as a quadratic polynomial in z is the constant 12(2q−1), which is nonzero and independent of p. Thus for every remaining p there are at most two z, and at most four v. This excludes every hidden vertical curve at a special p. Combined with v=0, (p,v) is finite. A and B are affine functions of p,v, so (A,B,p) is finite.

This also proves gcd(f,g)=1 in Q(q)[p,v]; the converse was checked independently by an exact bivariate polynomial gcd. The resultant-plus-leading-coefficient argument is provided to make the finite-image deduction explicit without relying solely on that gcd output.

The factorization gives a loose bound of 28 pairs (p,v) per q: at most four with v=0 and at most six possible p values each with four v when v≠0. No claim is made that every necessary candidate is an actual smooth conic. The proof does not need this bound.

Finally, from A=a1^(−5), B=a2^(−5), p=η/(a1²a2²), one obtains

    p⁵=η⁵ A²B².

For A B≠0 the finite set of triples yields finitely many η⁵. In particular it cannot dominate the nonconstant η(s) used in the original construction. A positive-dimensional solution set in b or r at fixed p,v does not change this conclusion.

## Reproduction and limits

`exceptional_verify.py` is self-contained and regenerates `exceptional_certificate.json`. It verifies directly the coefficients of the ORIGINAL F−QC polynomial, the complete binary parametrization, the D0² matrix and D0⁴ equations, the even/odd decomposition, both resultant factorization identities, and nonvanishing of the constant coefficients by exact polynomial gcds against q²+q−1. It uses no numerical root detection and performs no division by Δ or θ. Actual run: all assertions passed. No formal proof-assistant verification or external expert review is claimed.
