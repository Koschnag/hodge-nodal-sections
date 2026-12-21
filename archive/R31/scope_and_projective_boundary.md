# R31 independent scope audit and projective boundary c5=0

Date: 5 December 2026. Internal exact derivation, no priority claim or external review.

## 1. Complete invariant-plane classification

Let sigma=(12)(34), S=z1+z2, T=z3+z4, D=z1-z2, E=z3-z4 and W=z5. The ambient vector space is the direct sum V+ with coordinates (S,T,W), dimension 3, and V− with coordinates (D,E), dimension 2. A sigma-invariant projective plane is a 3-dimensional invariant vector subspace U, so the possible dimensions (dim U+,dim U−) are exactly (3,0),(2,1),(1,2). This uses diagonalizability in characteristic zero; no further invariant-plane type exists.

- Type (3,0) is D=E=0. Each conic is fixed pointwise by the odd transposition (12); its pushed class vanishes by the earlier Chow antisymmetry theorem.
- Type (1,2) contains the entire line P(V−), namely S=T=W=0. This is one of the isolated boundary lines. The R24 theorem applies to ALL smooth conics in such a plane, not only invariant ones.
- Type (2,1) has equations aS+bT+cW=0 and dD+eE=0, with parameters in P²×P¹. The original Walcher chart is c*d !=0. If d=0 or e=0, the plane is pointwise fixed by (34) or (12), respectively; every curve class is zero. Otherwise the only additional projective chart beyond c!=0 is c=0. Pair exchange allows a!=0 there. It is the chart checked below.

For type (2,1), the plane involution acts by (T,W,E)->(T,W,-E). A smooth invariant conic has an eigen-equation under this involution. An eigen-equation of eigenvalue −1 equals E times a linear form in T,W, hence is reducible. Therefore every smooth invariant conic has the even form q(T,W)+bE². Its coefficient b is nonzero, since otherwise it is binary quadratic and reducible over the algebraic closure. This justifies the full ansatz without assuming a conic parameter patch.

If the original c!=0 chart is completed by R31's a1=0/a2=0 analysis, then R24+R30+the c=0 calculation below settle the Galoisinvariant span of ALL smooth sigma-invariant conics. Permuting coordinates yields the same statement for every double transposition in S5; phase images have the same quotient classes. This does not classify conics with no such symmetry, does not show individual geometric classes vanish, and does not settle the Hodge conjecture.

## 2. Original-coordinate derivation of the missing projective chart

Write the plane as S=-aT, D=-cE, with c!=0; put r=c². The coefficients a may vanish. Parametrize by

z1=(-aT-cE)/2, z2=(-aT+cE)/2, z3=(T+E)/2, z4=(T-E)/2, z5=W.

Sixteen times the restricted quintic is exactly

F=(1-a^5)T^5+10(1-a³r)T³E²+5(1-ar²)TE⁴+16W⁵−5eta W(a²T²-rE²)(T²-E²).

Let Q=E²+uT²+vTW+wW². Reducing F modulo Q gives six coefficients R0,...,R5 of T^(5-j)W^j. The exact verifier derives them directly. In particular

R5=16−5eta r w²,
R4=−5w[(ar²−1)w+2eta r v],
R3=−5[eta(a²+r+2ru)w+2(ar²−1)vw+eta r v²].

Thus any solution has eta*r*w !=0. Set

A=a²/r, B=ar², z=w^5.

No division by a or B has been made. Using eta*r=16/(5w²), the last three equations force

v=−5(B−1)w³/32,
u=−(A+1)/2+75(B−1)²z/2048.

The T³W² equation is exactly −5wL/2048, where

L=125(B−1)³z−2048[(3B−1)A+B−3].

### B=1

L=−4096(A−1), hence A=1. The other coefficients vanish for u=−1,v=0 and eta*r*w²=16/5. Since A=B=1, r=a², a^5=1 and c=±a. If c=a the plane is z1+a z3=z2+a z4=0; if c=−a exchange z3 and z4. Each contains at W=0 an isolated boundary line. The smooth conics here are phase-equivalent to the known I0 pair, and are covered by R24 over the actual K=C(s), eta(s)=(k s^5−1)/(5s^6).

The phase diag(a^-1,a^-1,1,1,a²) belongs to H since its coordinate product is 1, and sends the c=a plane to z1+z3=z2+z4=0. This identifies the required boundary line explicitly.

