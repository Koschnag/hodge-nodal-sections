# R32 — A full local deformation test beyond the symmetric ansatz

This is an exact internal computation. It does not classify the full Hilbert scheme and does not find a new nonsymmetric conic. It tests arbitrary plane/conic deformations at explicit points, rather than restricting the unknowns to an invariant ansatz.

## 1. Complete local Hilbert chart

Use the graph plane

z=(u,v,w,a u+b v+c w,d u+e v+f w)

and a general monic conic

Q=w²+q0 u²+q1 uv+q2 v²+q3 uw+q4 vw.

The six plane parameters and five conic parameters are all the local parameters of the Hilbert scheme of smooth plane conics in P4. A smooth conic spans its unique plane. The graph-plane projection and the monic conic coefficient are open conditions. There is no parameterization of P1 left to quotient out in this chart.

Divide F=sum(z_i^5)−5eta product(z_i) by Q as a polynomial in w. Since Q is monic, the division has polynomial coefficients over the integers and introduces no denominators. The remainder is homogeneous of degree5 and has w-degree at most1. Its eleven coefficients, on the monomials

u^5,u^4v,...,v^5,u^4w,u^3vw,...,v^4w,

are equations Phi_0,...,Phi_10. Thus the relative conic scheme is locally a scheme with eleven equations in eleven parameters over the base Z[eta]. No permutation symmetry was imposed on these eleven variables.

At a point F=QC, differentiating and reducing modulo Q gives

    delta F − C delta Q = 0 modulo Q.

The six plane-direction columns are the remainders of

    u*F_z4, v*F_z4, w*F_z4, u*F_z5, v*F_z5, w*F_z5.

The five conic-direction columns are the remainders of

    −C u², −C uv, −C v², −C uw, −C vw.

The displayed eleven-column matrix is therefore the FULL fixed-eta Jacobian of the local Hilbert equations.

## 2. First exact point, modulo13

The earlier normalized I2 sample has

(x,y,p,A,B,r,b)=(1,2,6,8,11,4,3),
(a1,a2,a3,eta)=(5,2,6,2).

Its graph plane is

z=(u,v,w,11u+2v+w,12u+4v+9w)

and its monic conic is

Q=w²−u²−uv−3uw−3v²+vw.

Direct original-coordinate substitution shows F=QC. The full fixed-eta Jacobian determinant is **4 modulo13**. The smooth-conic and smooth-quintic checks also pass. This point is not in the ten-distinct-coordinate-roots open: some coordinate hyperplanes are tangent. It nevertheless gives a valid complete Hilbert-chart deformation certificate.

## 3. Second point in the full distinct-root open, modulo17

A bounded modular search found the additional exact point

(x,y,p,A,B,r,b)=(4,7,3,5,10,13,4),
(a1,a2,a3,eta)=(6,14,4,3).

The graph plane and conic are

z=(u,v,w,13u+4v+w,16u+6v+6w),

Q=w²−5u²+8uv+8uw−8v²−vw.

Direct substitution gives F=QC with cubic

C=−6u³−6u²v−3u²w−5uv²+4uvw+7uw²+7v³−8v²w−4vw²−8w³.

The FULL fixed-eta Hilbert Jacobian determinant is **6 modulo17**.

The same conic has the following binary-quadratic parameterization in exactly the R31 prepared chart:

Q1=XY,
Q2=3(X−Y)(X−7Y),
Q3=4X²+XY−7Y²,
Q4=−X²+3XY−8Y²,
Q5=8X²−3XY−Y²,
eta=3.

The two graph-plane relations and the graph-conic equation hold after this substitution. The five forms satisfy sum(Qi^5)=15 product(Qi). Their span has dimension3, all five binary discriminants are nonzero, and all ten pairwise homogeneous resultants are nonzero. Hence their ten coordinate roots are distinct over the algebraic closure, and the conic meets the open locus required for the general root/shape approach. The prepared-chart open condition c*ell*(ell−1)*(ell*A3−C3) is nonzero; in particular ell*A3−C3=1 modulo17.

