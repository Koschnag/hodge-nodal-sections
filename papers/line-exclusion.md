# Supplement Y. Every curve of lines gives zero after projection

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** We complete the [archived calculation for six distinct marks](../archive/continuation/notes/Fano-Globalkurve-und-Projektor.md) by treating all collisions and vanishing coordinates. Applied to [X](split-lines.md), the result forces exact cancellation of its positive partial intersection.

## 1. Statement

Let $X_{10}$ be $\sum X_i^6=10\prod X_i$ in $\mathbf P^5_{\mathbf C}$. Write $G$ for the diagonal sixth roots with product one modulo common scalars, and $P$ for averaging by $G$ on primitive degree-four cohomology, extended by zero on $h^2$. For a curve $C$ in the scheme of lines, let $Z_C$ denote the pushforward of its universal line to $X_{10}$, with the degree of the map included.

**Proposition.** For every curve cycle $C$ one has $P[Z_C]=0$. In particular any surface swept out by a curve of lines has zero projected class. In the family of [R](horizontal.md), every irreducible horizontal surface in the relative scheme of lines contributes zero to the intersection test of [U](total-space.md).

Only the indicated projection vanishes. The statement leaves other primitive classes and surfaces obtained from higher-degree curves open.

It suffices to treat a reduced irreducible curve. If its general line has some identically zero coordinate, irreducibility puts the family in a fixed coordinate hyperplane. This section of $X_{10}$ is a smooth Fermat threefold. The class of every divisor on it is a multiple of the hyperplane class by weak Lefschetz. Pushing to $X_{10}$ gives an ambient class.

## 2. A finite list for repeated marks

On a line with no identically zero coordinate write $X_i=\lambda_i L_{j(i)}(r,s)$ for pairwise nonproportional binary linear forms $L_1,\ldots,L_e$. Their zeros are the marks, with multiplicities $m_j$. We have $e\ge2$ by the rank of the parametrization. Define
$$
c_i=\frac{\lambda_i^6}{10\prod_\ell\lambda_\ell},\qquad
C_j=\sum_{i:j(i)=j}c_i .
$$
The equations are
$$
\prod_j L_j^{m_j}=\sum_j C_jL_j^6,\qquad \prod_i c_i=10^{-6}. \tag{1}
$$
Conversely, given such individual weights, take $\lambda_i^6=10c_i$ with product of the $\lambda_i$ equal to one. The product constraint makes this possible. Dividing by common sixth roots gives $6^4$ choices. They give distinct lines for $e\ge3$, since a projective change preserving three labeled marks is the identity. The choices form a $G$-torsor. For prescribed marks and forms all $C_j$ are unique if they exist, by linear independence of at most seven distinct points of the degree-six rational normal curve.

The product of commuting operators
$$
\prod_j \left((\partial_s L_j)\partial_r-(\partial_r L_j)\partial_s\right)
$$
annihilates the right side of (1). Apply it to the left side. For $e=2$ take $r,s$, which give a nonzero mixed derivative. For $e\ge3$ label in descending order of multiplicities, fixing an order among ties. By a change of coordinates and individual scalings take the first $e$ forms of
$$
r,\quad s,\quad r+s,\quad r+a s,\quad r+b s .
$$
For $e=3$ the partitions $(4,1,1),(3,2,1),(2,2,2)$ have respective leading coefficients $-12,8,8$ in $r$. For $e=4$ the coefficients in descending powers of $r$, divided by six, are

| Multiplicities | $r^2$ | $rs$ | $s^2$ |
| --- | --- | --- | --- |
| $(3,1,1,1)$ | $4a^2-5a+4$ | $-2a(a+1)$ | $-3a^2$ |
| $(2,2,1,1)$ | $a+1$ | $2(3a^2-2a+3)$ | $a(a+1)$ |