### B !=1

Solve z=2048[(3B−1)A+B−3]/[125(B−1)³]. Substitution into the remaining coefficients gives

R0=H0/[20(B−1)],
w² R1=−4H1/[5(B−1)²],

where

H0=(71B²+26B−1)A²−6(B²+30B+1)A−B²+26B+71,
H1=(31B²−14B−1)A²+(34B²−100B+34)A−B²−14B+31.

Their exact resultant is

Res_A(H0,H1)=−102400(B−1)^4(B+1)^2(B²−18B+1).

This is a nonzero polynomial. Under B!=1 only the three values B=-1 or B=9±4sqrt(5) remain. The two leading A coefficients have no common root: their difference is 40B(B+1), but at B=0 they are −1, and at B=-1 both equal44. Thus at least one is a genuine quadratic at every B; at most two A values remain for each B. This accounts for all degree-drop exceptions.

It follows that A,B,z are constants. All possible B values are nonzero, so a!=0 and A!=0. Since a^5=A²B and r^5=B²/A, the values a,r are constant over the algebraically closed constant field. Since w^5=z and w!=0, w is constant as well. Finally

eta^5=(16/5)^5 A/(B²z²)

is constant. Thus no solution on this branch exists over a nonconstant eta. There are at most six necessary (A,B,z) triples, not necessarily actual smooth conics, and their associated eta values are finite.

All divisions have been treated: c=0 geometrically; Q's E² coefficient nonzero by smoothness; r,w,eta forced nonzero by R5; B=1 separately; no division by a or A before nonzero B is established. No singular linear reconstruction is lost.

## 3. Ready-to-apply prior Chow criterion

R24 proves W_rand^Gal=0 for all smooth conics whose spanning plane contains an isolated boundary line. Its proof uses: (i) odd permutations act by −1 on CH1(N), (ii) individually fixed conics vanish, (iii) two conics residual to the line sum to zero after restriction to the torus and quotient, and (iv) the pairing is an actual Galois pairing over K=C(s), including exceptional k. The full I1 polynomial stays irreducible after the degree-6 base change; the square-root parameter has an odd valuation at a simple preimage. R24 does not assert W_rand=0.

For the new c=0 horizontal branch, one could use the I0 pairing directly instead of all of R24: eta(s) has five simple zeros for k!=0, so sqrt(5eta(s)) is not in C(s), and the two partner conics are Galois conjugate. Their sum is the plane section with the boundary line removed, hence zero in the open quotient Chow group.

## 4. Literature boundaries

Johannes Walcher, On the Arithmetic of D-brane Superpotentials. Lines and Conics on the Mirror Quintic, arXiv:1201.6427v1, https://arxiv.org/pdf/1201.6427. §3.5 equations (3.25)–(3.27) state precisely the one invariant / one anti-invariant plane ansatz and its phase absorption. §3.6 explicitly does not claim that all components have been identified or all found components are irreducible. §3.4 (3.23) records the I0 pair. Thus this projective-chart argument goes beyond merely treating nonzero a1,a2 normalizations, but does not justify a claim that ALL conics have been classified.

The paper's Abel–Jacobi statements cannot substitute for rational-equivalence/Chow assertions. R24 uses its own push-pull and orbit arguments. Existence/formulas of I0 and I1 are established literature, not a novelty claim.

## 5. Strongest next uncovered object after this closure

After the extension in Section 7, the next genuinely uncovered curve class is a smooth conic with trivial S5 stabilizer that is not an H-phase image of a conic with nontrivial S5 stabilizer. It can be represented by five binary quadratics f_i(u,v) whose span has dimension3, with no common zero, satisfying sum f_i^5=5eta product f_i. The relevant coefficients must dominate eta and be tested over the actual eta(s) field. Searching another normalization of a sigma-invariant plane would repeat the completed symmetry class.

A bounded independent alternative already recorded in R19 is to analyze the explicit obstruction cubic of the invariant Hodge locus and its 120-dimensional tangent kernel, rather than continue special low-degree curves. This remains conditional on independently rechecking the earlier exact Hodge-period claim. Neither conic-class exclusion nor a nonreduced Hodge locus yields nonalgebraicity by itself.

## 6. Verification

