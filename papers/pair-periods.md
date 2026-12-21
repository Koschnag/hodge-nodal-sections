# Supplement P. Finite period tests for the full 405-plane candidate

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** The conclusion is a finite congruence for a specific class on the characteristic-five fiber. Neither an exact period identity nor an algebraic lift is established.

**Follow-up.** [Supplement T](formal-lift.md) subsequently proves the exact identities by comparison along a different family.

## 1. Which tests remain?

Take $Z$ from [O](plane-candidate.md) and $F_k=\sum X_i^6-kM$. Transport $[Z]$ horizontally from the Fermat center to $k=10$ in the common reduction disk of [K](five-period.md). A lift of the class to an algebraic surface cycle would force orthogonality to $\operatorname{Fil}^3$. We test the top form and the first coefficient derivatives, using the residue normalization in K.

The class is invariant under the group $H_3$ of O. Thus only the 22 sextics there can contribute among monomial directions. In characteristic zero the relation $X_i\partial_i F_k=6X_i^6-kM$ reduces the pure powers to a combination of the $M$ direction and the top form. Equivalently differentiate the coordinate rescaling in the residue. The invariant tests from K and the fifteen directions $X_i^3X_j^3$ therefore suffice. For completeness, the first derivatives span $\operatorname{Fil}^3$ modulo the top line by the degree-six Jacobian description of primitive cohomology. The ambient class needs no test.

**Finite result.** For the transported class of $Z$ the two invariant rows divided by $25$ and $5$ as in K and the fifteen additional rows divided by $5$ vanish modulo $5^{60}$, in the units specified below. All powers of 5 here refer to coefficients in characteristic zero, with the comparison taken before the Tate twist.

## 2. Intersection numbers on the fifteen summands

Fix a pair $I=\{i,j\}$ and write $R_I=X_i^3X_j^3$. On the group of even coordinate sign changes modulo scalars the character is $\chi_I(s)=s_i s_j$. The fifteen characters together with the trivial character exhaust that group. On the Fermat fiber represent the character in the Jacobian ring by residues with numerator exponents

$$
u_h=((3\mathbf 1_{a\in I}+h)\bmod 6)_{a=0}^5,\qquad h=0,1,3,4.
$$

These are exactly the allowed translates of the exponent vector of $R_I$. Both omitted translates have an exponent 5. This follows by diagonal characters including the contribution of the volume form. Write

$$
W_h=s_h!\operatorname{Res}\frac{X^{u_h}\Omega}{F_0^{s_h+1}},
\qquad (s_0,s_1,s_3,s_4)=(1,2,2,3).
$$

All four forms are over $\mathbf Q_5$. By opposite characters the only pairings are $q(W_0,W_4)=C$ and $q(W_1,W_3)=-C$ with $C\ne0$. For the sign, deform $W_0,W_3$ using the same numerators. They pair to zero everywhere by filtration and differentiate at zero to $W_1,W_4$ respectively.

Let $B_h=q([Z],W_h)$ at the center. The two paired contributions to the square are $Q_{04}=2B_0B_4/C$ and $Q_{13}=-2B_1B_3/C$. They are computable without periods. Use all 32 coordinate sign changes modulo scalars and put $a_s=Z\cdot sZ$. For even changes the two pairs have character $\chi_I$. For odd changes the exponent vector **including the volume form** gives $-\chi_I$ on $0,4$ and $+\chi_I$ on $1,3$. Thus

$$
Q_{04}=\frac1{32}\sum_s (\prod_a s_a)\chi_I(s)a_s,\qquad
Q_{13}=\frac1{32}\sum_s\chi_I(s)a_s.
$$

The additional odd sign changes are used only on the Fermat fiber. The intersection calculation in [the checker](../checks/pair_periods.py) gives

| Location of $i,j$ | Number | $Q_{04}$ | $Q_{13}$ |
| --- | ---: | ---: | ---: |
| In different three-coordinate blocks | 9 | $1215/16$ | $2187/16$ |
| In the same block | 6 | $10935/16$ | $19683/16$ |

In every case $Q_{04}/Q_{13}=5/9$. The contributions sum to $107163/8$, exactly $45927-405^2/6-41553/8$.

## 3. Testing the period in a pair direction

