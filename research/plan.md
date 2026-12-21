# Research plan and proof standards

**21 December 2026.** The target is the rational [Hodge conjecture](https://www.claymath.org/millennium/hodge-conjecture/) for every smooth complex projective variety and every codimension. The following work is AI-assisted and unrefereed. A successful finite check only establishes its stated finite claim.

## What was attempted and where it stops

| Step | Evidence | Status and next decisive test |
| --- | --- | --- |
| Recover previous branches | [Index, files and replay commands](../archive/continuation/README.md) | Selected checks replayed. Several historical references have no separate public copy. |
| Move supports with lower degrees | [Supplement A](../papers/residual.md) | Proof in prose, elementary identities checked. Try to lower the sufficient degree by generating the ideal of a union more efficiently. |
| Isolate the universal condition | [Supplement B](../papers/simultaneous-equivalence.md) | Equivalence using Thomas. The proof from an input in the algebraic cycle group cannot start from an arbitrary Hodge class. |
| Test a determinant cycle on the special fiber | [Supplement C](../papers/invariant-test.md) | General conditional criterion. Supplement G rules out its use at coefficient 10, including on correspondences outside the automorphism algebra. |
| Check a whole fiber | [Supplement D](../papers/fermat.md) | Full primitive space at the Fermat point. Its algebraicity was known. The calculation does not prove that the extra classes deform. |
| Continue the mixed-pole calculation | [Supplement E](../papers/mixed.md) | Two classifications and an explicit genus-one family. The third classification is completed in F. |
| Complete the mixed system | [Supplement F](../papers/mixed-completion.md) | The three cases exhaust the given system. The passage back to the twist is restricted to the geometric noncube case and total finite pole degree three. |
| Determine allowed endomorphisms | [Supplement G](../papers/frobenius-obstruction.md) | Point counts, both splitting types and power stability. The skew action vanishes for every algebraic correspondence at coefficient 10. |
| Reduce tensors on powers | [Supplement H](../papers/tensor-reduction.md) | An algebraic tensor breaking special orthogonal symmetry gives a rank-one projector. The three-case generator table uses the volume input. |
| Test odd powers and fields of definition | [Supplement I](../papers/odd-tensors.md) | Projected classes descend to $\mathbf Q(\sqrt{19})$. A nonzero projected algebraic class on the cube suffices even over $\mathbf C$. A positive example is still missing. |
| Detect surface and cube projections | [Supplement J](../papers/fermat-five.md) | One fixed intersection for a surface and four for the cube. Both degree-12 controls vanish. |
| Compute a projected norm | [Supplement K](../papers/five-period.md) | The precision $5^{60}$ and degree bound $10^{15}$ give an exact formula for the stated integral surfaces. Algebraic liftability is still open. |
| Select the marked conic component | [Supplement L](../papers/conic-sign.md) | The 576 chart images give a quotient of degree at most 328. Z proves nonsquareness by an odd stabilizer. |
| Seek an odd-degree witness | [Supplement M](../papers/four-symmetry.md) | A rank-six Gram solution would suffice. Spans stable under a full four-coordinate permutation group are excluded. |
| Resolve the two signs | [Supplement N](../papers/plane-signs.md) | The two divided period tests retain only $(-,+)$. |
| Construct a special cycle | [Supplement O](../papers/plane-candidate.md) | The class of 405 planes survives. An embedded lift of the reduced union is obstructed even after replacing all 81 monomial planes by any other 81. |
| Check all remaining directions of that class | [Supplement P](../papers/pair-periods.md) | Scaled period tests vanish modulo $5^{60}$. T supplies a separate proof of exact vanishing. |
| Test cubic reductions | [Supplement Q](../papers/cubic-reduction.md) | Pure-cube reductions of integral representations are excluded. The optional cyclic numerical exploration has no accepted witness. |
| Prove Betti rationality | [Supplement R](../papers/horizontal.md) | Exact rational horizontal solution, fixed part of dimension one and nonzero projection. |
| Normalize at a second algebraic point | [Supplement S](../papers/split-transport.md) | 405 graph planes, 31 middle traces and Principle B. The full transported class is separate from the projected line treated in AI. |
| Settle the infinite period identities | [Supplement T](../papers/formal-lift.md) | Comparison in the common reduction disk yields the identities, formal lifts and a degree-independent restriction. |
| Seek a cycle on the total space | [Supplement U](../papers/total-space.md) | One nonzero intersection would suffice. Hard Lefschetz gives a cohomology class. No algebraic witness is known here. |
| Compute the local Hodge germ | [Supplement V](../papers/hodge-germ.md) | The invariant germ is the new curve. The full kernel has three directions. The cubic and corrected quartic vanish. |
| Integrate the three tangent directions | [Supplement W](../papers/three-parameters.md) | Three explicit parameters. The polynomial and rank tests give a proposed proof of the smooth marked germ. A relative cycle is still open. |
| Find moving line components | [Supplement X](../papers/split-lines.md) | 729 nonics contributing 334611 in total from the selected planes. Y determines the residual sum without computing the global grouping. |
| Test all curves of lines | [Supplement Y](../papers/line-exclusion.md) | Every curve of lines gives zero after projection. The residual sum in X is exactly $-334611$ and the total vanishes on each horizontal component. |
| Decide the sign for the marked conic | [Supplement Z](../papers/conic-exclusion.md) | Four exact rank tests force an odd symmetry and zero projection. Other conic components have not been exhausted. |
| Cover the dihedral chart | [Supplement AA](../papers/dihedral-exclusion.md) | All ten partitions fail a joint determinant test. A valuation argument controls reduction. Cyclic spans remain open. |
| Minimize a split representative | [Supplement AB](../papers/split-minimum.md) | An integral third of the earlier class on 135 planes, optimal among plane sums. The reduced minimizers do not lift as embedded schemes along the curve. |
| Test reduced complete intersections | [Supplement AC](../papers/split-incidence.md) | Under the stated degree and Hodge conditions the remaining plane unions would be three-cubic intersections with projected multiplicity 1 up to sign. |
| Classify the remaining intersections | [Supplement AD](../papers/split-catalog.md) | All 42 types fail the first derivative in every tested orientation, with a proof of coverage. |
| Test coordinate rotations | [Supplement AE](../papers/block-rotation.md) | Multiplying a triple by a primitive cube root cannot preserve a six-cubic span. |
| Use equivariant obstructions | [Supplement AF](../papers/equivariant-bundle.md) | A two-dimensional invariant obstruction space would suffice for the prescribed bundle class. |
| Test equivariant extensions | [Supplement AG](../papers/extension-bounds.md) | A lower bound excludes the connected six-type filtration even allowing all multiplicities. |
| Check all fourteen types | [Supplement AH](../papers/orbit-bound.md) | The exact integer certificate excludes the dimension-two criterion on these filtrations. |
| Construct the invariant class directly | [Supplement AI](../papers/nodal-quadric.pdf) | The nodal quadric gives a proposed positive construction. The tube pairing and divisor argument need independent review. |

## Next run

The [next review](next-run.md) starts with the proposed positive nodal construction. The earlier conditional tests below remain separate research questions. The [literature assessment](literature-update.md) separates transferable hypotheses from results limited to other families. A direct cubic representation on the target outside the exclusions in M, Q, AA and AE remains open.

## Longer-term research questions

1. **Seek a different cycle for U.** The line construction is exhausted by Y. The marked conic component of L is also excluded by Z. Try a different component or higher-degree curves. For a relative construction, find a horizontal family whose full specialization at the split fiber pairs nontrivially with the graph sum. Include the degree of the incidence map, all residual curves and their scheme multiplicities. Use the explicit three-parameter locus of W to test whether a proposed cycle can deform with the marked class. Algebraicity at the single target fiber would also be useful even if the representative does not deform.
2. **Algebraize a representative.** The exact period identities are now accounted for in T. The remaining step is to realize a nonzero projection by an algebraic cycle. For a formal approach, seek actual compatible perfect complexes of bounded presentation or a flat subscheme with a specified Hilbert polynomial. Verify their cycle classes. The continuous group statements do not produce those objects. With the four large orbits fixed, up to 107 monomial planes cannot repair the contact obstruction of O. For unramified lifting the exclusion covers every reduced choice of monomial planes.
3. **Other conic surfaces.** Separate the remaining intrinsic conic components from the orbit treated in Z. A starting test is to bound both degrees of the plane image in Z from below by independent ranks, using the full bounds for the union. Subtract the resulting lower bounds from the compact intersection numbers before searching further. For variants with different symmetry, check the sign action and generic multiplicity afresh. A candidate needs a nonzero projection on an individual surface.
4. **Odd degree.** Look for a surface of odd degree or an integral cycle with odd middle multidegree on the cube. A rank-six Gram representation of $F_{10}$ would give degree 27. Retain the cyclic and smaller stabilizer cases from the [archived Gram search](../archive/continuation/notes/Kubikflaechen-Fermatkontrolle-und-Isolation.md). Use the exclusions of M, Q, AA and AE to prune candidates, checking the integral model before applying Q. Check equality of all 462 sextic coefficients before accepting a representation.
5. **Incidences on powers.** For a codimension-six cycle on $X_{5/3}^3$ use the four special-fiber intersections of J. A positive projected square is equivalent to at least one nonzero entry. On $X_{5/3}^2$, seek $J(PCP)>0$ as in G. A representative supported over a proper closed subset of the second factor would suffice for algebraicity. A cycle extending over the smooth pencil faces the monodromy obstruction in C.
6. **Higher powers and auxiliary equations.** Apply the infinitesimal action in Supplement H before attempting to interpret a large algebraic tensor. A zero result places that tensor in the full special orthogonal invariants. For the twist equations, record pole orders in the actual coefficient field. Repeating the degree-three noncube search with all $d$-pole orders 3 or 6 is ruled out by F. A higher-degree chart or a genuinely different field would require fresh analysis.
7. **Universal problem.** Work backwards from condition 3 of Supplement B. Find a construction of a nodal divisor and a lifting homology class from Hodge data alone. Audit every use of algebraic bundles, supports, inverses of Lefschetz maps and extension from a family. A proof for one parameter, all sextics, or all hypersurfaces would still need a valid reduction covering arbitrary varieties.

## Working rules for AI-assisted proofs

* Freeze a precise statement before generating a proof. Record the ground field, quantifiers, degree, coefficients, maps, all excluded loci and the desired conclusion. Keep the original statement alongside each weaker verified lemma.
* Track each input as a published theorem, preprint dependency, argument in prose, exact computation, numerical observation or open hypothesis. Quote the theorem number and check its hypotheses at the parameter actually used. [Zheng, Example 1.1 and Theorem 16.1](https://hexagonmath.org/pdf/2612.04681v1#page=1) is the external volume input for Supplement C. Its very general Hodge theorem cannot by itself decide $t=5/3$.
* Assign separate construction and falsification passes. Ask for the smallest counterexample to each implication, including specializations with vanishing pivots. For rational functions, check the complement of every denominator chart. For scheme calculations, track saturation, multiplicity, base change and rank jumps.
* Before a large search, specify the witness and the independent checker. Use exact polynomial identities, resultant factors, minors, substitutions and negative controls. Check the original equations after any elimination. A finite-field rank may certify a nonzero minor in characteristic zero with a valid integral model. It does not generally lift a mod-prime solution. A nonsingular lift is a different claim.
* Keep the formal target independent of proof generation. A kernel-accepted theorem about the wrong proposition is still the wrong theorem. Inspect printed axioms, definitions and typeclass instances. Check the correspondence between a formal integer calculation and any assertion about cohomology separately.
* Publish failed attempts with their scope and corrections. A timeout is an unresolved computation. Retain the checked source, exact inputs and a small command that reproduces each positive result.

## Tools and checks

The [replay driver](../checks/replay.py) includes AB, AC, AD verification, AF, AG, AH and the nodal arithmetic by default. AA uses `--dihedral`. Regenerate the catalogue for AD with `--catalog`. From the repository root, with the dependencies in [requirements.txt](../requirements.txt), run

```sh
python3 -B checks/replay.py
OPENBLAS_NUM_THREADS=1 python3 -B checks/replay.py --full --archive --family --conic --dihedral --catalog
lean checks/Patterns.lean
lean checks/Residual.lean
lean checks/TwoPrimes.lean
lean checks/FiveBounds.lean
gp -q -f checks/five_period.gp
```

The second command requires Singular for AA, PARI/GP, a C17 compiler named `cc` and the GMP development library for W. The option `--conic` for Z also needs C++17 and the FLINT 3 development library. The option `--family` selects the full polynomial certificate. Set `FAMILY_OPENMP=1 OMP_NUM_THREADS=4` for optional parallel compilation and execution with an OpenMP compiler. The optional floating-point exploration in Q runs separately and does not count as a proof. The archive has additional [Coq, Singular, C and Lean commands](../archive/continuation/README.md). The release checks also worked with Python 3.13.5, SymPy 1.13.3 and NumPy 2.2.4. The four main Lean files use Std and were checked with Lean 4.36.0. They can also be requested with the driver's `--lean` option in a configured environment.

| Tool | Appropriate use here | Limit |
| --- | --- | --- |
| [Lean 4](https://lean-lang.org/) and [mathlib](https://github.com/leanprover-community/mathlib4) | Formalize finite identities, rank and incidence lemmas with explicit statements. | The geometric theorems in these notes have not been formalized. |
| [Lean Blueprint](https://github.com/PatrickMassot/leanblueprint) | Maintain the map from lemmas in prose to formal declarations. | A dependency graph alone cannot establish the lemmas. |
| [Lean LSP MCP](https://github.com/oOo0oOo/lean-lsp-mcp) | Give a proof assistant local goals, diagnostics and search feedback. | Treat suggestions as unverified until elaboration and kernel checking. |
| [Lean Comparator](https://github.com/leanprover/comparator) | Compare a proposed formal solution with a separately specified challenge under an explicit trust policy. | The challenge still needs a mathematical review. |
| [Singular](https://www.singular.uni-kl.de/), [SymPy](https://www.sympy.org/), [PARI/GP](https://pari.math.u-bordeaux.fr/) | Factorization, elimination, local tests and independent arithmetic. | Always state the coefficient field and exactness of the algorithm. |

The tools in the table are recommendations. This release used Lean, Coq, SymPy, NumPy, PARI/GP, Singular and a C compiler. It did not use Blueprint, LSP MCP or Comparator to certify the manuscripts.

A public Git commit is a reproducibility record. The [Clay Mathematics Institute rules](https://www.claymath.org/millennium-problems/rules/) require a qualifying publication, at least two years after publication and general acceptance in the mathematics community. No proposed solution has been submitted.
