# Two orbits of double lines on the 729-plane cycle

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** [Exact calculation](../checks/contact_orbits.py) · [First velocities and the invariant obstruction](plane-motion.md) · [Local extensions](line-jets.md)

## 1. Separate local lifts and a joint obstruction

Use $Z$, $\Gamma$, $E$, $H$ and $V_L$ from [the first derivative calculation](plane-motion.md#1-result-and-limitations). Thus $E$ is the linear span of the given two-plane, three-plane and individual linear motions. The fixed projection to $x$ cuts the cycle to a collection of points in the $y$ coordinates. Impose first-order incidence on **all 729 planes**, at speed one along the original curve through $u=3i$. Any nonzero initial speed can be normalized this way.

The following results concern two disjoint orbits of double lines, each of size 729.

1. For either orbit separately there exists a first velocity in $E$, invariant under the phase group $H_3$, that admits local formal lifts of these points on the moving hypersurface at the generic point of every line in that orbit. The examples smooth exactly 162 of the contacts in the first orbit and 243 in the second to first order. They use **different** first velocities. Higher coefficients are local choices.
2. On either orbit separately, no first velocity in $E$ invariant under an index-three subgroup of $\Gamma$ passes the necessary third-order tests on the whole orbit.
3. No first velocity in $E$ invariant under **any normal subgroup of index nine** in $\Gamma$ passes the third-order tests on both orbits simultaneously. In particular neither separate construction can be extended to the two orbits while retaining this symmetry.

These statements concern invariance of the first velocity alone. They allow arbitrary higher coefficients. They do not exclude nonnormal subgroups of index nine, less symmetric velocities, different first-order constructions or a base change with zero initial derivative. Local formal lifts at generic lines do not give a global family.

## 2. A test on either orbit

Write $a=\sqrt{-3}$ and $\omega=(a-1)/2$. Use $L=iM$ and number coordinates from zero. For each of the two pairs define the first matrix $M_A$ as follows, in the order of the two orbits,
$$
 M_A^{(1)}x=(x_2,x_1,x_0),\qquad
 M_A^{(2)}=\frac{a}{3}
 \begin{pmatrix}
 1&1&1\\
 1&\omega^2&\omega\\
 \omega^2&1&\omega
 \end{pmatrix}.
$$
Set $M_B=M_A J$, where $Jx=(x_0,\omega^2 x_2,\omega x_1)$. The relative reflection fixes the line $\ell=x_1-\omega^2 x_2=0$. The checker uses the [digit labels](../papers/split-minimum.md) of the two first matrices, verifies the relative reflection in characteristic zero and counts 1,458 distinct unordered pairs. On each representative no other plane contains the common line. The action of $\Gamma$ on each orbit is free.

In the $y$ coordinates apply $M_A^{-1}$ and work with the second coordinate as $t$ and the first as the transverse coordinate $z$, subtracting the first branch's central values. This is a valid coordinate choice on the hypersurface near the generic line. Indeed $R(M_A y)=R(y)$, and at $x=(r,\omega^2,1)$ the derivative in the remaining coordinate at $ix$ is $6i^5(1-5(r^3+1))$, nonzero in $\mathbf C(r)$. As in [the third-order equation](plane-motion.md#4-a-necessary-third-order-equation) use
$$
 S(r)=\left.\ell V_{A,1}\right|_{\ell=0},\qquad
 T(r)=\left.(V_{A,0}-V_{B,0})\right|_{\ell=0}
 \quad (x_2=1).
$$
The initial difference of $t$ is $i\ell$, the first difference of $z$ restricts to $-T$, and the first coefficient of the squared $t$ difference restricts to $-4i S$. Thus a third-order lift requires $S T^2=0$ in $\mathbf C(r)$.

For these double lines this necessary disjunction also suffices for **local formal lifting of the prescribed first velocity**, for any fixed continuation of the hypersurface equation.

* If $S=0$, both velocities are regular at the generic line. Indeed their only possible polar parts are simple, in the common difference direction, and opposite. The second coordinate of that direction is nonzero. Lift the two points separately by the formal implicit function theorem.
* If $T=0$, the transverse velocities differ by a multiple of $\ell$. Interpolate them by a polynomial of degree at most one in the two initial $t$ coordinates. Its coefficients are regular. The [local construction](line-jets.md#3-a-stronger-condition-for-a-genuine-arc) with the monic $t$ polynomial and $z$ equal to the deformation parameter times this interpolant supplies the formal lift. This sufficiency works even if $S$ vanishes too.

For each translate pull the velocity back to the chosen pair before applying the test. Record a zero bit for $S=0$ and a one bit for $T=0$. If both vanish, either choice is valid. These are linear tests for each fixed word of bits. Nothing requires the same bit on different orbits of a chosen symmetry subgroup.

## 3. Accounting for the symmetries

Write the two cyclic permutations by their shifts $i,j\in\mathbf F_3$, with the convention $x'_k=h_k x_{k+i}$. Let $k$ now denote the exponent of the product of the three $x$ phases. This exponent is independent of the representative modulo common scalar. The map
$$
 \pi:\Gamma\longrightarrow\mathbf F_3^3,\qquad g\longmapsto(i,j,k)
$$
is the abelianization. To see it, write the phases as two triples in $\mathbf F_3^3$ with combined sum zero modulo the common constant vector. Taking differences under the two cyclic permutations spans the separate sum-zero triples, modulo that vector. Indeed each input triple can be chosen freely by balancing its sum in the other triple. This commutator subgroup has dimension three in the phase group of dimension four. The two rotations commute and the remaining phase coordinate is $k$.

An index-three subgroup is normal, for example by the transitive action of the 3-group on its three cosets. A normal subgroup of index nine has abelian quotient since groups of order nine are abelian. It follows that the former subgroups are inverse images of the 13 planes in $\mathbf F_3^3$ and the latter are inverse images of the 13 lines. The pure phase group $H_3$ corresponds to the line spanned by $(0,0,1)$.

For $b\in\mathbf F_3^3$ sum the translates of each motion with weights $\omega^{b\cdot\pi(g)}$. We omit a common nonzero normalization. Pullback by an element labelled $w$ then scales this sum by $\omega^{b\cdot w}$. For a given subgroup take all characters trivial on it. Finite Fourier inversion shows that these sums span all fixed velocities in $E$. The 192 subcycle terms and nine linear matrix entries on each of the nine plane representatives generate $E$ under translation. The width before projection is therefore 273. Only the trivial character carries the base speed.

## 4. Exact finite calculation

For each of the 27 characters form the following rows, one per generator. The first 252 entries are the 28 coefficients of the incidence expression on each of nine plane representatives. For a character vector, vanishing on those representatives implies vanishing on the whole support. More generally the incidence equation separates into its character equations since the operator is equivariant. Append the two sets of contact data and a final speed coordinate. For the trivial character add the row carrying $-D_L$ on the planes, zeros on the contacts and one in the speed coordinate, using [equation (1)](plane-motion.md#2-first-order-equations-with-coefficients).

For each pair the contact data consist of the three coefficients of $S$ and 14 coefficients of $T$, from the power $r^1$ to $r^{-12}$. The finite pole factors of a contribution to $T$ are the restricted linear denominators in [equation (2)](plane-motion.md#2-first-order-equations-with-coefficients), to power one or two. Taking the maximum power at each pole gives denominators of degrees at most 12 and 11 respectively. Because $T$ grows at most linearly, vanishing of the 14 entries forces the entire rational function to vanish. The checker enumerates the denominators and expands the contributions exactly.

After row reduction keep the rows with pivot beyond the first 252 entries. Projected to the appended coordinates, these span precisely the possible contact data and speeds of solutions of incidence. To reconstruct the data for a subgroup, scale the character blocks by their values on each coset. Each bit selects the three $S$ entries or the 14 $T$ entries at that coset. A prescribed word is feasible if the projected row space on the selected entries and the speed contains the final unit vector.

**Separate tests.** For index three, up to cyclic translation the words are `000`, `001`, `011` and `111`. All $13\cdot 2\cdot 4$ tests exclude speed one. For the pure phase group, order the nine cosets by $(i,j)$ lexicographically. The following two words pass the separate tests. The indicated ranks include the speed column.

| Orbit | Word | Rank | Rank after changing any one of its ones to zero | First-order smoothings |
| --- | --- | ---: | ---: | ---: |
| 1 | `000001010` | 37 | 32 | $2\cdot81$ |
| 2 | `000001110` | 44 | 38 | $3\cdot81$ |

In the two original cases the speed column is a pivot. In every modified case it is not. Thus every indicated one has nonzero smoothing for any solution of the original word, since a zero smoothing there would also solve the modified case. Each coset has 81 contacts. These are existence and nonvanishing certificates by exact linear algebra.

**Joint test.** For a line spanned by $n$ choose two basis vectors of $n^\perp$ as quotient coordinates. Use all nine characters from their span. To search the two words, first choose a basis of variables with the speed last. Impose one bit at a time by elimination. A pivot in the last variable excludes nonzero speed, so all completions of that prefix are discarded. Keep just the lexicographically least translate of each full first word. This is permitted by acting on the velocity by $\Gamma$, which translates both words together. For each surviving first word eliminate its pivot variables from the second orbit equations, then try **all** second words without a further translation quotient.

The numbers of feasible first words up to translation, in lexicographic order of $n$ normalized to first nonzero entry one, are
$$
 (10,0,11,11,0,11,11,0,2,2,0,10,10).
$$
None admits a second word. The elimination works over $\mathbf Q(a)$. For the branching search it clears denominators and represents $u+va$ by consecutive integers $(u,v)$. Multiplication by $a$ sends this to $(-3v,u)$. Multiplying a pivot row by the conjugate of its lead makes that lead a nonzero integer. Eliminating with the pivot and its $a$ multiple, and dividing out common integer factors, preserves the row space. No numerical tolerance or modular inference enters the conclusions.

Run `python -B checks/contact_orbits.py`. The test is also included in `checks/replay.py --full`. The remaining problem already on this support is simultaneous compatibility with less symmetry, including the other double and triple lines. Even compatible data at all generic lines would still require global lifting.