Write $f_j$ for the expression inside brackets in K, §3, **before** its sixth power. Put $\alpha_h=f_{(3+h)\bmod6}^2 f_h^4$. By [Pancratz–Tuitman, Theorem 4.3](https://arxiv.org/pdf/1307.1250#page=15) with the factorial cancellation explained in K,

$$
\varphi W_h=(-1)^{5-s_h}5^{4-s_h}\alpha_h^{-1}W_{4-h}.
$$

Since $Z$ is defined over $\mathbf F_5$, its class has eigenvalue 25. Thus $B_0=c_0 B_4$ and $B_1=c_1 B_3$ for $c_0=5/\alpha_0$, $c_1=-1/\alpha_1$. For the ratio $b=B_4/B_3$ this gives an exact square relation

$$
-\frac{c_0}{c_1}b^2=\frac{5}{9},\qquad 9\alpha_1 b^2=\alpha_0 .
$$

In particular $b$ is a unit. Also $B_3$ is a unit. Indeed $W_3$ is a second coefficient derivative of the top form with product of directions $\prod_{a\notin I}X_a^3$, by splitting this monomial into two sextics. The trace computation of [N, §2](plane-signs.md) on the special fiber gives respectively 1 and 2 up to common sign in the two rows of the table. Both are nonzero. This calculation uses a lift containing each individual plane to compute modulo 5, where all the lifts agree. It can equivalently use the order-zero term of the Taylor expansion of the second derivative.

The derivative in the direction $R_I$ at $k=10$ is tested using $\operatorname{Res}(R_I\Omega/F_{10}^2)$ up to sign. Write $a=(3,3,0,0,0,0)$ after relabeling, and put

$$
T_h=\sum_{r\ge0}\frac{10^{6r+h}}{(6r+h)!}
\prod_{i=0}^5\prod_{j=1}^{\lfloor(6r+h+a_i)/6\rfloor}
\frac{6r+h+a_i+1-6j}{6}.
$$

This is ordinary Griffiths reduction after $6r+h$ derivatives at the Fermat point. A remaining exponent 5 reduces to zero. The factorials in $W_h$ cancel the pole denominators. Divide the transported period by $5 B_3$. The result is

$$
u+vb,\qquad u=(T_3+c_1T_1)/5,\qquad v=(T_4+c_0T_0)/5 .
$$

The exact finite calculation gives units $u,v$ and, for $r_*=-u/v$,

$$
r_*\equiv7\pmod{25},\qquad 9\alpha_1 r_*^2\equiv\alpha_0\pmod{5^{60}}.
$$

The root sign matters. The first test of N for $R_I$ gives $u+vb=0\bmod 5$, so $b+r_*$ is a unit. Subtracting squares gives $b=r_*\bmod 5^{60}$. This proves the claimed finite test in all fifteen directions.

The script uses the same $r\le100$ Frobenius cutoff as K, §4 and [Pancratz–Tuitman, Proposition 4.10](https://arxiv.org/pdf/1307.1250#page=19). The omitted transport terms with $n=6r+h\ge96$ have valuation at least $3n/4-1>60$ even after row division. Replacing the units $\alpha_h$ by residues modulo $5^{60}$ is valid in the scaled row because $T_1$ and $c_0$ both contain a factor 5. The square check is made before multiplication by 5.

## 4. The central two rows

Use the central $w_j$ and $b_j$ of K. Here $q([Z],w_2)$ is a unit by the same trace calculation using $M^2$, which gives 3 up to sign. Normalize the pairings by this unit. The verified projection $81v_*$ gives the exact products $2b_0b_4=25/8$ and $-2b_1b_3=5/8$ by K, §2. To see the factors explicitly, the coordinates of $v_*$ are $(2,-5,1)/12$ in the orthogonal basis of J.

K's finite solution of the two scaled rows has these products modulo $5^{60}$. The actual pairings satisfy both scaled rows modulo 5 by N with $G=M$ and the top test, which fixes both signs by K's invertible minor. In detail the Frobenius relations now have coefficients of valuations 2 and 1. Dividing the two product congruences by those coefficients gives agreement of the squares of the units $b_4,b_3$ through at least 58 and 59 digits. To obtain 60 digits in both, apply the same calculation with two guard digits. [The guard-digit check](../checks/central_guard.py) works modulo $5^{62}$ and verifies both scaled rows, the invertible minor and the two products. K's bounds still apply since $3(96-1)/4-2>62$ and the Frobenius truncation was chosen for 64 digits. The sign agreement modulo 5 then gives equality of the units modulo $5^{60}$ and proves the row claim.

Run `python3 -B checks/plane_periods.py`, `python3 -B checks/pair_periods.py` and `python3 -B checks/central_guard.py`. Passing all rows at finite precision is compatible with a nonzero higher-order term. Even exact membership in the filtration would require a further algebraicity argument. The unresolved construction is a lift of a cycle class. Deforming all 405 planes individually is unnecessary.
