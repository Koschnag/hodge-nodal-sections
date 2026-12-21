# Supplement D. A single section for all primitive Hodge classes of the Fermat sextic

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** The algebraicity and basis counts on this particular fourfold are known. The purpose here is to give a simultaneous degree bound and a short reproducible check of the span.

**Corollary.** For the Fermat sextic fourfold $X_0\subset\mathbf P^5$ and every $m\ge6004$, there exists a divisor of degree $m$ on $X_0$ with at worst ordinary double points, defect $1751$ and primitive Gysin image equal to the full space of rational primitive Hodge classes.

## 1. Three polynomial identities

Use the plane, Aoki–Shioda and type 3 families from [Braun, Fortin, Lopez Garcia and Villaflor Loyola, JHEP 06 (2024) 046, §§2–3 and Theorem 1](https://link.springer.com/article/10.1007/JHEP06%282024%29046). We use the indexing of their equation (2.19). Here are all factorizations needed to check the claim. Write $a,b,c,d,e,f$ for the variables, $\rho^3=2$ and $\mathrm i^2=-1$.

* $L(u,v)$ is the pair $u-\mathrm i v$ and $(u^6+v^6)/(u-\mathrm i v)$.
* $Q(u,v,w)$ is the pair $u^2-\rho vw$ and $u^4+\rho u^2vw+\rho^2v^2w^2$. Its product plus $(v^3+w^3)^2$ is $u^6+v^6+w^6$.
* $R(U,V)$ is the pair $U+\mathrm i V$ and $U-\mathrm i V$.

Set $B=b^3+c^3$ and $B'=e^3+f^3$. For each row the sum of the three pairwise products is the Fermat polynomial. The first member of each pair cuts out a surface together with the other two first members.

| Family | First pair | Second pair | Third pair |
| --- | --- | --- | --- |
| Planes | $L(a,b)$ | $L(c,d)$ | $L(e,f)$ |
| Aoki–Shioda | $Q(a,b,c)$ | $R(B,d^3)$ | $L(e,f)$ |
| Type 3 | $Q(a,b,c)$ | $Q(d,e,f)$ | $R(B,B')$ |

## 2. A separate verification of spanning

Use the [complete intersection period formula](https://arxiv.org/abs/1812.03964) as in [Note III](simultaneous.tex). In degree twelve of the Fermat Jacobian ring, take the determinant of the Jacobian of the six entries in a row and discard monomials divisible by any fifth power. The coefficient arithmetic is in $\mathbf Q(\mathrm i)[\rho]/(\rho^3-2)$, a field since a cubic root of 2 cannot lie in a quadratic extension of $\mathbf Q$.

Every exponent vector $m$ in the box $0\le m_j\le4$ of sum twelve labels a distinct character of the **full** diagonal Fermat group modulo scalars. Its residue character has entries $m_j+1$ modulo six. Complex Fourier projections show that the full diagonal orbit spans exactly the character lines present in the determinant. Permutations supply every rearrangement. The original cycle classes are rational, so their rational rank equals the dimension of their complex span. This argument uses the full Fermat symmetry only at $t=0$.

[The executable check](../checks/fermat.py) forms these determinants and compares the union of supports with the entire independently enumerated box slice. The finite counts are

| Family | Terms in determinant | Orbit support | New directions |
| --- | ---: | ---: | ---: |
| Planes | 125 | 1001 | 1001 |
| Aoki–Shioda | 20 | 720 | 720 |
| Type 3 | 16 | 210 | 30 |

For instance the last row has four terms of pattern $003333$, eight of $011334$ and four of $111144$. The middle pattern already occurs for planes. The two outer patterns each have fifteen permutations. The union of the three rows has cardinality $[z^{12}](1+z+z^2+z^3+z^4)^6=1751$, which is the entire primitive $(2,2)$ dimension. In particular this span includes the invariant middle line discussed in [Supplement C](invariant-test.md).

## 3. Simultaneous degree

Replace the linear member of every binary pair by the product of any three of the six linear factors, and its partner by the complementary cubic. With the other slots fixed, additivity of divisors identifies each such class with a sum of three single-factor classes. All six single factors occur under the full Fermat group. The incidence matrix has a rational left inverse by [Supplement A, §3](residual.md). Applying the replacement successively in the three independent plane slots preserves the span. Equivalently, tensor the three left inverses. Apply it once in the last slot of the second row. No replacement is needed for the third row.

Extract a basis in row order from these new generating sets. The degrees and costs in Proposition 1 of Supplement A are $(3,3,3)$ at cost 3 for the first 1001 classes, $(2,3,3)$ at cost 4 for the next 720 and $(2,2,3)$ at cost 4 for the last 30. The bound is

$$
1+3\cdot1001+4\cdot720+4\cdot30=6004.
$$

This proves the corollary using the simultaneous support lemma. The full span does not transport by this argument to the fiber $X_{5/3}$. Its defining extra diagonal automorphisms need not preserve that fiber, and arbitrary Fermat Hodge classes need not remain of Hodge type under deformation.
