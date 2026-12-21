# R32 — Exhaustive F7 diagnostic in the seven-shape-variable chart

This is a finite-field diagnostic, not a proof of characteristic-zero nonexistence and not a classification of all conics over F7. It treats exactly the rational monic-shape chart below.

## Chart and exact enumeration

Work over F7 and put

f1=XY,
f2=(X−Y)(X−ellY), ell in F7 minus {0,1},
fi=X²+biXY+diY² for i=3,4,5.

Require every coordinate form squarefree, all ten coordinate roots pairwise distinct over the algebraic closure, and the five forms to span dimension3. The last three forms are enumerated as an unordered triple, accounting for coordinate permutations among indices3,4,5. Counts below are parameter representatives in this chart, not counts of projective conics or full isomorphism classes.

Every allowed monic quadratic is enumerated over F7. For two monic quadratics x²+b x+c and x²+d x+e their resultant is

(e−c)²−b(d−b)(e−c)+c(d−b)².

This formula is independently checked by the symbolic Sylvester determinant. Disjointness from f1 means di!=0; the other squarefreeness/disjointness conditions use the displayed exact discriminants and resultants. Rank3 is checked without assuming any additional symmetry.

## Weight reconstruction, including rank drops

Let N have columns f2^5,f3^5,f4^5,f5^5,−product(f_i), expressed on the eleven degree10 monomials. Delete the X5Y5 row to obtain B of size10×5. If v=(lambda2,lambda3,lambda4,lambda5,mu) is in ker B, recover

lambda1=−(deleted row of N)*v.

Then sum(lambda_i f_i^5)−mu product(f_i)=0. All projective kernel vectors are enumerated, including every vector when rank B is at most3; no rank-drop shape is discarded.

Require lambda1,...,lambda5 and mu all nonzero. Normalize lambda1=1. The fifth-power map is bijective on F7*, and its inverse is again fifth power, so set ci=lambda_i^5 and eta=mu/(5 product(ci)). The actual forms Qi=ci fi then satisfy the original quintic equation. Exclude eta^5=1, the singular quintic parameter; eta!=0 was already forced by mu!=0.

## Exact results

- 5 possible ell values.
- 14625 raw unordered triples of candidate shapes.
- 13197 shapes survive all pairwise-disjoint-root and rank3 conditions.
- rank B=5: 13099 shapes.
- rank B=4: 92 shapes.
- rank B=3: 6 shapes.
- No lower rank occurs in this enumeration.
- 38 projective weight vectors have all lambda_i and mu nonzero.
- 20 of those give eta^5!=1.
- Of these20, 2 come from rank B=4 and18 from rank B=3. Thus rank-drop handling is materially necessary.
- Every one of the20 has a nontrivial pure S5 stabilizer:14 have stabilizer order4 and6 have order8.
- Every point has an explicitly verified odd transposition fixing the image conic.
- Every full fixed-eta Jacobian in the prepared eleven-variable chart has rank10. No point with invertible full fixed-eta Jacobian and no nonsymmetric point is found in this finite chart. Rank10 alone does not establish singularity or a reduced positive-dimensional family.

The parameters eta are3 or4. The retained records include all forms, weights, full pure-permutation stabilizers, an explicit transposition and its induced plane matrix, and the fixed-eta Jacobian rank.

## Symmetry check

Write the five quadratic coefficient rows as V, of rank3. For each of the120 permutations sigma, solve V T=P_sigma V using an invertible3×3 row minor. Check all five rows and that T preserves the Veronese conic m0*m2−m1²=0. This checks setwise symmetry of the image conic, not just literal equality of parametrizations.

The independently verified transposition for every retained point is rechecked using SymPy inverse matrices. All twenty original polynomial identities, all discriminants and ten pairwise Sylvester resultants, rank3, and Jacobian rank10 are independently checked with SymPy. The full rank enumeration and projective-kernel enumeration are exact elementary Gaussian elimination over F7.

An optional field observation confirms that hidden phases cannot create an additional kind of geometric stabilizer in this particular chart: all ten roots lie in F49. A Möbius map preserving them is determined by three pairs of F49 points, hence has a representative over F49. Comparing transformed coordinate quadratics makes all relative diagonal phases lie in F49*. They also lie in mu5, whose intersection with F49* is trivial because gcd(5,48)=1. Thus a monomial stabilizer is projectively a pure permutation. The scan itself only enumerates pure permutations; its negative search conclusion does not need this observation, because all retained points already have explicit odd symmetries.

## Interpretation and limitations

This diagnostic does not show that the symmetry-free characteristic-zero locus is empty. Such a component need not have an F7-rational point in this chart; it can require an extension field, specialize outside the open conditions, or have different reduction. Rank10 at the retained points does not by itself tell whether the extra tangent direction is a reduced family direction or a nilpotent thickening. No unproved lifting claim is made for those points.

The completed exact local deformation result modulo17 in the separate general_deformation files supplies a different positive control: a point in the same distinct-root open with full Jacobian rank11, whose unique characteristic-zero formal branch retains the symmetry.

## Reproduction

Run finite_shape_scan.py. It writes finite_shape_scan_result.json and asserts all recorded counts and independent checks. The final successful output is in finite_shape_scan.log. No random seed, heuristic zero test, external service, or unbounded Groebner computation is used.