Neither row has a common root. For $e=5$ the partition is $(2,1,1,1,1)$. The result divided by twelve is $Ur+Vs$, with
$$
\begin{aligned}
U&=a^2b+a^2+ab^2-3ab+a+b^2+b,\\
V&=3a^2b^2-2a^2b+3a^2-2ab^2-2ab+3b^2,\\
\operatorname{Res}_b(U,V)&=12a^2(a^2+1)(a^2-2a+2)(2a^2-2a+1).
\end{aligned}
$$
Here $a=0$ is a collision. On the other three factors in order the common-root ideals give $b=(a+1)/2,\ 2-a,\ 2a-1$ respectively. Thus there are six ordered configurations. For each, solving all seven binary coefficients of (1) gives
$$
C_1^2 C_2 C_3 C_4 C_5=1/11390625 .
$$
In particular all singleton weights are nonzero. The two individual weights at the double mark have sum $C_1$ and product $10^{-6}/(C_2 C_3 C_4 C_5)$. Their discriminant is nonzero. They can be assigned to their two coordinate labels in exactly two ways.

Consequently the locus of lines with a repeated mark and no vanishing coordinate has exactly
$$
\binom62\cdot6\cdot2\cdot6^4=233280
$$
complex points. The binomial coefficient chooses the repeated pair, and the order on the remaining labels was fixed in advance. This is a set-theoretic count in that stratum. Such a point can be in the closure of the distinct-mark locus. Finiteness excludes a curve generically in the stratum.

## 3. Six distinct marks

Here we give the elimination and arithmetic argument of the archive to specify precisely what is needed. Normalize three labeled marks to $0,1,\infty$. At least one of the others varies on a curve, since fixed marks give finitely many lines by (1). Call it $\nu$ and the other two $a,b$. Use the forms $r-ts$ at finite marks $t$ and $s$ at infinity. Set
$$
d(z)=z(z-1)(z-\nu)(z-a)(z-b)=\sum_{j=0}^5 d_jz^j,\qquad
m_i=(-1)^i d_{6-i}/\binom6i\quad(0\le i\le5),
$$
with $d_6=0$. Now $m_i$ denote moments. The first six coefficient equations are $\sum_{d(t)=0} c_t t^i=m_i$. Inverting the first five by Lagrange interpolation gives
$$
N(z)=\sum_{i=0}^4m_i\sum_{\ell=i+1}^5d_\ell z^{\ell-i-1},\qquad c_t=N(t)/d'(t).
$$
Using $d(t)=0$ for the fifth and sixth powers gives the remaining equations
$$
E=m_5+\sum_{i=0}^4 d_i m_i=0,\qquad
c_\infty=d_0+\sum_{i=0}^4d_i m_{i+1},\qquad
K=10^6 c_\infty\prod_{d(t)=0}N(t)-\prod_{d(t)=0}d'(t)=0 .
$$

Over $\mathbf Q$ the resultant in $b$ of $E,K$ is a nonzero constant times $LH$, with
$$
L=3a^2-(2\nu+2)a+3\nu^2-2\nu+3
$$
and $H$ primitive over $\mathbf Q[\nu]$ of bidegree $(40,40)$. The discriminant of $L$ in $a$ is $-32(\nu^2-\nu+1)$. Reduction modulo $L$ over $\mathbf Q(\nu)$ gives degrees 1 and 10 in $b$ and gcd one, so this factor gives no finite generic solution. Off $L$ the leading coefficient of $E$ in $b$ is invertible at the generic point of $H$. There $b$ is uniquely determined. Indeed the resultant has order one and, with $E$ made monic, is up to a unit the determinant of multiplication by $K$ modulo $E$. The corank over the residue field is the degree of the gcd. It is at least one and at most the order of the determinant in the discrete valuation ring.

For clarity, geometric irreducibility of $H$ uses two different arithmetic tests.

