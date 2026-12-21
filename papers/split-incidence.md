# Supplement AC. Incidence constraints for complete intersections of split planes

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** This uses the plane classification, signs and orbit coordinates in [AB](split-minimum.md). Work on $X_*$ over $\mathbf C$.

**Proposition.** Suppose a surface $S$ is a reduced union of planes and a scheme-theoretic complete intersection of three equations in $\mathbf P^5$, with $1\le d_j\le3$. Suppose its whole class stays Hodge under flat transport in [R](horizontal.md) near $3i$, and pairs nontrivially with $c_*$. Then the only remaining possibility up to sign is
$$
(d_1,d_2,d_3)=(3,3,3),\qquad
\operatorname{Av}_{H_3}[S]^\circ=\pm c_*/81 .
$$
[AD](split-catalog.md) subsequently excludes this last case by an exhaustive catalogue and a derivative test. There is no restriction here on other surfaces, including nonreduced complete intersections.

## 1. Local geometry fixes the number of line neighbors

Write $D=d_1d_2d_3$, $s=d_1+d_2+d_3-3$. Each selected plane $\Pi$ has **exactly $s$** other selected planes meeting it along a line. To prove this, express the three generators as a matrix times the three linear equations of $\Pi$. Restrict the determinant to $\Pi$. It has degree $s$ and is generically nonzero by reducedness. Off the other planes the local ideal is the plane ideal, so all divisorial zeros are contact lines.

At a fixed line the planes containing it lie in a common $\mathbf P^3$. Indeed the matrices $iP$ in AB are unitary in the complex embedding by their monomial and normalized Fourier expressions. The graph matrices of two such planes agree on the two-dimensional input space of the line. They send the orthogonal complement to the same one-dimensional output space. Their differences are multiples of one rank-one matrix. Thus they all lie in the span of any two of their graphs.

At the generic point of the line the ideal of the reduced union is therefore given by the two common linear equations of this three-space and the product of the linear equations of the planes within it. These generators differ from the original three by an invertible local change, since both sets minimally generate the ideal. On the chosen plane the normal determinant from these generators has vanishing order one per other plane through the line. This proves the count, including multiple neighbors on one line.

We will also use a disjointness bound. Since $X_*$ is smooth the normal bundle of $S$ in it is the kernel of $\bigoplus_j\mathcal O_S(d_j)\to\mathcal O_S(6)$. Indeed the defining equation is a combination of the three generators with coefficients nonvanishing jointly at every point by smoothness. Thus the embedding in $X_*$ is regular, including at the crossings. Restriction of the self-intersection formula to $\Pi$ gives
$$
\Pi\cdot S=\int_\Pi c_2(N_{S/X_*}|_\Pi)=\sum_{j<k}d_jd_k-6\sum_jd_j+36.
$$
This is also $21-4s+$ the number of point neighbors, by the plane intersection rule. For degrees $(2,3,3)$ each plane has five line neighbors, eight point neighbors and four disjoint neighbors. For $(3,3,3)$ the counts are six, twelve and eight.

## 2. Enumeration of possible orbit counts

Use AB, §4 and an odd permutation to take $n>0$. Nonzero pairing forces a nonzero average since $c_*$ is invariant. The sums of the signed coordinates give $D\ge5n$ and $D\equiv n\bmod 2$. With $d_j\le3$ the only possibilities are $D=9,12,18,27$ with $n=1,2,2$ and $n\in\{1,3,5\}$ respectively.

Use seven positive types in order $e_0,e_1,e_2,e_3,e_4,e_0+e_1-e_3,e_0+e_2-e_4$, followed by their negatives in the same order. For each type take its count minus the count of its negative. The resulting vector is
$$
(n-a-b,n-a,n-b,n+a,n+b,a,b).
$$
Distribute $k=(D-5n)/2$ negative planes over seven types. The last two net counts lie in $[-k,n+k]$ by nonnegativity of the positive counts. Adding back the negative counts gives all feasible nonnegative populations $v$ of length 14.