Independently differentiating all eleven prepared binary-form coefficient equations with respect to the eleven variables

(c,ell,A3,B3,C3,A4,B4,C4,A5,B5,C5)

gives Jacobian determinant **4 modulo17**. Thus two different complete local coordinate systems confirm isolation in each fixed smooth quintic.

The bounded search only produced the points; it is not used as an absence proof. Every final claim follows from the explicitly checked points and nonzero determinants.

## 4. What the modular determinant proves in characteristic zero

This step is essential: a modular computation is not simply being declared a complex classification.

Let B=Spec Z_(p)[eta] and let X be the scheme defined by the eleven full Hilbert equations in the chart above. At either displayed point x of characteristic p, the determinant of dPhi/d(the eleven parameters) is a unit. The standard Jacobian presentation criterion therefore makes X→B étale in a neighborhood of x. The residue field at x is Fp, the same as the residue field of b=(p,eta−eta0).

Consequently the completed local ring at x is isomorphic over the base to Z_p[[t]], where eta=eta0+t. All eleven conic parameters have unique formal lifts. At fixed eta=eta0, the lift is unique over Z_p; the associated étale finite-type neighborhood also has characteristic-zero points algebraic over Q. More generally the étale neighborhood dominates an open subset of the eta-base in characteristic zero. The nonzero determinants, smoothness and open-root conditions persist on a nonempty characteristic-zero open set.

This produces a complete local result, not a global count: there is a unique relative branch through the certified point, it is reduced and unramified over eta, and it has no additional fixed-eta infinitesimal deformation direction.

The verifier computes Hensel witnesses to p³ at both primes and checks the original equations there. These finite lifts are supplementary witnesses. All-order existence and uniqueness come from the invertible Jacobian/étale argument, not from extrapolating the finite computation.

## 5. Why this branch cannot break the symmetry

At each point tau=(12)(34) preserves the plane and conic. In graph coordinates, tau sends (u,v,w) to (v,u,z4). The verifier checks the plane and conic identities directly.

Tau is an automorphism of the full relative Hilbert scheme over the eta-base, not merely of a restricted invariant ansatz. It fixes the special point. Since the relative local scheme is étale with identical residue field, its completed local ring has only the identity base automorphism fixing the residue point. Therefore tau acts trivially on the unique formal deformation. Equivalently, applying tau to the unique lifted conic produces the same lifted conic.

The fixed-locus equations vanish in the completion and hence in the local ring (the local ring injects into its completion). Thus a neighborhood on the unique local component is contained in the tau-fixed locus. Its characteristic-zero branch retains the symmetry; there is no hidden infinitesimal or higher-order symmetry-breaking branch through either certified point.

For explicit Hensel witnesses the verifier also checks

c=1, a+b=0, d−e−fa=0

modulo p² and p³, and checks invariance of the lifted conic under (u,v,w)→(v,u,a u+b v+c w).

This conclusion requires no claim that every point of the old I2 component is étale. It also does not exclude other components, other special points with rank drops, or components specializing elsewhere. In particular it does not prove that the general symmetry-free locus is empty.

## 6. Files and actual checks

The standalone program general_deformation_verify.py rebuilds the two original points and full tangent matrices, verifies the nonzero determinants, constructs and checks Hensel witnesses through p³, verifies the full ten-distinct-root open at the modulo17 point, and differentiates the independently normalized eleven-equation chart. It writes general_deformation_certificate.json and its successful output is in general_deformation_verify.log.

An initial output serialization failed because SymPy integer entries in the matrix lists were not ordinary Python integers. The finalized file converts them explicitly; this was solely a JSON-output issue. Exploratory searches and the earlier multivariate finite-field factor-print attempt are not final tests and are not needed for reproduction.

All arithmetic in the final verifier is exact. The scheme-theoretic étale and fixed-locus arguments are mathematical derivations, not formal proof-assistant verification. No external review or scientific priority is claimed.
