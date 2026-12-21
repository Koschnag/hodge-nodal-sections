# Reconstructing sums of algebraic classes

**Research log · 21 December 2026 · AI-assisted, unrefereed.** [Tests for three arbitrary complete intersections](three-summands.md) · [Nodal orbit code](../checks/nodal_sums.py) · [Fermat example](../checks/fermat_sum.py)

We give two inverse calculations with different scopes. On the coefficient-ten Dwork fourfold we recover sums in a fixed orbit of known classes and compute two minimal support sizes **inside that orbit**. On a Fermat fourfold we recover a sum of three projective complete intersections and prove minimality **among all projective complete intersections**. Neither input is an unknown rational Hodge class on a general variety.

## 1. The orbit on the coefficient-ten fourfold

Use the primitive class $\gamma$ and its period normalization in [the earlier tests, §§2–5](jet-tests.md). Our input about algebraicity is the [nodal quadric argument](../papers/nodal-quadric.pdf). Use the primitive projection of a rational surface cycle on the section. The following quadrics specify supporting sections. They do not give expanded defining equations of individual surfaces.

Let $m=(e_1,e_2,e_3)$ be one of the 15 perfect matchings of the six coordinate labels. Write $p_i$ for the product of the two coordinates in $e_i$. Permute the original pairs to $m$ and multiply the transported class by the sign of the permutation to compensate for the residue volume. Let $\zeta$ be a primitive sixth root and use the group

$$
G=\{(a,b,c)\in(\mathbf Z/6)^3:a+b+c=0\}/\langle(2,2,2)\rangle .
$$

There are twelve elements, represented by $a=0,1$, $b=0,\ldots,5$, $c=-a-b$. Multiply the second coordinate of each pair by the respective power $\zeta^a,\zeta^b,\zeta^c$ and push forward. Write $\gamma_{m,g}$ for the result. Its support is on the section with equation $\zeta^{-a}p_1+\zeta^{-b}p_2+\zeta^{-c}p_3=0$. All classes are rational even when the automorphism is defined over a larger field.

The period table vanishes unless the two exponents in each pair agree modulo six. On a surviving monomial write their common residues as $r_1,r_2,r_3$. The phase is $\zeta^{a r_1+b r_2+c r_3}$. It is well defined since $2\sum r_i=0$ modulo six. Conversely every product-one diagonal action gives these three pair weights and the inverse scalings within pairs fix the functional. Thus these 180 signed translates account for the orbit under permutations and the diagonal group, up to sign.

