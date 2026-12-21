# Supplement T. Exact periods, all degrees and formal lifts at five

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** The input is [R](horizontal.md) and [S](split-transport.md). The two formal existence results below concern continuous groups. Algebraization remains open.

## 1. One disk, two lifts

Write $Y$ for the Fermat sextic over $\mathbf F_5$ and $\mathfrak X$ for the completion of the smooth projective $\mathbf Z_5$-model of $X_{10}$. Keep the cycle $Z$ of [O](plane-candidate.md). Let $i$ be the root of $-1$ equal to 2 modulo 5. On the disk $u=1+5t$ the family of R has constant reduction $Y$. It contains both $1$ and $3i$. The graph coefficients at $3i$ can be taken over the unramified quadratic extension.

**Proposition.** The crystalline class of $Z$ on $Y$ corresponds at $u=1$ to the de Rham class of $z_1$ of S. In particular it lies in $\operatorname{Fil}^2$ after comparison over $\mathbf Q_5$. Its projected square is $41553/8$.

Indeed at $3i$ the assertion follows from the flat graphs and compatibility with cycle classes. Use [Maulik–Poonen, Theorems 4.16 and 4.21 and §9.2](https://arxiv.org/pdf/0907.4781#page=12) as in [K, §2](five-period.md). On the formal disk the convergent isocrystal is pulled back from $Y$. Its constant sections are horizontal under the comparison. The explicit pairing formula in S is an equality over the number field of the graphs in algebraic de Rham cohomology. It therefore holds after embedding in the chosen local field. The horizontal formula of R is regular on the disk by the unit minors and denominator. Uniqueness of horizontal continuation there follows by the Taylor equation at $3i$ and analytic identity on the disk. Equivalently, in the constant isocrystal coordinates a horizontal analytic section has constant coefficients in characteristic zero.

This identifies the section at $1$. The filtration assertion follows from R, since annihilating $F^3$ is equivalent to membership in $F^2$ in weight four, and the ambient summand is already in $F^2$. Both projectors at the **endpoint** and the pairing commute with comparison by functoriality. The sixth-root average need not act on intermediate fibers. Thus the projected square is the one in O, $19\cdot81^2/24=41553/8$. The comparison descends to $\mathbf Q_5$ by scalar extension. This reasoning never identifies complex path transport with an arbitrary choice of a 5-adic path. The common algebraic horizontal formula and the graph normalization give the two comparisons separately.

## 2. Infinite identities and isolation in the Dwork disk

Comparison between lifts of $Y$ can equally be evaluated along the pencil $F_k=\sum X_j^6-kM$, $k=5t$, from $0$ to $10$. Both endpoint identifications use the same crystalline class. Consequently the two scaled rows of K and all fifteen scaled rows of [P](pair-periods.md) for $Z$ vanish **exactly**. For the normalized central solution $b_2=1$ this gives
$$
\sum_{j=0}^4 t_{hj} b_j=0\quad(h=0,1),\qquad
2b_0b_4=25/8,\qquad -2b_1b_3=5/8 .
$$
Here the products come from the projected square components in O and P. The unit minor of K identifies this solution with that of the convergent two-row system. In the separate notation $u,v,b,\alpha_0,\alpha_1$ of P, §3 we have
$$
u+vb=0,\qquad 9\alpha_1 u^2=\alpha_0 v^2,
$$
by $9\alpha_1 b^2=\alpha_0$. The signed first equality comes from the filtration, so squaring introduces no choice of root.

There is also a local converse for this **fixed class**. Divide its top period by $25$ times its central $w_2$ pairing at zero, obtaining $g(t)$. Divide a pair period by $5B_3$ as in P to get $h(t)$. The same Taylor expansions give restricted power series over $\mathbf Z_5$. In the top series a term of index $n$ has valuation at least $3n/4-2$, and the first two terms are integral from the Frobenius ratios. For the pair series the bound is $3n/4-1$, with $B_0/B_3$ divisible by 5. In particular only the lowest terms contribute modulo 5, with
$$
g(t)\equiv 2+3t+3t^2=3(t-2)^2,\qquad
h(t)\equiv 2+4t=4(t-2)\pmod5.
$$
The residues follow from K, §4 and P, §§3–4. The derivative $g'$ is the scaled second central row. Since $g(2)=g'(2)=h(2)=0$ exactly, translating by 2 and dividing shows that $g/(t-2)^2$ and $h/(t-2)$ are restricted power series with nonzero constant reductions. They are units on the whole closed disk. Thus the fixed crystalline class satisfies the filtration condition there **only** at $k=10$, even after extending the valued field.

[The finite cross-check](../checks/critical_periods.py) reconstructs the periods from intersection ratios, Frobenius and first signs. Run `python3 -B checks/critical_periods.py`. It lifts the simple roots of $g'$ and $h$ separately through 60 digits, tests the critical value and rejects $t=7$ modulo 25. The proof of the exact zeros uses §1.

## 3. Removing the degree cutoff

For **every** integral surface cycle $S$ on $X_{10,\mathbf C}$ the projected specialization satisfies, in the coordinates of [J](fermat-five.md) and O,
$$
P_5[S_5]=n v_*,\quad v_*=(7a-6b+3c)/3,\quad
D_5(S)=9n,\quad q(P[S],P[S])=19n^2/24,\quad
n\in\mathbf Z,\quad n\equiv\deg S\pmod2 .
$$

Indeed by [I, §5](odd-tensors.md) and K, §2 the projected class has Frobenius eigenvalue 25 and satisfies the central filtration equations. Before normalization these are two homogeneous equations in $b_2,b_3,b_4$ after substituting $b_0=c_0b_4,\ b_1=c_1b_3$. The scaled minor on $b_3,b_4$ is a unit. Thus the solution space is a line over $\mathbf Q_5$, even allowing $b_2=0$. By §1 it contains the nonzero projection $81v_*$ of $Z$. Coordinates in the three-dimensional fixed space are rational by the nonsingular intersection matrix, so the scalar $n$ is rational. The coordinate of $e_0$ in $v_*$ is $1/6$, giving $D_5=9n$. This proves integrality away from 3.

For integrality at 3 the plane lattice argument of O, §1 applies to the actual integral specialization. Its first Hermite coordinate is $-16n$, integral at 3 by Shimada's 5-primary quotient theorem there. Thus $n$ is integral. The parity follows from $D_5=2\deg(S_5\cdot T)-9\deg S$. The norm follows by the same pairing. No bound on a degree or a self-intersection is required. This is a restriction on actual surfaces, with no existence assertion.

## 4. An integral continuous Chow lift

Write $X_n=\mathfrak X\bmod 5^n$, so $X_1=Y$. The cycle class $[Z]\in CH^2(Y)$ is in the image of
$$
CH^2_{\rm cont}(\mathfrak X)\longrightarrow CH^2(Y)
$$
in the sense of [Bloch–Esnault–Kerz, Definition 8.1 and Theorem 8.5(1)](https://arxiv.org/pdf/1203.2776#page=19). Here $r=2<5$, the residue field is perfect, the base is its Witt ring, and the model is smooth projective. We explain why the **integral refined** obstruction vanishes.

In the notation of their §§7–8, the obstruction is the image of the refined crystalline class in the continuous degree-four hypercohomology of
$$
[25\mathcal O\ \xrightarrow{d}\ 5\Omega^1],
$$
in degrees zero and one. The map to the unweighted complex $[\mathcal O\to\Omega^1]$ sends it to the ordinary crystalline obstruction by their Definition 8.2 and comparison diagram. These complexes can be computed on the projective model over $\mathbf Z_5$, taking weighted terms as the indicated submodules there. Indeed coherent cohomology gives the completed modules by formal functions, and the pro-systems of the weighted terms agree with those of their reductions using the cofinal shifted 5-adic filtrations. Finite-length cohomology at each level gives the Mittag-Leffler property. This argument applies term by term and is compatible with the relative de Rham differential.

On this model $H^3(\mathcal O)=0$, $H^4(\mathcal O)=\mathbf Z_5$, $H^4(\Omega^1)=0$ and $H^3(\Omega^1)$ is free. To check the last two assertions, adjunction trivializes the relative canonical bundle. From the restricted Euler and normal sequences,
$$
0\to\mathcal O\to\mathcal O(1)^6\to T_{\mathbf P^5}|_X\to0,
\qquad 0\to T_X\to T_{\mathbf P^5}|_X\to\mathcal O(6)\to0,
$$
we obtain $H^2(T_X)=0$ and $H^1(T_X)$ the cokernel of the infinitesimal coordinate action in degree six modulo the equation. The required line-bundle vanishings follow by restricting from projective space. Modulo 5 this action on matrices modulo scalars is injective, since the 36 monomials $X_i^5X_j$ are distinct and the only relation upon passage to the hypersurface is the scalar one. Thus $H^0(T_X)=0$ and the cokernel is free of rank $461-35=426$. Relative Serre duality gives the stated conclusions, with no torsion extension from the next cohomology group.

The weighted obstruction group is consequently an extension of $25H^4(\mathcal O)$ by $5H^3(\Omega^1)$, by the two-term spectral sequence. The unweighted group is the analogous extension without the factors. Both outer maps are injective, and the unweighted group is torsion-free. Section 1 kills the unweighted obstruction over $\mathbf Q_5$, hence integrally, and the weighted obstruction then vanishes by injectivity. This proves the continuous lifting assertion. Top truncation using [Proposition 7.2(2),(4)](https://arxiv.org/pdf/1203.2776#page=17) also yields compatible classes in $H^2_{\rm Nis}(Y,\mathcal K^M_{2,X_n})$ restricting to the original class under the Milnor cycle map.

## 5. Rational continuous K-theory

On the regular special fiber take $x=[\mathcal O_Z]\in K_0(Y)$. The Chern character starts in codimension two with the fundamental cycle by the leading-term formula for coherent sheaves. In degrees six and eight cohomology is spanned by ambient powers by weak Lefschetz and duality, using the smooth lift for comparison. Thus all its crystalline Chern character components meet the required filtrations by §1. [Antieau–Mathew–Morrow–Nikolaus, Theorem D](https://www.imo.universite-paris-saclay.fr/~matthew.morrow/Antieau%2C%20Mathew%2C%20Morrow%2C%20Nikolaus%2C%20On%20the%20Beilinson%20fibre%20square.pdf#page=5) gives a lift of $x$ to $K^{\rm cts}_0(\mathfrak X;\mathbf Q)$, meaning the rationalized zeroth group of the homotopy limit over the thickenings. The large-prime hypothesis of the earlier K-theory theorem of Bloch–Esnault–Kerz would fail here.

Neither continuous lift supplies a compatible system of actual vector bundles or embedded surfaces. An algebraization argument is still needed. The obstruction for the specific reduced subscheme in O, §4 persists.
