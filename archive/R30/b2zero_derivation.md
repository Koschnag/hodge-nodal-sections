# R30 auxiliary theorem — the complete smooth b₂=0 chart has finite η-image

**Date:** 5 December 2026. **Status:** exact calculation completed within the stated conic ansatz. No claim about all conics on the quintic, all algebraic cycles, or the general Hodge conjecture.

## 1. Scope and conclusion

The latest R29-M research state explicitly leaves the b₂=0 chart open; its preceding reports contain no completed classification of this chart. We now treat the entire chart directly, including every singular stratum of the subsequent linear reconstruction.

Let

    Ffull=A(S⁵+10r S³Z²+5r²SZ⁴)
         +B(T⁵+10T³Z²+5TZ⁴)
         −16(S+T)⁵+5p(S+T)(S²−rZ²)(T²−Z²),
    Q=xS²+yT²+bZ²,
    C=c1S³+c2S²T+c3ST²+c4T³+Z²(e1S+e2T).

Assume Ffull=Q C over C and the conic Q is smooth. Smoothness is equivalent to xyb≠0, so scale Q and the inverse scale of C to normalize x=1. The proof shows that the resulting parameter pair (y,p) takes only finitely many values. Consequently (A,B,p) takes only finitely many values.

If additionally AB≠0, the original definitions A=a1^(−5), B=a2^(−5), p=η/(a1²a2²) give

    η⁵=p⁵/(A²B²).

Thus the entire smooth b₂=0 chart has finite η-image. In particular it contains no component dominating a nonconstant η-base. The restriction r≠0 is unnecessary for this stronger finite-image statement and may be imposed afterwards. Positive-dimensional solution fibres in b or r at fixed y,p are allowed by the proof and do not change η.

## 2. Complete solution of the Z⁰ equations

The six binary coefficient equations are

    c1=A−16,    c2=−80,
    c3+y c1=−160+5p,
    c4+y c2=−160+5p,
    y c3=−80,    y c4=B−16.

Since y≠0, they are equivalent to

    A=16+(5p−160)/y+80/y²,
    B=16+(5p−160)y+80y²,
    c1=A−16, c2=−80, c3=−80/y, c4=−160+5p+80y.

There is no exceptional binary reconstruction divisor in the allowed locus y≠0.

## 3. Necessary second-stage equations without determinant division

The four Z² equations are exactly

    L (b,e1,e2,r)^t = R,

    L = [[c1,1,0,−10A],
         [c2,0,1,0],
         [c3,y,0,5p],
         [c4,0,y,5p]],
    R = (−5p,−5p,0,10B)^t.

The remaining Z⁴ equations are

    b e1=5A r²+5p r,
    b e2=5B+5p r.

Let θ=det L and n_b,n_1,n_2,n_r be the four column-replacement determinants. Every solution of Lw=R satisfies θw=adj(L)R, including when θ=0. Therefore the following equations are necessary for every original solution:

    f=n_b n_1−5A n_r²−5p n_r θ=0,
    g=n_b n_2−5B θ²−5p n_r θ=0.

No inverse of L and no division by θ is used. It is harmless for these necessary equations to contain spurious candidates: only an upper bound on the possible parameter image is needed.

Define the actual polynomials

    F=−y⁴ f/800000,    G=y² g/800000.

Direct exact expansion proves F,G∈Z[p,y]. Their p-degrees are both five, with

    LC_p(F)=9y⁵,    LC_p(G)=−9y³.

The program and certificate contain the full coefficients, as well as θ and all Cramer numerators.

## 4. Exact resultant identity and complete finiteness proof

Using the standard resultant convention Res_p(F,G), the exact identity is

    Res_p(F,G)=2⁸⁴·3⁸·y¹⁷(y−1)⁷(y+1)¹⁵
       ·(y²−10y+5)²
       ·(y²−3y+1)⁵
       ·(5y²−10y+1)²
       ·(23y⁶−50y⁵−32y⁴+149y³−32y²−50y+23).

This is a nonzero polynomial of degree 63 in y. At any original solution with y≠0, both F and G vanish, so this resultant vanishes. Hence y belongs to a finite set. Every such y is explicitly included in the union of the displayed factors; no factor is thrown away on the grounds that reconstruction may become singular there.

For every fixed y≠0, F remains a genuine polynomial of degree five in p, because its leading coefficient is 9y⁵≠0. Thus it has at most five complex roots p. This rules out hidden positive-dimensional p-fibres at all special y, including y=±1 and the roots of the quadratic and sextic factors. Therefore (y,p) is finite. The formulas of §2 then prove finiteness of (A,B,p).

A loose upper bound on the necessary pairs is 14×5=70: the possible nonzero y are contained in two singleton roots, three quadratics, and one sextic. No claim is made that all these candidates are genuine smooth conics. The finite-image conclusion does not need the bound or any solution reconstruction.

The finite η-image conclusion follows exactly as stated in §1. It applies without separating θ=0, without assuming the second-stage fibre is zero-dimensional, and without assuming any Hodge or Tate conjecture.

## 5. Executed checks and reproducibility

The self-contained script `b2zero_verify.py` regenerates `b2zero_certificate.json` and performs:

1. Direct expansion of the original Ffull−QC and exact verification of all Z⁰ identities.
2. Direct matching of its Z² and Z⁴ coefficients with the stated linear and quadratic systems.
3. Exact determinant construction of all necessary polynomials without determinant inversion.
4. Exact integer-coefficient verification and the two leading-coefficient identities.
5. Exact computation and complete factorization check of Res_p(F,G).
6. An additional exact specialization at y=2, with a freshly recalculated univariate resultant. Its nonzero value is

       −10021512343299133912652872384336996486241845248.

The full resultant identity, rather than this supplementary specialization, is the certificate for all y. The last complete run exited successfully with all assertions passed. No floating-point zero tests, fitted polynomials, external expert review, or formal proof-assistant verification are claimed.

This work does not decide the remaining components in the b₂≠0 chart. Nor does it classify conics outside the original plane/conic ansatz or exclude special fixed-η conics in this chart.
