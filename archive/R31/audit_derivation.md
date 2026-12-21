# R31 independent audit: the affine boundary and projective completion

Date: 5 December 2026. This is an independent internal derivation and executable algebra audit, not an external referee report or formal proof-assistant verification.

## 1. Boundary a1=0: a second exact elimination

Write the restricted quintic as in the R30 report, with r=a3²!=0, alpha=a2^5!=0 and tau=eta*a2. A smooth invariant conic can be normalized to Q=Z²+uS²+vST+wT². The coefficients of its remainder, in descending S-degree, are

- E0=5r²u²−10ru+1;
- E1=5(2r²uv+r tau u²−2rv+tau u+u²);
- E2=5(2r²uw+r²v²+2r tau uv−2rw+tau v+2uv);
- E3=5(2r²vw+2r tau uw+r tau u+r tau v²+tau w+tau+2uw−2u+v²);
- E4=5(r²w²+2r tau vw+r tau v+2vw−2v);
- E5=−16alpha+5r tau w²+5r tau w+5w²−10w+1.

The independent verifier also derives this quintic directly from the five original coordinates z1=(S−a3Z)/2,z2=(S+a3Z)/2,z3=(T+Z)/2,z4=(T−Z)/2,z5=−a2T.

Set c=ru, q=r tau, R=r^5, and h(c)=5c²−10c+1. The letter q in this subsection is a scalar parameter, not the quotient morphism of the project. Its two possible c values are 1±2/sqrt(5), so c and c−1 are nonzero. The equations E1=E2=0 determine, without any further exceptional division,

v=V/r³,  V=−c[c+(c+1)q]/[2(c−1)],

w=W/r⁵,  W=c(cq+c+q)(3c²q+3c²−3cq−4c−2q)/[8(c−1)³].

After these substitutions,

40r^6(c−1)^4 E3=P(c,q,R),
1600r^8(c−1)^6 E4=J(c,q,R),

modulo h(c), where P and J are the explicit polynomials stored in the verifier and certificate. Both are linear in R. Their full resultant is

Res_R(P,J)=−(47c−5)/4 ·(16q+5c+1)²(8q+5c+1)·[128q²+(368−160c)q+9−15c],

again modulo h(c). Moreover

P_R=128[(c+1)q−2c],
Res_q(P_R,P|R=0)=−100663296(51275c−5413)/25.

Neither last scalar factor vanishes at a root of h: Res_c(h,47c−5)=−16 and Res_c(h,51275c−5413)=112720. Therefore P_R cannot vanish at an actual common zero of P,J. This covers the potentially free-R fibers; no branch is lost by solving R=−P(0)/P_R. Already this proves that all parameters, hence eta, are constant.

### Exact smooth classification

More is true and is independently checked:

- q=−(5c+1)/16 forces R=0, contrary to r!=0.
- q=−(5c+1)/8 forces 4uw−v²=0, contrary to smoothness.
- Thus smooth solutions are precisely the two roots of 128q²+(368−160c)q+9−15c for either root c of h, with R reconstructed as above and r any of its five fifth roots. Every reconstructed solution satisfies the original six coefficients; R, alpha and the conic determinant are nonzero. This yields exactly twenty normalized tuples (r,u,v,w,alpha,tau). This count is of these normalized parameters, not a count of all projective conics on any fixed quintic.

The final coefficient reconstructs

alpha=[1+(5q−10)w+5(q+1)w²]/16,
eta^5=q^5/(R alpha).

Eliminating c and q gives the exact fixed squarefree polynomial for zeta=eta^5:

180249344 zeta^4−88422411088 zeta³+3246872530979 zeta²−11502201690 zeta+360855=0.

The primary elimination agent obtained the identical quartic through different variables and an independently derived quadratic. No numerical fit or sampling is used. Conversely, the quadratic reconstruction establishes actual smooth conics at its special constant parameters. The boundary is therefore vertical, not empty everywhere. None can exist over a nonconstant eta(s).

Files: boundary_audit_verify.py and boundary_audit_certificate.json. All exact assertions passed.

## 2. Independent check of the c5=0 projective chart

The scope agent's homogeneous derivation was independently recomputed by dehomogenizing at T=1. Put t=W/T and P=u+vt+wt². After the highest coefficient forces eta*r=16/(5w²), the quintic remainder is exactly

1−A²B−10(1−AB)P+5(1−B)P²+16t^5−16t(A+P)(1+P)/w²,

with A=a²/r, B=ar². Its two highest remaining coefficients reproduce

v=−5(B−1)w³/32,
u=−(A+1)/2+75(B−1)²w^5/2048.

The next coefficient gives the linear relation in z=w^5

125(B−1)³z−2048[(3B−1)A+B−3]=0.

The independent derivation reproduces both remaining quadratics H0,H1 and their full resultant

Res_A(H0,H1)=−102400(B−1)^4(B+1)²(B²−18B+1).

The B=1 branch forces A=1 and falls in a plane through an isolated boundary line. The B!=1 branch has finite B; the gcd of the two leading A coefficients is 1, so at least one quadratic is genuine for each B and A is finite. B=0 is not a root of the resultant, hence a!=0 and A!=0. Then a^5=A²B,r^5=B²/A,w^5=z and eta^5=(16/5)^5 A/(B²z²) are all constant. The coefficient forcing eta*r*w!=0 was used before division by w or r. The r=0 and r=infinity plane charts are pointwise fixed by an odd transposition and are handled geometrically, not discarded.

Files: projective_boundary_independent_verify.py and projective_boundary_independent_certificate.json. All exact assertions passed.

## 3. Scope: all invariant plane types accounted for

For sigma=(12)(34), the ambient plus eigenspace V+ has coordinates (S,T,z5), dimension3, and the minus eigenspace V− has coordinates (D,E), dimension2. A smooth sigma-invariant conic spans a sigma-invariant projective plane. The possible vector-space eigen-dimensions of that plane are exactly (3,0),(2,1),(1,2).

- (3,0): both coordinate differences vanish; an odd transposition fixes every point, so the prior odd-action Chow result kills each class.
- (1,2): the plane contains the entire P(V−), namely the isolated boundary line S=T=z5=0. I checked the actual R24 statement in the canonical report: it covers ALL smooth conics whose spanning plane contains an isolated line, so this case is included. No unsupported inference from pairwise conic cancellation is required.
- (2,1): the complete parameter space is P²×P¹. Its chart with nonzero z5 coefficient is R30 plus the new a1=0/a2=0 calculation. The chart with zero z5 coefficient is exactly the independently checked chart in §2. Vanishing or infinite minus-coordinate slope gives odd pointwise symmetry. Pair exchange covers the remaining plus-coordinate normalization.

A smooth invariant conic in a (2,1) plane has an even equation: an odd eigen-equation factors as the minus-coordinate times a linear form, hence is reducible; an even equation with no minus-coordinate square is binary quadratic, also reducible over the algebraic closure. This proves that the conic ansatz covers all smooth invariant conics in these planes.

Consequently R24+R30+R31 cover every smooth conic fixed setwise by sigma, and by conjugation every double transposition. The Galois-invariant span conclusion still depends on the earlier R24/R28/R29 Chow theorems; R31 is not a new verification of their entire geometry. Phase images are harmless because the quotient map is phase-invariant. No assertion about conics lacking these symmetries, arbitrary curves, or the general Hodge conjecture follows.
