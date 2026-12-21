# Supplement AA. A dihedral obstruction to six cubics at coefficient ten

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** This is a computer-assisted argument over $\mathbf C$. The finite computations use Singular and PARI/GP. The valuation argument in §3 is necessary for the conclusion in characteristic zero.

**Proposition.** Put $F=\sum_{j=0}^5 X_j^6-10\prod_{j=0}^5 X_j$. There is no expression of $F$ as a quadratic form in six cubics whose span is stable under the order-ten dihedral permutation group on any five coordinates, fixing the sixth. Cyclic symmetry alone and unrestricted spans remain open.

## 1. Why the proposed chart is exhaustive for this group

Reorder the coordinates and use the Fourier substitution of the [construction plan](../research/next-run.md),
$$
X_j=r+\sum_{a=1}^4\zeta^{ja}y_a\quad (0\le j<5),\qquad X_5=v,
$$
where $\zeta$ is a primitive fifth root of unity. Rotation acts with weights $a$ on $y_a$. Reflection $\rho$ sends $y_a$ to $y_{5-a}$. The sextic is smooth. A singular point cannot have a zero coordinate, and multiplying the six nonzero gradient equations would give $6^6=10^6$.

By [M, §1](four-symmetry.md), the quadratic form has rank six and the cubic map is finite and onto in projective space. The quadratic form on the output is group invariant by surjectivity and homogeneity. The restriction of the map to the projective line on $r,v$ has one-dimensional image and its vector representatives are fixed by the group. This requires at least two trivial dimensions. The four $y_a$ axes have nonzero images of distinct rotation weights $3a\bmod 5$, accounting for the remaining four dimensions. Thus the fixed binary part splits as a product of two linear coordinates on the output. The other weight spaces pair nondegenerately with their opposites, interchanged by reflection. Rescaling over $\mathbf C$ gives
$$
F=AB+C\rho(C)+D\rho(D), \tag{1}
$$
where $A,B$ are fixed cubics and $C,D$ have weights one and two. No separate hypothesis about the ranks of coefficient matrices is needed.

## 2. Two subsystems in five unknowns each

Set $r=1,v=t$. Use a subscript $ijkl$ for the coefficient of $y_1^iy_2^jy_3^ky_4^l$, as a polynomial in $t$. Write $A_0=A_{0000}$ and similarly for $B$. Reciprocal scaling makes both monic since
$$
A_0B_0=t^6-10t+5.
$$
There are ten unordered partitions into triples of distinct roots. Interchanging $A,B$ preserves (1).

| Side | $a,b$ | $q$ | $s$ | $\ell$ | $h$ |
| --- | --- | --- | --- | --- | --- |
| 1 | $A_{1001},B_{1001}$ | $C_{1000}$ | $D_{0003}$ | $D_{2000}$ | $C_{2001}$ |
| 2 | $A_{0110},B_{0110}$ | $D_{0100}$ | $C_{0300}$ | $C_{0020}$ | $D_{0210}$ |

Put $H=150+50t$, $K=450-50t$, $L=30-10t$, $G=300-50t$ and $J=300+50t$. On either side, $a,b,\ell$ have degree at most one, $q=x+yt+zt^2$ and $s,h$ are scalars. The following equations appear directly in (1).
$$
aB_0+bA_0+q^2=H,\qquad
ab+\ell^2+2hq=K,\qquad
s\ell=L,\qquad s^2+h^2=100. \tag{2}
$$
The [driver](../checks/dihedral_exclusion.py) matches the coefficients with the original 62 rows, including the two additional equations used below. It runs the direct expansion and Fermat control of the [generator](../checks/dihedral_start.py).

Since $L\ne0$, set $w=s^{-2}$ and $\ell=L/s$. Solve the coefficients of $1,t,t^2,t^3$ of the first equation for $a,b$ using columns $B_0,tB_0,A_0,tA_0$. The determinant is a unit at the primes below for every partition. The resulting coefficients are polynomials of degree at most two in $x,y,z$. Keep five equations in $x,y,z,h,w$,
$$
[t^4]\left(aB_0+bA_0+q^2-H\right)=0,\quad
[t^j]\left(ab+L^2w+2hq-K\right)=0\ (0\le j\le 2),\quad
(100-h^2)w-1=0. \tag{3}
$$

## 3. Why every hypothetical solution reduces

A complex solution would give a solution over $\overline{\mathbf Q}$ by the Nullstellensatz, since the coefficient equations are rational. Embed that algebraic field into $\overline{\mathbf Q}_p$. Either $p=839$ or $p=3329$ suffices separately. At both primes the axis sextic splits with six distinct roots in $\mathbf F_p$, so its monic factors are integral and reduce to one of the ten tested partitions.

