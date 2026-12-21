# Nodal sections and primitive Hodge classes

Can one singular divisor detect a prescribed subspace of primitive cohomology?
These research notes give a construction when suitable algebraic representatives are available, study its degree, and test it on quadrics and on the Dwork sextic pencil.

**Status** — Unrefereed, AI-assisted mathematical drafts. The general rational Hodge conjecture remains open. The arguments below use algebraic input for the classes they detect. No proof of the general existence statement is claimed.

## Main result under study

Let $X$ be a smooth complex hypersurface of dimension $2p$ and degree $d$, with $p,d\ge 2$. Suppose a subspace $W$ has a basis consisting of $r$ primitive projections of middle-dimensional complete intersection cycles contained in $X$, taken in its ambient projective space.
[Note III](papers/simultaneous.pdf) gives a sufficient bound on the degree $m$ of a single nodal section with primitive Gysin image $W$ and defect $r$.

$$
m \ge 1 + r\,2^{p-1}(\lfloor pd/2\rfloor + 1).
$$

For fourfolds the argument gives the smaller bound $1+r(d+\lfloor d/2\rfloor-2)$.
For every smooth member of the Dwork pencil $\sum x_i^6=6t\prod x_i$, four families yield a simultaneous bound of **5,851** for a particular **1,170-dimensional** rational subspace. This includes $t=5/3$. The construction chooses general sections and does not specify a polynomial of minimal degree.

| Input family | Multidegree | Independent directions added | Degree contribution |
| --- | --- | ---: | ---: |
| B | (3, 2, 3) | 360 | 1,440 |
| U | (2, 2, 3) | 90 | 450 |
| W | (2, 2, 3) | 360 | 1,800 |
| V | (3, 2, 1) | 360 | 2,160 |
| Total | | **1,170** | **5,850** |

The extra degree is used in the graph embedding. The primitive invariant $(2,2)$ line is **outside** this span. Whether it contains a nonzero rational class at $t=5/3$ is left undecided here. No count in this table measures progress as a fraction of the Hodge conjecture.

## Which nodes carry the class?

[Note IV](papers/relations.tex) studies small deformations. For any one nonzero primitive projection of a rational algebraic cycle, the construction gives a section of defect one. Its sole relation among vanishing spheres, up to scale, uses every node. Smoothing even one of them kills the primitive image. On a smooth projective fourfold the converse gives a criterion for algebraicity of a primitive rational Hodge class. Producing the necessary section from the Hodge condition alone remains open.

For the simultaneous sections of Note III, the minimum number of nonzero coefficients in a relation is $36(m^2-4m+9)$ for $m\ge 5851$. At degree 5,851 this is **1,231,589,016**. This minimum concerns the relation space of those particular sections. It does not count all their nodes. The calculation uses intersection numbers, so it requires no enumeration of the individual nodes.

## Manuscripts

| Note | Contents | Language | Source |
| --- | --- | --- | --- |
| IV · Which nodes carry a Hodge class? | Algebraic lines, partial smoothings and bounds on the support of relations | English | [TeX](papers/relations.tex) |
| [III · One nodal section for a space of algebraic classes](papers/simultaneous.pdf) | Degree estimates, syzygies, moving the supports, Fermat characters, transport | English | [TeX](papers/simultaneous.tex) |
| [II · Zwei Matrizen für den primitiven Rang](papers/rank.pdf) | Evaluation and differential ranks, arithmetic conditions, quadrics and contact orbits | German | [TeX](papers/rank.tex) |
| [I · Was ein Knotenschnitt nachweist](papers/examples.pdf) | Nodal reduction and two families with 864 nodes but different primitive ranks | German | [TeX](papers/examples.tex) |

The TeX files are standalone. To build Note IV, run the following command at the repository root with pdfLaTeX, Latin Modern, Microtype and the standard AMS packages installed.

```sh
pdflatex -no-shell-escape -halt-on-error -output-directory=papers papers/relations.tex
```

## Earlier research and additional computations

The [annotated archive](archive/README.md) links the reports, proof attempts, counterexamples and computational certificates from R00 through R41. Most are in German. Read each claim with its original hypotheses. Some branches are exploratory or were revised in later rounds. The [supplement](archive/supplement/) includes exact and numerical experiments on sextics. The four manuscript checks below run independently of this archive.

## Reproduce the checks

Python 3.12 was used with the package versions in [requirements.txt](requirements.txt). From a clean environment at the repository root run

```sh
python3 -m pip install -r requirements.txt
python3 checks/dwork.py
python3 checks/relations.py
python3 checks/Hodge_Rangtest.py
python3 checks/Hodge_X10_Pruefung.py --alle-bloecke
```

- [dwork.py](checks/dwork.py) verifies the four identities and computes the Jacobian determinants in the Fermat ring. It compares the union of permutation orbits with the independently enumerated pure diagonal characters.
- [relations.py](checks/relations.py) checks the node polynomials and the inequalities for all degrees in the stated range. It compares the component rule for partial smoothings with rational row reduction in 2,048 finite graph cases.
- [Hodge_Rangtest.py](checks/Hodge_Rangtest.py) verifies five test cases on a quadric, including the distinction between reduction modulo 101 and a lift to characteristic zero. It also checks the 36-point contact calculation.
- [Hodge_X10_Pruefung.py](checks/Hodge_X10_Pruefung.py) checks identities, the stabilizer test, the Chern numbers and a rank of 15,504 modulo 101. The full command runs each parity block separately.

### Lean 4

[Patterns.lean](checks/Patterns.lean) only imports Std. It was checked in Lean 4.38.0-rc2. With that toolchain selected, run

```sh
lean checks/Patterns.lean
```

The four statements cover the six sorted exponent patterns, the sum of their multinomial weights, an integer inequality for fourfolds and the degree calculation. The file prints their axiom dependencies. The enumeration uses kernel reduction. The inequality uses `omega`. The bridge from these finite computations to cohomology, the cycle constructions and the Hodge-theoretic arguments remain mathematical proofs in prose.

## Prior work and scope

The nodal approach builds on [R. P. Thomas](https://arxiv.org/abs/math/0212216) and [M. Saito](https://arxiv.org/abs/0806.1461). The period calculation uses [R. Villaflor Loyola](https://arxiv.org/abs/1812.03964). [A. Chatzistamatiou](https://arxiv.org/abs/0804.2472) gives motivic context. The equations for the four families and earlier dimension counts are credited to the [Dwork discussion and split-conic follow-up](https://rstation.ai/r/hodge_conjecture/posts/163). The independent calculation here uses characteristic zero at the Fermat fiber and a simultaneous support construction. No claim of priority is made.

The open issue is to construct enough algebraic directions starting from arbitrary rational Hodge classes. The notes do not assume that those classes are already known to come from algebraic bundles or complete intersections.