projective_boundary_verify.py independently derives F from five original coordinates, checks all six residues, triangular elimination, the B=1 case, the two quadratic substitutions, the full degree-2 resultant, the absence of simultaneous leading-coefficient failure, the eta^5 reconstruction, and both line pairings. It also checks the actual factor condition for the surviving I0 branch. It uses no numerical tests or Groebner basis. All exact assertions passed on SymPy1.14.0. An initial scalar-sign mismatch in the asserted R0 identity was corrected against the expanded polynomial; no failed run is counted as a passing verification.

## 7. Extension from involutions to every nontrivial S5 stabilizer

This argument was proposed by root and independently checked here. Once the double-transposition case is complete, the same invariant-span conclusion holds for all smooth conics with any nontrivial stabilizer in S5, as well as their H-phase images.

First, any conic stabilized by an odd permutation has pushed class zero by the already established Chow antisymmetry. It remains to consider a nontrivial subgroup of A5. By Cauchy's theorem it contains an element of prime order 2, 3 or 5. Order2 means a double transposition, already covered. The remaining two cases admit short direct arguments.

### Order 3

Conjugate the element to sigma=(123). Its ambient eigenspaces have dimensions 3,1,1. If its restriction to a smooth conic C is the identity, its projective span lies in the eigenvalue1 space {z1=z2=z3}; then (12) fixes C pointwise, and its class is zero.

Otherwise C is geometrically P1, and its nontrivial order3 automorphism has an O(2) representation with three distinct eigencharacters. This can be seen by diagonalizing the order3 PGL2 action: the monomials x²,xy,y² have three distinct weights modulo3. Consequently its spanning plane consists of one eigenvector from each of the ambient three eigenspaces. It can therefore be parametrized, with omega²+omega+1=0, as

z1=a t+u+v,
z2=a t+omega u+omega² v,
z3=a t+omega² u+omega v,
z4=b t,
z5=c t,

where (a,b,c) is nonzero. The odd permutation (23) is exactly u<->v on this plane.

The equation of an invariant conic is an eigenquadratic. The three possible character spaces are

weight0: span(t²,uv),
weight1: span(tu,v²),
weight2: span(tv,u²).

A conic of weight0 is fixed by (23), so its pushed class is zero. Suppose its weight is1 (the weight2 case follows by swapping u,v). Its equation is alpha tu+beta v², with alpha beta !=0 for smoothness. The image under (23) is alpha tv+beta u², a distinct irreducible conic of weight2. Both divide the restricted quintic F, so their product divides it. The quotient is linear, and invariant under sigma; hence it is a scalar multiple of t. This would force F|t=0=0. Directly from the original five coordinates,

F|t=0=15uv(u³+v³),

which is not the zero polynomial. This contradiction proves that only the individually Chow-zero weight0 case can occur. No generic-coordinate hypothesis on a,b,c is needed.

### Order 5

A nontrivial automorphism of P1 of order5 has fixed points over the algebraic closure. If the restriction to C is trivial, every point is fixed, so in either case an invariant smooth conic would contain an ambient fixed point of the 5-cycle. The ambient fixed points are exactly its five eigenpoints, proportional to (1,rho,rho²,rho³,rho⁴), rho^5=1. At all such points the quintic equation evaluates to 5−5eta. None lies on the quintic for the generic nonconstant eta. Hence no order5-invariant smooth conic exists there.

### Galoisinvariant span and exact scope

Let W_sym be the rational span of q_*[C∩U] for all smooth conics with nontrivial S5 stabilizer, and their H-phase images. All involved permutations and phases are defined over C, so each symmetry condition is preserved by Gal(overline(C(s))/C(s)). Any generator orbit is either individually zero, has zero orbit sum by the double-transposition theorem, or is empty by the order5 argument. Every element involves finitely many generators and thus finitely many Galois orbits. Averaging over the finite permutation action shows W_sym^Gal=0. This needs no independence of Chowclasses and no finite generation of the full space W_sym. H-phase images contribute the same q_* classes since q is H-invariant.

This says neither W_sym=0 nor that conics with trivial S5 stabilizer have any nonzero descended class. It merely identifies the next unexamined symmetry class. A conic can have trivial ordinary S5 stabilizer yet be a phase image of a covered conic, so the precise remaining scope excludes those images too.

The additional script permutation_symmetry_verify.py checks the full order3 restricted quintic, all character spaces, involution action, the t=0 obstruction, and the order5 fixed-point value exactly in Q[omega]/(omega²+omega+1). The representation-theoretic and Galois-span arguments are mathematical derivations, not formal computer verification.