The frequency of an exponent vector is its reduction modulo six and common translation. Use the five rows of [the period table](jet-tests.md#2-recovering-a-low-degree-supporting-equation-from-a-full-class), together with permutations. For a fixed matching we find the following frequencies.

| Sorted pair residues of a representative | Count | Matchings carrying each frequency |
| --- | ---: | ---: |
| 222 | 1 | 15 |
| 033 or 114 | 3 | 3 |
| 024 | 2 | 1 |
| 123 | 6 | 1 |

The two rows with three distinct residues determine the pairing of the six labels. The row with two equal residues specifies just one exceptional edge $E$, and gives the sign $(-1)^{g_E}$, where $g_E$ is the exponent on that pair. For each shared frequency the original values on its entire block of monomials agree across the contributing matchings. The checker verifies this including the Jacobian reductions, on all 6,188 monomials of degree twelve. All twelve characters on each matching are distinct. Fourier inversion therefore separates every block, and distinct blocks have disjoint support. The orbit span has dimension

$$
1+15+15\cdot8=136 .
$$

The rank is the same over $\mathbf Q$ for the rational classes and over $\mathbf C$ after extension. Here we use nondegeneracy of the primitive middle pairing. Of the 136 directions, 30 are already in the earlier purely middle subspace, so this recovers the earlier lower bound $1170+106=1276$, with no further increase.

**Inversion.** Given a normalized moment table, divide one entry from each block by the corresponding nonzero base value. Assign the resulting number to one matching carrying the block, putting zero on its other occurrences. Call those numbers $d_{m,\chi}$. Set

$$
w_{m,g}=\frac1{12}\sum_{\chi}d_{m,\chi}\chi(g)^{-1}.
$$

Check all coefficients for rationality and verify the whole table, including zero entries. For rational combinations of translates complex conjugation on the normalized coefficients interchanges inverse characters. The shared characters are real and their assignment preserves this symmetry. Thus the formula gives rational weights for such inputs. It gives a choice of representation, which can have more terms than necessary. The code tests it on a mixture with nontrivial sixth roots using exact arithmetic in $\mathbf Q(\zeta)$.

## 2. Two sharp lengths in this orbit

Both target classes below have zero components in the eight frequencies unique to each matching. Consequently on any given matching the weights are constant on the cosets of the order-three subgroup $H$ of even triples. Indeed the four remaining characters are exactly the characters of $G/H$. Group three translates into a packet, their average over one coset. Each packet contributes unit constant coordinate and signs on just its three edges. The four sign patterns are $(+++),(+--),(-+-),(--+)$. Its coefficient is the sum of the three individual coefficients. Every nonzero packet costs exactly three translates, even with arbitrary complex coefficients.

**The invariant average.** For any one matching,

$$
P_0\gamma=\frac1{12}\sum_{g\in G}\gamma_{m,g}.
$$

This has unit constant coordinate and zero edge coordinates. For a shorter representation a matching used just once would need all three of its edges covered by the other packets. A different matching shares at most one edge with it. With at most three packets this is impossible, unless all packets use one matching or no matching occurs just once. The latter case also forces a single matching. On one matching the four sign patterns form the four columns of an invertible character matrix after adding the constant row. The unique solution uses all four with weight $1/4$. Thus twelve translates are necessary.

The checker enumerates all supports of at most four packets out of sixty. A lone occurrence of any edge eliminates a support immediately. For every other support it solves all sixteen coordinate equations, omitting only identically zero rows. It finds **105** shortest representations, all with equal packet weights. There are 15 using one matching and 90 using two. For the latter, two matchings sharing one edge each contribute two packets with the same sign on the shared edge and opposite signs on their other edges. Choose opposite shared signs between the matchings. There are $15\cdot6/2=45$ such unordered pairs and two choices of sign.

**The marked endpoint.** Use the two triples of labels $A_i,B_i$ indexed by $i\in\mathbf Z/3$ from [the transport comparison](jet-tests.md#5-recovering-a-previously-transported-class-at-the-endpoint). Write $T_m=\tfrac13\sum_{g\in H}\gamma_{m,g}$ for the all-positive packet. Let $M_i$ pair $A_i$ with $B_i$ and match the remaining two labels on each side internally. Let $N_s$ pair every $A_i$ with $B_{i+s}$. Then the earlier normalized endpoint $\eta$ has the explicit expression

$$
\eta=\sum_{i=0}^2 T_{M_i}-\frac43 T_{N_0}-\frac13(T_{N_1}+T_{N_2}).
$$

The constant coordinate is one. An internal edge occurs once with coefficient one. Every cross edge has coefficient $-1/3$, including the three corrected by $N_0$. These are exactly the required coordinates. The checker compares the resulting moments with the independent transported table on all 1,751 bounded basis monomials. The scale $c_1=\pm(27/8)\eta$ uses the earlier square and orientation argument. This is a formula at the endpoint.

All fifteen edges are required. Five packets could cover them only by a partition into matchings. Some matching must contain an internal edge, and every such matching must also contain a cross edge since the two sides are odd. On disjoint packets this would assign equal absolute coefficients to these two edges, impossible. Hence **18** translates are necessary and sufficient. Both minimality statements are relative to the 180 signed primitive translates only.

## 3. Recovering three complete intersections from the periods alone

Use the smooth Fermat model $F=\sum_{i=1}^3(x_i^6-y_i^6)$. On each pair select a three-element subset $A$ of the residues modulo six and impose the cubic

$$
f_A(x,y)=\prod_{r\in A}(x-\zeta^r y).
$$

Three such equations give a projective complete intersection, a reduced union of 27 planes as a cycle. The three polynomials use disjoint pairs, and the sextic is the sum of their products with the complementary cubics. With the common normalization of [the plane period calculation](period-square.md#4-a-rational-negative-control), only monomials of degree four on every pair contribute. Their $5\times5\times5$ table is a pure tensor with factors

$$
v_A(j)=\sum_{r\in A}\zeta^{jr},\qquad 1\le j\le5.
$$

Complementing a subset multiplies its factor by $-1$, so choose representatives containing zero and retain signed weights. The code supplies only the 125 entries of the summed tensor to the inverse routine. It assumes the paired model and the dictionary of possible cubic factors. It recovers the following triples. Digits in each entry list roots by their exponents.

| Weight | First cubic | Second cubic | Third cubic |
| ---: | --- | --- | --- |
| 1 | 025 | 025 | 014 |
| 7 | 014 | 014 | 025 |
| $-11$ | 034 | 012 | 035 |

For the inverse, on each axis apply the linear map with entries $(\zeta^{-ij}-\zeta^{-5j})/6$ for $0\le i\le4$, $1\le j\le5$. It sends $v_A$ to the rational vector with entries $\mathbf 1_A(i)-\mathbf 1_A(5)$. The missing trivial frequency cancels in this difference.

Use a [matrix pencil for tensor decomposition](https://www.sitanchen.com/cs224/f23/notes/lec2_jennrich.pdf#page=2). Contract the last index against $(1,d,d^2,d^3,d^4)$ for $d=2,3$, obtaining $P,R$. With first and second factor matrices $X,Y$, these matrices have the form $X D_2 Y^\mathsf T$, $X D_3 Y^\mathsf T$ with diagonal $D_d$. When both factor matrices have full column rank, $D_2$ is invertible and the diagonal ratios are distinct, the map $Pu\mapsto Ru$ on the image of $P$ has the first factors for eigenlines. In this example the three ratios are $85/19,111/26,93/22$. The checker selects three independent rows and columns, identifies the three eigenlines in the ten possible factors, and inverts that basis on each slice. The resulting three rank-one matrices give the other two factors and weights. It regenerates all entries in the original coordinates.

**Why even two unrestricted complete intersections cannot suffice.** Split the middle pairing by the three pair degrees $d_i$ on one side. Only $0\le d_i\le4$, $\sum d_i=6$ can contribute. On the other side the degrees must be $4-d_i$. Each block has rank at most

$$
\min\left(\prod_i(d_i+1),\ \prod_i(5-d_i),\
3\prod_i\min(d_i+1,5-d_i)\right)
$$

by the tensor product structure of each of the three terms. The sum is 297. The same blocks computed from the input moments modulo 97, sending $\zeta$ to 36, have total rank 297. A nonzero minor after this reduction is nonzero in characteristic zero, so the exact rank is 297. Two projective complete intersections of any degrees give rank at most $2\cdot141=282$ by [the individual ranks](three-summands.md#1-a-pairing-bound-that-permits-cancellations). The displayed decomposition has minimum length three. Uniqueness among arbitrary complete intersections is not asserted.

The argument uses separation into three pairs. On the coefficient-ten Dwork fourfold the additional product of all six variables destroys this particular splitting of the polynomial. Its moment problem remains different.

## 4. Which outside results transfer?

* [Movasati and Sertöz, Proposition 2.5 and Corollary 2.6](https://w3.impa.br/~hossein/myarticles/2020MovasatiSertoz.pdf#page=6) and [Villaflor Loyola, Theorem 1.1](https://arxiv.org/pdf/1812.03964#page=2) give the period-ideal and residue inputs for complete intersections. [Kloosterman's published work on linear combinations](https://link.springer.com/article/10.1007/s12215-025-01307-4) motivates checking the pairing kernel when classes are added. We use a dimension inequality for fixed coefficients in [the companion calculation](three-summands.md). No genericity of the weights is assumed.
* [Zheng, Theorem C and Example 1.1](https://hexagonmath.org/pdf/2612.04681v1#page=3) claims a result for products at very general Dwork parameters. The separate algebraic determinant tensor is on the fifth power of every smooth sextic. Neither selects a cycle for an individual vector at our specified $\psi=5/3$. The [version notice](https://hexagonmath.org/2612.04681v1) reports limited human verification.
* [Floccari and Fu](https://arxiv.org/abs/2612.14964) give a geometric approach for powers of generalized Kummer type varieties, referring also to Wen and Wen. Our smooth sextic fourfold has $h^{2,0}=0$ by weak Lefschetz and is outside that class. A transfer would need an algebraic correspondence carrying the desired class.
* [Goel, version 2](https://hexagonmath.org/2612.01812v2) claims the de Rham form of the absolute Hodge conjecture. Even if confirmed, stability of Hodge type under field automorphisms would leave the construction of algebraic representatives open. Neither this claim nor the Dwork preprint is used as a premise of the calculations here.

The [Clay Mathematics Institute](https://www.claymath.org/millennium/hodge-conjecture/) lists the general problem as unsolved. Our calculations start with specified functionals and special families of algebraic classes. They give no theorem that these families span the rational Hodge classes of an arbitrary smooth projective variety.

Run `python3 -B checks/nodal_sums.py` and `python3 -B checks/fermat_sum.py`. The checks concern exact arithmetic. The geometric inputs and the scope of the inverse arguments require separate mathematical review.
