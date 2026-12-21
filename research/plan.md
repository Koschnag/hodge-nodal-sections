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

## Next research questions in order

1. **Direct test on the cube.** Seek a codimension-six cycle $Z$ on $X_{5/3}^3$ with $\deg(Z\cdot(P^{\otimes3})_*Z)>0$. Verify all excess and boundary contributions. Supplement I reduces such a witness to an algebraic vector on the original fourfold. A cycle extending over the smooth pencil faces the monodromy obstruction since $\mathrm{SO}_5$ has no cubic invariants. For larger odd powers, check the field of definition or the four-slot alternations.
2. **Special fiber.** On $X_{5/3}$ look for a correspondence $C$ for which $A=PCP$ has $J(A)=5\operatorname{tr}(A^2)-\operatorname{tr}(A)^2>0$. Check cycle support, both intersection degrees and every projector in the construction. Supplement G proves rationality if the test succeeds. A representative supported over a proper closed subset of the second factor would suffice for algebraicity. Seek a geometric incidence confined to this parameter. A class extending flatly over the open pencil has the monodromy obstruction of Supplement C.
3. **Direct surface route.** For the [marked conic surface](../archive/continuation/notes/Gradintervall.md), justify component selection and compute the self-intersection of the projected cycle, including contributions on the boundary. A positive value would give a nonzero invariant Hodge vector by Hodge–Riemann. A degree bound, numerical period or one local intersection is insufficient.
4. **Higher powers and auxiliary equations.** Apply the infinitesimal action in Supplement H before attempting to interpret a large algebraic tensor. A zero result places that tensor in the full special orthogonal invariants. For the twist equations, record pole orders in the actual coefficient field. Repeating the degree-three noncube search with all $d$-pole orders 3 or 6 is ruled out by F. A higher-degree chart or a genuinely different field would require fresh analysis.
5. **Universal problem.** Work backwards from condition 3 of Supplement B. Find a construction of a nodal divisor and a lifting homology class from Hodge data alone. Audit every use of algebraic bundles, supports, inverses of Lefschetz maps and extension from a family. A proof for one parameter, all sextics, or all hypersurfaces would still need a valid reduction covering arbitrary varieties.

## Working rules for AI-assisted proofs

* Freeze a precise statement before generating a proof. Record the ground field, quantifiers, degree, coefficients, maps, all excluded loci and the desired conclusion. Keep the original statement alongside each weaker verified lemma.
* Track each input as a published theorem, preprint dependency, argument in prose, exact computation, numerical observation or open hypothesis. Quote the theorem number and check its hypotheses at the parameter actually used. [Zheng, Example 1.1 and Theorem 16.1](https://hexagonmath.org/pdf/2612.04681v1#page=1) is the external volume input for Supplement C. Its very general Hodge theorem cannot by itself decide $t=5/3$.
* Assign separate construction and falsification passes. Ask for the smallest counterexample to each implication, including specializations with vanishing pivots. For rational functions, check the complement of every denominator chart. For scheme calculations, track saturation, multiplicity, base change and rank jumps.
* Before a large search, specify the witness and the independent checker. Use exact polynomial identities, resultant factors, minors, substitutions and negative controls. Check the original equations after any elimination. A finite-field rank may certify a nonzero minor in characteristic zero with a valid integral model. It does not generally lift a mod-prime solution. A nonsingular lift is a different claim.
* Keep the formal target independent of proof generation. A kernel-accepted theorem about the wrong proposition is still the wrong theorem. Inspect printed axioms, definitions and typeclass instances. Check the correspondence between a formal integer calculation and any assertion about cohomology separately.
* Publish failed attempts with their scope and corrections. A timeout is an unresolved computation. Retain the checked source, exact inputs and a small command that reproduces each positive result.

## Tools and checks

The [replay driver](../checks/replay.py) covers the new exact Python calculations by default. From the repository root, with the dependencies in [requirements.txt](../requirements.txt), run

```sh
python3 -B checks/replay.py
OPENBLAS_NUM_THREADS=1 python3 -B checks/replay.py --full --archive
lean checks/Patterns.lean
lean checks/Residual.lean
lean checks/TwoPrimes.lean
```

The second command requires PARI/GP. The archive has additional [Coq, Singular, C and Lean commands](../archive/continuation/README.md). The release checks also worked with Python 3.13.5, SymPy 1.13.3 and NumPy 2.2.4. The three main Lean files use Std and were checked with Lean 4.36.0. They can also be requested with the driver's `--lean` option in a configured environment.

| Tool | Appropriate use here | Limit |
| --- | --- | --- |
| [Lean 4](https://lean-lang.org/) and [mathlib](https://github.com/leanprover-community/mathlib4) | Formalize finite identities, rank and incidence lemmas with explicit statements. | The geometric theorems in these notes have not been formalized. |
| [Lean Blueprint](https://github.com/PatrickMassot/leanblueprint) | Maintain the map from lemmas in prose to formal declarations. | A dependency graph alone cannot establish the lemmas. |
| [Lean LSP MCP](https://github.com/oOo0oOo/lean-lsp-mcp) | Give a proof assistant local goals, diagnostics and search feedback. | Treat suggestions as unverified until elaboration and kernel checking. |
| [Lean Comparator](https://github.com/leanprover/comparator) | Compare a proposed formal solution with a separately specified challenge under an explicit trust policy. | The challenge still needs a mathematical review. |
| [Singular](https://www.singular.uni-kl.de/), [SymPy](https://www.sympy.org/), [PARI/GP](https://pari.math.u-bordeaux.fr/) | Factorization, elimination, local tests and independent arithmetic. | Always state the coefficient field and exactness of the algorithm. |

The tools in the table are recommendations. This release used Lean, Coq, SymPy, NumPy, PARI/GP, Singular and a C compiler. It did not use Blueprint, LSP MCP or Comparator to certify the manuscripts.

A public Git commit is a reproducibility record. The [Clay Mathematics Institute rules](https://www.claymath.org/millennium-problems/rules/) require a qualifying publication, at least two years after publication and general acceptance in the mathematics community. No proposed solution has been submitted.