Give $x,y,z,h,w$ weights $1,1,1,3,4$. The weighted degrees in (3) are bounded by $2,4,4,4,10$. For each partition the checker verifies the following facts modulo $p$.

1. The first equation has nonzero constant term. The four-by-four pivot above is invertible.
2. The highest weighted forms of the five equations have no common zero with $(x,y,z)\ne0$ over $\overline{\mathbf F}_p$. In each of the charts $x=1,y=1,z=1$ separately the augmented ideal contains 1. These charts suffice by weighted scaling.

Use the $p$-adic absolute value, with $\|q\|$ the maximum coefficient norm. Suppose
$$
R=\max(\|q\|, |h|^{1/3}, |w|^{1/4})>1.
$$
Divide each variable by the corresponding weighted power of an element of absolute value $R$ and reduce. At least one coordinate survives and the highest forms vanish. Hence $\|q\|<R$. At zero scaled quadratic the three middle forms give $L^2\bar w=0$ for the scaled reduction $\bar w$, so only the scaled $h$ can survive. Then $|h|=R^3$ and $|w|=|h|^{-2}$ by (3).

If $\|q\|\ge1$, the equation $2hq=K-ab-L^2w$ is impossible. The right side has norm at most $\|q\|^4$ by integrality of the coefficients in the expressions for $a,b$. The left side has norm $R^3\|q\|>\|q\|^4$. If $\|q\|<1$, the first equation of (3) reduces to its nonzero constant term, also impossible.

Thus all five variables are integral. The equation for $w$ implies that $s^2=100-h^2$ is a unit. This proof allows every other coefficient outside these subsystems to have arbitrary valuation.

## 4. A necessary determinant even at rank drops

Let $m=D_{0011}$ be linear in $t$, and set $c=C_{0012}$, $\alpha=B_{0021}$ and $\beta=A_{0021}$. Rows $0021$ and $0013$ of (1), with the latter multiplied by $s_1$, give
$$
\alpha A_0+\beta B_0+q_2m=G-q_1 L/s_2,\qquad
s_1c q_1+L m=s_1J-s_1^2q_2. \tag{4}
$$
For a pair $(P,Q)$ retain the coefficients of degrees $0,1,2,3$ of $P$ and $0,1$ of $Q$, in that order. Write $\Delta(P,Q)$ for the determinant of the six columns given by
$$
(A_0,0),\ (B_0,0),\ (q_2,L),\ (tq_2,tL),\ (0,q_1),\ (P,Q).
$$
Put $S=100-h_1^2$, $T=100-h_2^2$, $E=\Delta(G,-S q_2)$, $B'=\Delta(0,J)$ and $W=\Delta(q_1L,0)$. Consistency requires $E+s_1B'-W/s_2=0$. Squaring twice yields the necessary identity
$$
N=\left(T(E^2+S B'^2)-W^2\right)^2-4 S T^2 E^2 B'^2=0. \tag{5}
$$
This implication divides by no minor and covers both choices of each square root. It holds before reduction. All coefficients in (5) are integral by §3, regardless of integrality of $m,c,\alpha,\beta$.

## 5. Exact computation over algebraic closures

For each partition Singular computes a Gröbner basis of (3) and changes order by FGLM. The quotient has dimension 106. The lexicographic basis yields a monic squarefree degree-106 polynomial $f(h)$ and polynomials for the three coordinates of $q$ in $h$. The checker reduces this basis back against the original one, checks the relation for $w$, and verifies $\gcd(f,h^2-100)=1$. In particular these expressions hold on every solution.

The [PARI/GP routine](../checks/dihedral_pair.gp) factors $f$. For each irreducible factor it takes one root for $h_1$ in the corresponding finite extension, substitutes the two quadratic coefficient triples and forms (5) modulo $f(h_2)$. In each extension the gcd of $N$ with $f(h_2)$ is 1. Frobenius conjugacy covers all roots of the first factor. This is a test over the algebraic closure, including all $106^2=11236$ ordered pairs per partition.

| Prime | Partitions | Dimension per side | Compatible ordered pairs per partition |
| ---: | ---: | ---: | ---: |
| 839 | 10 | 106 | 0 |
| 3329 | 10 | 106 | 0 |

This contradicts (5) after reduction, proving the proposition subject to the exact computations. An exploratory prime, 2311, failed the boundary test on a partition and was discarded. No conclusion uses that prime. The two successful runs share code and provide a check on the choice of prime.

Run from the repository root with Python, SymPy, Singular and PARI/GP.

```sh
python3 -B checks/dihedral_exclusion.py
```

The calculation used Singular 4.4.1 and PARI/GP 2.17.2. The surviving problem is to construct a cycle outside this symmetry restriction. The obstruction gives no general obstruction to algebraicity of the invariant line.