1. The specialization $H(3,a)$ remains of degree 40 and is irreducible over $\mathbf Q$. With primitivity this proves irreducibility over $\mathbf Q(\nu)$. The leading coefficient in $a$ contains $\nu^2-\nu+1$ exactly once, so the closure in $\mathbf P^1\times\mathbf P^1$ has a smooth point at $a=\infty$ with residue field $\mathbf Q(\sqrt{-3})$. Its derivative in $\nu$ in the reciprocal chart is nonzero. The algebraic constants in the function field embed in this residue field, since both a nonzero constant and its inverse are integral over the normal local ring.
2. The point above $\nu=3$ with residue field $\mathbf Q[a]/(H(3,a))$ is smooth by separability. The constants also embed there. At 71 the primitive specialization keeps full degree and factors squarefreely into eight irreducible quintics. Hence there is a place of residue degree five, incompatible with containing $\mathbf Q(\sqrt{-3})$ since 71 is inert there. Thus the constants are $\mathbf Q$. In characteristic zero this gives geometric irreducibility.

The [global resultant check](../archive/continuation/exhibits/Fano-Globalkurve.gp) verifies these polynomial assertions. A [separate computation at 3](../archive/continuation/exhibits/Fano-Kreuzverhaeltnis-3.gp) reconstructs the weights and checks the original binary identity.

There is therefore at most one ordered curve of distinct marks dominant over $\nu$. For our given family such a curve exists. Transposing $a,b$ preserves the equations and $\nu$, so preserves this curve. Above its generic point the $G$-torsor of (1) has transitively permuted components. Thus the transposition takes the original curve of lines to a $G$-translate, also after taking closures. The incidence construction commutes with these actions.

On the other hand every coordinate permutation acts on $\operatorname{im}P$ by its sign. The five invariant primitive residues have numerators $1,M,\ldots,M^4$, $M=\prod X_i$, and the volume form changes by the sign, as in [R, §§2–4](horizontal.md). Since $P$ commutes with permutations and absorbs $G$, the projected incidence class is equal to its negative. This proves the first assertion.

## 4. Cancellation on each horizontal component

Let $D$ be an integral surface of lines dominating the smooth base curve $B$ of R. Take its closure over $B$ in the relative Grassmannian. It is proper and flat over $B$ by torsion-freeness over the local discrete valuation rings. The same holds for its universal projective line bundle. Push the latter's fundamental cycle to the total fourfold family. Refined pullback to a fiber commutes with this proper pushforward, so its flat cohomology section $z_u$ evaluates to the incidence cycle of the full fiber curve, including multiplicities. At $u=1$ the first assertion gives $Pz_1=0$.

Let $e$ be the self-adjoint relative projector onto the summand called $E$ in R. At $1$ we have $Pe=P$, since $G$ contains the cube-root subgroup there and its primitive invariants transform by the sign under the block permutations. By R the global flat sections of that summand are spanned by $c_u$ from [S](split-transport.md), with $Pc_1\ne0$. Thus $e z_u=\lambda c_u$ for a constant $\lambda$, and $0=Pz_1=\lambda Pc_1$ forces $\lambda=0$. In particular
$$
\langle c_*,z_{3i}\rangle=\langle c_*, e z_{3i}\rangle=0 .
$$
This argument applies separately to every such $D$. It requires no identification of the global components with one another.

Take once each of the distinct horizontal components carrying the 729 curves of X. By its local multiplicity computation those curves contribute $+334611$ to the sum of these pairings. Therefore **all remaining fiber curves on those components together contribute $-334611$**, with their incidence and specialization multiplicities. This determines their aggregate contribution without listing them. The line construction cannot supply the witness in U.

## 5. Checks

Run `python3 -B checks/line_exclusion.py` for the [nine partitions and the weight calculation](../checks/line_exclusion.py). Run `python3 -B checks/replay.py --archive` for both archived PARI/GP checks as well. The arguments about geometric irreducibility, group actions and specialization are in prose.
