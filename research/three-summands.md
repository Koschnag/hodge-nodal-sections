# Can three complete intersections give the nodal class?

**Research log · 21 December 2026 · AI-assisted, unrefereed.** [Exact checks](../checks/three_summands.py) · [Constructive examples and other researchers' results](sum-recovery.md) · [Single class criterion](period-square.md)

Take the smooth fourfold $X=V(F)$ in $\mathbf P^5$ with

$$
S=\mathbf C[z_1,\ldots,z_6],\qquad F=\sum z_i^6-10\prod z_i,\qquad
q=z_1z_2+z_3z_4+z_5z_6.
$$

We use the full primitive functional $\lambda$ of the nodal section and its diagonal average $\lambda_0$ as specified in [the moment table](jet-tests.md#2-recovering-a-low-degree-supporting-equation-from-a-full-class). All exclusions below concern linear combinations of **projective complete intersections** in $X$, with arbitrary complex coefficients. The numerical conclusions can be read as tests on these functionals. Their interpretation as particular geometric classes uses the earlier nodal argument.

**Result of this test.** Both targets need at least three such summands if they have any representation. For the full target we find only two possible degree patterns for a triple. Furthermore all three period ideals would contain the **same** cubic $q\ell$ for a nonzero linear form $\ell$. This imposes an explicit critical scheme condition in §5. For the average we leave 27 patterns after two necessary tests. The [subsequent determinant argument](nodal-separator.md) excludes both remaining full-class patterns. A [later monomial argument](averaged-triples.md) removes two of the averaged patterns, leaving 25 open.

## 1. A pairing bound that permits cancellations

Write $I_\mu$ for the annihilator of a degree-twelve functional $\mu$, with $I_{\mu,j}$ the kernel of its pairing between degrees $j$ and $12-j$. Write $A_\mu=S/I_\mu$ and $h_\mu(j)=\dim A_{\mu,j}$. For a projective complete intersection of nonzero primitive class the forward formula in [§1 of the previous log](period-square.md#1-input-and-criterion) gives six regular generators arranged in three pairs with products summing to $F$. We use the scheme-cycle version there if a complete intersection has multiplicities. Write $abc$ for the sorted smaller degrees in the three pairs, so $233$ means $(2,4),(3,3),(3,3)$. For a regular sequence of degrees $D$ in as many variables set

$$
H_D(j)=[t^j]\prod_{d\in D}(1+t+\cdots+t^{d-1}).
$$

| Type | 111 | 112 | 113 | 122 | 123 | 133 | 222 | 223 | 233 | 333 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $h(6)$ | 19 | 32 | 37 | 54 | 62 | 71 | 92 | 106 | 122 | 141 |

Suppose $\mu=\sum_i c_i\mu_i$ with $c_i\ne0$, writing $I_i,A_i,h_i$ for the summands. In every degree $h_\mu(j)\le\sum_i h_i(j)$ by subadditivity of rank. The two sequences through degree six are $(1,6,20,50,105,190,300)$ and $(1,6,21,56,126,246,306)$. Of the 220 unordered triples allowing repetition, these inequalities leave 34 and 29 respectively.

[Kloosterman, Theorem 1.6](https://arxiv.org/pdf/2312.12363#page=3) studies the kernel of a restricted multiplication pairing for two classes, with a conclusion for all but finitely many relative coefficients under a kernel hypothesis. Here the coefficients could be exceptional. We keep the radical in the calculation.

Equip $W=\bigoplus_i A_{i,6}$ with the orthogonal sum of the perfect pairings weighted by $c_i$. Let $U$ be the image of the diagonal quotient map $\rho:S_6\to W$. Put $r=h_\mu(6)$ and $k=\dim\rho(I_{\mu,6})$. The pulled-back pairing is precisely that of $\mu$, so

$$
\rho(I_{\mu,6})=U\cap U^\perp,\qquad
\dim U=r+k,\qquad r+2k\le\dim W=\sum_i h_i(6).
$$

The last inequality follows by bounding the radical by $\dim U^\perp$. In particular the image of any part of the target kernel in any subset of the summands has dimension at most $k$. For the full class we can use $qS_4\subset I_{\lambda,6}$. In each summand this gives

$$
k\ \ge\ \dim q A_{i,4}=h_i(6)-\dim(S/(q,I_i))_6 .
$$

## 2. A forbidden splitting of the equation

We use the point calculation of [the nodal quadric note, §§2–4](../papers/nodal-quadric.pdf). On the smooth quadric $Q=V(q)$ the singular locus of $V(F|_Q)$ consists of 432 ordinary nodes. Evaluation of degree-eight forms has rank 431 and its unique relation up to scale has all weights nonzero. These are the only facts about the nodes needed for the following exclusion.

There can be no identity

$$
F=qg+fh+uv
$$

with the last two pairs homogeneous of positive complementary degrees. Indeed $q=f=h=u=v=0$ cuts a nonempty scheme in $\mathbf P^5$ by the dimension bound, contained in the singular locus on $Q$. At any of its points the nondegenerate quadratic part of $fh+uv$ on the four-dimensional $Q$ forces the four linear parts to be independent. Hence it is a reduced complete intersection of points, of length $2a(6-a)b(6-b)\le162$ for $a=\deg f$, $b=\deg u$. Its Hilbert series is $\prod_{d\in D}(1+\cdots+t^{d-1})/(1-t)$ with $D=(2,a,6-a,b,6-b)$. The numerator has degree nine and leading coefficient one. Degree-eight forms thus miss one value on this proper subset. Extending a relation by zero to the other nodes contradicts full support.

For types $233,223$ this excludes $q\in I_i$. If $q$ were in the span of the quadratic generators, change their basis to include $q$ and make the inverse dual change in the quartic partners. For type $223$ the two quadrics $f_1,f_2$ even form a regular sequence modulo $q$. Indeed $S/(q)$ is factorial by Nagata's criterion. Inverting $z_1$ gives a Laurent polynomial ring and $z_1$ is prime since $z_3z_4+z_5z_6$ is irreducible. A common quadratic factor would give dependence modulo $q$. A common linear factor would give $F=qg+\ell h+uv$ with the remaining cubic pair $u,v$, already excluded.

## 3. Two patterns survive

The following lists give regular sequences inside $(q,I_i)$, so their Hilbert functions bound the quotient from above.

| Type | Degrees in the auxiliary sequence | $H_D(6)$ | Lower bound on $\dim q A_{i,4}$ |
| --- | --- | ---: | ---: |
| 333 | $2,3,3,3,3,3$ | 96 | 45 |
| 233 | $2,2,3,3,3,4$ | 83 | 39 |
| 223 | $2,2,2,3,4,4$ | 72 | 34 |

Start with $q$ and all the quadratic generators, regular by §2. For $333$ the six cubics are base point free so choose five general combinations. For $233$ the original quadric and four cubics have finite base locus, since they are five members of a regular sequence. Thus three general cubic combinations cut the three-dimensional intersection of the two quadrics down to dimension zero. For $223$ the two original quadrics and two cubics have base locus of dimension one, so one cubic combination drops the dimension from two to one. In either case the degree-four part of the original ideal is base point free and finishes the sequence. These choices use avoidance of the finitely many components at each step.

Apply §1 with the maximum of the three individual lower bounds, using zero for unlisted types. The arithmetic leaves

| Full target | Sum of middle ranks | Upper bound on $k$ |
| --- | ---: | ---: |
| $233+333+333$ | 404 | 52 |
| $333+333+333$ | 423 | 61 |

## 4. Every surviving triple has a common cubic of the form $q\ell$

Here is the extra step needed to get an equation common to all the summands.

**Small Hilbert function bound.** Let $G$ be a standard graded Artinian Gorenstein quotient of $S$ of socle degree eight whose ideal contains $q$ and a base point free system of cubics. Then $h_G(3)\ge17$.

After killing linear equations write $e=h_G(1)$. The induced system contains a regular sequence of $e$ cubics, so $2e\ge8$. Equality would give the entire cubic complete intersection because a proper nonzero ideal in an Artinian Gorenstein algebra contains its socle. But $q$ restricts nontrivially to every linear subspace of vector dimension four or larger, as it has rank six. Thus $e\ge5$.

We use the following elementary duality. If an Artinian graded Gorenstein algebra $B$ of socle degree $s$ surjects onto a graded Gorenstein algebra of socle degree $t$, the kernel is $0:_B u$ for a nonzero $u\in B_{s-t}$. Pair the pulled-back top functional with the perfect pairing of $B$ and test annihilation in each degree. The quotient's degree-$j$ dimension is the rank of multiplication by $u$ on $B_j$.

* For $e=5$ choose a regular sequence of degrees $(2,3,3,3,3)$ beginning with the restricted $q$. Its quotient $B$ has socle degree nine. The element $u$ is linear. Modulo $u$, the restricted quadric remains nonzero in four variables and can be completed by three cubics. Therefore $h_G(3)=h_B(4)-h_{B/(u)}(4)\ge35-13=22$.
* For $e=6$ with only the one quadratic relation, $h_G(6)=h_G(2)=20$. If $h_G(3)=h_G(5)\le16$, [Macaulay's growth bound](https://academicweb.nd.edu/~jmiglior/BMMNZ.pdf#page=14) gives $h_G(6)\le19$. Indeed $16=\binom65+\binom54+\binom43+\binom22$ grows to $\binom76+\binom65+\binom54+\binom33=19$.
* For $e=6$ with another independent quadric $f$, choose a regular sequence of degrees $(2,2,3,3,3,3)$ beginning with $q,f$. Now $B$ has socle degree ten, so $u$ lifts to a quadric independent of $q,f$. If $q,f,u$ were not regular, factoriality modulo $q$ as in §2 would give $f=\ell a$, $u=\ell b$ there. Then $au=0$ in $B$, contradicting $e=6$ for $B/(0:u)$. Thus $q,f,u$ extend by three of the available cubic combinations to a regular sequence. It follows that $h_G(3)=h_B(5)-h_{B/(u)}(5)\ge70-48=22$.

**Apply the bound to a $333$ summand.** Write $W_i$ for its six-dimensional space of cubics. If $W_i$ contains no $q\ell$ with $\ell\ne0$, choose five general members giving a regular sequence with $q$ as in §3. Denote the quotient by $B$, of socle degree eleven. The sixth basis member gives a nonzero $v\in B_3$. The algebra $G=B/(0:v)$ is Gorenstein of socle degree eight by the top pairing with $v$. Its ideal contains $q$ and the five chosen cubics. Together with multiples of $q$ these give a base point free cubic system. Consequently

$$
\dim q A_{i,4}=141-\dim(B/(v))_6
=45+\dim v B_3=45+h_G(3)\ge62 .
$$

This exceeds both caps. Hence $W_i$ contains $q\ell_i$, unique up to scaling since two such basis members would share a factor in a regular sequence. For five complementary basis members $b_1,\ldots,b_5$ we have

$$
C_i=I_i:q=(\ell_i,b_1,\ldots,b_5).
$$

Indeed $q\ell_i$ is a nonzerodivisor modulo the five cubics, hence so is $q$. In particular $S/C_i$ is a complete intersection of five cubics in five variables and has degree-four dimension 45.

**The linear forms agree.** The joint image of $qS_4$ in two such summands has dimension $\dim(S/(C_1\cap C_2))_4$. If the two linear forms were independent, $S/(C_1+C_2)$ would be a quotient of a complete intersection of four cubics in four variables. Its degree-four dimension is at most 19. The joint image would have dimension at least $45+45-19=71$, impossible. Every surviving triple has two $333$ summands. Their common $q\ell$ kills both functionals and kills the target since $q$ does. The third coefficient is nonzero, so $q\ell$ belongs to the third ideal too.

## 5. A test on singular schemes of modified sextics

Put $D=q\ell$. In a $333$ summand, take $D$ as one cubic coordinate in the nondegenerate quadratic expression for $F$ in the six generators. In a $233$ summand let $f$ be its quadric. Since $q$ is irreducible and $f$ is not proportional to $q$, $f$ cannot divide $q\ell$. Thus $D$ can replace one of the four cubic generators after adding a linear multiple of $f$. Absorb terms divisible by $f$ into its quartic partner. The constant quadratic form in the four cubics is still nonsingular.

In either case, after setting the coordinate $D$ to zero the remaining quadratic form has corank at most one. Corank one would leave rank four for $333$ or rank two for $233$. Splitting into products over $\mathbf C$ and collecting the terms divisible by $D$ would give exactly the forbidden splitting of §2. So complete the square in the other coordinates. For each summand there must be a scalar $a\ne0$ such that

$$
F-aD^2=\sum_{j=1}^5 b_j^2
\quad\text{or}\quad
F-aD^2=fg+\sum_{j=1}^3 b_j^2
$$

with cubics $b_j$ and $(\deg f,\deg g)=(2,4)$. Here $a$ may depend on the summand. All coordinate changes preserve the ideal together with $D$. Hence the five forms on the right define a complete intersection of points disjoint from $V(D)$, of length 243 or 216 respectively. Its ideal contains all first derivatives of the modified sextic. The singular scheme must contain this scheme **with multiplicity**. No assertion about that many distinct nodes follows.

At this stage the search reduces to one common hyperplane and restricted critical schemes. Finding a singular member alone would be insufficient. One must still verify the splittings and the sum of the three functionals.

## 6. The average and a quintic obstruction

Always $I_1 I_2 I_3\subset I_\mu$, since each product annihilates each summand. For the average, $I_{\lambda_0,5}=J_{F,5}$ by its dimension six and the Jacobian inclusion. No nonzero member of this space factors as a linear form times two quadrics.

Indeed, let $\ell=\sum b_i z_i$ divide $D_a F=\sum a_i\partial_i F\ne0$. At coordinate points with $b_i=0$ we get $a_i=0$. On two-coordinate subspaces we obtain $a_i=c b_i^5$ with common $c\ne0$ on the support. Three nonzero $b_i$ are impossible since $u+v+w$ does not divide $u^5+v^5+w^5$. A single nonzero coefficient is impossible by the product term in $F$. Thus $\ell=z_i-\zeta z_j$ up to scale and the product term on this hyperplane forces $\zeta^6=1$. The remaining factor up to scale is

$$
6\sum_{k=0}^4 z_i^{4-k}(\zeta z_j)^k +10\zeta^5\prod_{r\ne i,j}z_r .
$$

This is primitive and linear in any one of the four other variables, hence irreducible. The product test therefore removes $123+233+233$ and $133+233+233$ from the 29 candidates.

In degree six the full averaged kernel is the direct sum of $J_{F,6}$ and the span of the 120 monomials $z_i^3 z_j^2 z_k$ on distinct indices. The checker verifies annihilation on every complementary monomial. The 36 Jacobian multiples have distinct pivots with an exponent at least five, and $462-306=156$. This gives explicit equations for the 27 remaining patterns.

Run `python3 -B checks/three_summands.py`. The script checks ranks, enumerations, Hilbert coefficients and monomial vanishings. The deductions about regular sequences, nodal geometry and Gorenstein duality are arguments in prose.