For a fixed plane of type $j$ let $A_{jl}$ count all its line neighbors of type $l$. Using the 24 orbits in AB, the [checker](../checks/split_incidence.py) verifies this row is independent of the plane of type $j$. For any occupied type require
$$
\sum_l\min(A_{jl},v_l-\delta_{jl})\ \ge\ s.
$$
For each nonmonomial type occurring twice or more, the type is a single orbit with no internal line edges. Fix one plane and try all others of the type. The union of their selected line neighborhoods has size at most $\sum_{l:A_{jl}>0}v_l$. The intersection size is bounded by the maximum over second planes of the sum over $l$ of the common-neighbor counts capped by $v_l$. The two upper bounds must add to at least $2s$.

| Degree | $n$ | Initial populations | After one-plane bound | After two-plane bound |
| ---: | ---: | ---: | ---: | ---: |
| 9 | 1 | 124 | 1 | 0 |
| 12 | 2 | 50 | 0 | 0 |
| 18 | 2 | 2325 | 95 | 3 |
| 27 | 5 | 164 | 1 | 0 |
| 27 | 3 | 19223 | 4770 | 11 |

## 3. The last three degree-18 populations

They are the following vectors, with the two signs separated.

```text
6 4 4 0 0 0 0    0 0 0 0 0 2 2
0 0 0 4 5 2 3    3 0 1 0 0 0 0
0 0 0 5 4 3 2    3 1 0 0 0 0 0
```

Take the first type of multiplicity four in each row. This is a nonmonomial orbit of 81 planes. Fix the first member by symmetry and try all $\binom{80}{3}=82160$ choices of the other three. These four planes need twenty line incidences among ten available neighbor slots. The sum of the six pairwise overlaps must be at least ten, since $\sum_{i=1}^{10}\binom{m_i}{2}\ge10$ for nonnegative integers of sum twenty. Even allowing every neighbor of each eligible type in this overlap test leaves only 2460 quadruples in each row.

Give each candidate neighbor weight equal to the number of the four planes it meets in a line. For each eligible type take the largest weights up to the number of slots. The total is always at most twenty. Equality occurs zero, 24 and 24 times respectively. For those equalities there are enough positive weights in every bucket. Enumerate all choices attaining these separate maxima, including all ties. Requiring exactly five line neighbors for each of the four leaves 72 choices in each of the last two rows. In every resulting fourteen-plane set some member is disjoint from more than four others. This contradicts §1 before the last four planes can be added.

## 4. A stronger count for degree 27 with $n=3$

Consider $m\ge2$ selected planes of one nonmonomial type $j$. Their $6m$ line incidences are distributed over at most $A=\sum_{l:A_{jl}>0}v_l$ selected planes. Write $6m=qA+r$ with $0\le r<A$. The sum of the numbers of common selected neighbors over the $\binom m2$ pairs is at least
$$
B=A\binom q2+rq .
$$
Indeed it equals the sum of $\binom{u}{2}$ over slot occupancies $u$, minimized by balancing them. Compare $B$ with $\binom m2$ times the maximum common-neighbor bound from §2 for each repeated nonmonomial type. Only three of the eleven populations survive.

```text
9 6 6 0 0 0 0    0 0 0 0 0 3 3
0 0 0 7 7 3 4    4 0 1 1 0 0 0
0 0 0 7 7 4 3    4 1 0 0 1 0 0
```

In the first row choose the first type of multiplicity six. In the next two rows choose the first type of multiplicity four. This gives $(m,A,B)=(6,15,27),(4,12,12),(4,12,12)$. In each case fix one plane by transitivity. For two distinct planes $a,b$ of the chosen type let $w_{ab}$ be the number of common line neighbors of any type with positive population, before choosing specific neighbors. The checker verifies $w_{ab}\le2$ for all pairs. Enumerate subsets containing the fixed member in increasing index order. The sum of $2-w_{ab}$ over pairs already chosen can never decrease and must be at most $m(m-1)-B$. This gives a finite pruning rule independent of the order of the remaining planes.

For each surviving subset sum the top neighbor weights in each eligible type as in §3. In the first row twelve subsets pass the overlap count. Six have upper bound 27 and six have 29, both below the required 36. In each other row 120 subsets pass. Sixty have bound 16 and sixty have 21, both below the required 24. This eliminates $n=3$.

Run `python3 -B checks/split_incidence.py` from the repository root. For the separate degree-27 computation at $n=1$ see [AD](split-catalog.md). The calculation does not infer a Hodge or lifting assertion from passing an incidence test.
