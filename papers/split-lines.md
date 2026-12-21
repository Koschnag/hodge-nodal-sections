# Supplement X. Limits of moving lines on 405 split planes

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** We find explicit curves in the special fiber of the closure of the moving lines in [R](horizontal.md). We compute their contributions to the intersection in [U](total-space.md). [Y](line-exclusion.md) shows that the other limiting curves cancel this contribution on each global component.

## 1. Which lines are relevant?

Use the one-parameter family of R with $u_*=3i$ and $X_{10}$ at $u=1$. Put $U_x=\sum_{j<k}x_j^3x_k^3$, $s_x=\sum x_j^3$, $p_x=x_0x_1x_2$, similarly in $y$, and $R(x)=s_x^2-12U_x$. At $u_*$ the equation is $R(x)+R(y)=0$. Write $\Pi_L$ for a graph plane $y=Lx$ of [S](split-transport.md).

Consider the relative scheme of lines, the vanishing of the seven coefficients of the binary sextic on the tautological two-space over $\operatorname{Gr}(2,6)$ times the base. Its **horizontal part** means the scheme-theoretic closure from the generic fiber. Locally at $u_*$ take saturation by the base parameter. A whole dual plane parametrizing lines in a special $\Pi_L$ is a vertical possibility. Its universal lines map into dimension two and by themselves contribute no threefold cycle.

**Proposition.** On the dual planes of the 405 graphs, the curve components of the horizontal limit are as follows. Multiplicities are at their generic points.

| Graphs | Number of planes | Curves on each dual plane | Multiplicity in the limit |
| --- | ---: | --- | --- |
| Monomial | 81 | One irreducible nonic | 2 |
| Other four orbits | 324 | Two distinct irreducible nonics | 1 each |

Each of the 729 curves is met generically by a unique reduced horizontal surface component of the line scheme. Several of the curves can belong to the same global component. In the first row the multiplicity two is a statement about its special fiber. The horizontal scheme is generically reduced there in the sense proved in §5.

## 2. A determinant in the dual plane

Write the line in $\Pi_L$ as $a x_0+b x_1+c x_2=0$. On $c=1$ use $x=(r,s,-ar-bs)$. Nearby lines have varying projection to the first block and six graph parameters giving three linear forms on the projected line. At the reference graph the linearization in these six variables has columns equal, up to invertible constant change of basis, to those of the matrix
$$
J_z=\big[\,r f_0,s f_0,r f_1,s f_1,r f_2,s f_2\,\big],
\qquad f_j=x_j^2\left(x_j^3-z\sum_{k\ne j}x_k^3\right),\quad z=5 .
$$
Columns are binary forms in the order $r^\ell s^{6-\ell}$ with $\ell=0,\ldots,6$. This follows from $(\nabla R)(Lx)=-L^{-t}(\nabla R)(x)$. The maximal minors have constant gcd on this chart, verified by [split_lines.py](../checks/split_lines.py). The same holds on the other charts by coordinate permutation. The rank drops only at a finite set.

At any point of rank six, six equations solve for the six graph variables by the implicit function theorem. The remaining equation is divisible by $u-u_*$ since the plane persists over the whole dual plane at $u_*$. After division its value at $u_*$ is a unit times the augmented determinant
$$
D(H)=\det[J_5\mid H|_{\ell}],\qquad
H=6i(U_x+U_y)|_{\Pi_L}+18p_x p_y|_{\Pi_L}.
$$
Indeed $H$ is the restricted parameter derivative. The remaining equation is a Schur complement. Wherever this determinant is a nonzero germ, the divided equation is already saturated since its reduction is a nonzero divisor in the regular local ring of the dual plane. Thus the determinant gives the actual special divisor of the horizontal part, with multiplicities. This argument also follows in completed local rings. Individual rank-drop points cannot supply another curve.

Set $A=a^3,B=b^3,C=c^3$, $S=A+B+C$, $T=AB+AC+BC$, $P=abc$ and
$$
N=ST-9P^3,\qquad E=P(S^2-3T).
$$
Two homogeneous forms of degree nine occur. The exact determinant identities on $c=1$ are
$$
D(p_x^2)=-900N^2,\quad D(s_x p_x)=-5400 EN,\quad D(s_x^2)=-32400 E^2.
$$
They give homogeneous divisors in the other charts by symmetry. Thus for $H=\alpha s_x^2+\beta s_xp_x+\gamma p_x^2$ the equation is proportional to
$$
\gamma N^2+6\beta EN+36\alpha E^2. \tag{1}
$$
This avoids any assumption that a whole plane deforms. For example $H=-18i p_x^2$ for $L=iI$. No infinitesimal motion of that plane can cancel this term since every monomial of a linear multiple of a partial of $R$ has some exponent at least three. Restriction to a line changes the obstruction.

## 3. Evaluating the five seeds

On a graph, $U_x+U_y=(s_x^2+s_y^2)/12$. For each of the five explicit matrices of S, $s_y,p_y$ are linear forms in $s_x,p_x$, checked by substitution. Thus
$$
H=\tfrac i2(s_x^2+s_y^2)+18p_x p_y .
$$
For $iI$ and its cyclic row permutations, (1) is a nonzero multiple of $N^2$. For the other four matrices the polynomial
$$
\gamma L^2-6\beta L+36\alpha
$$
has degree two, distinct roots and gcd one with $L(L^3-1)(L^3+8)$. The checker performs these tests in $\mathbf Q(i,\sqrt3)$. Therefore (1) factors into the two distinct nonics $N+\lambda E$ with these roots $\lambda$. The diagonal translations from S transport the calculation by linear changes of coordinates on the dual planes. We use coordinates of the seed after undoing such translations.

## 4. Irreducibility

Here are details over $\mathbf C$. On the torus set $P=1$ locally by rescaling. With $A,B,C$ distinct, $S,T$ are local coordinates since $ABC=1$ and the elementary symmetric map has nonzero Vandermonde determinant. The equation becomes
$$
ST-9+\lambda(S^2-3T)=0 .
$$
A singular point here would require $S=3\lambda$ and $\lambda^3=1$. On a diagonal of two equal cubes one may put $a=b=1,c=t$ after cube-root changes, which can multiply $\lambda$ by a cube root. The restriction is $(t^3-1)^2(2+\lambda t)$. At exactly two equal cubes a simple zero of the restriction excludes singularity. At all three equal cubes the first derivatives vanish and the quadratic part is nondegenerate for $\lambda^3\ne-8$. Indeed at $(1,1,1)$ it is permutation invariant on the two-dimensional tangent quotient, hence a multiple of the nondegenerate invariant form. The restriction just computed detects its nonzero coefficient. The nine equal-cube points are ordinary nodes.

On a coordinate line the restriction is $AB(A+B)$ in the remaining cubes, so the nonvertex zeros are smooth. At a vertex the first nonzero part for $\lambda\ne0$ is a nonzero multiple of the product of the two affine coordinates. Thus for the nonzero parameters of §3 there are exactly twelve nodes and no other singularities. The curve is reduced since its singular set is finite. A component of degree $k\le4$ meets its complement in $k(9-k)$ points counted with multiplicity. These must be distinct transverse nodes. For $k=2,3,4$ the number exceeds twelve. A line would have to contain eight nodes, whereas it contains at most three points of the $3\times3$ equal-cube grid and at most two vertices. This proves irreducibility.

For $N$ itself first use the plane cubic $ST-9ABC=0$ in $(A,B,C)$. The same torus and diagonal calculation gives just the node at $(1,1,1)$. The three vertices are smooth on the cubic, by its nonzero linear terms. A reducible cubic could not have just this ordinary node by Bézout. On its normalization the functions $A/C,B/C$ are independent modulo cubes, by the simple zeros at $(0,1,-1)$ and $(1,0,-1)$ respectively where the other function is a unit. Adjoining their cube roots has degree nine. Hence the pullback on the torus is irreducible and generically reduced. There are no coordinate components. This proves the assertion for $N$.

Each simple nonic in §3 therefore belongs generically to one smooth horizontal surface by §2. Two distinct planes contain at most one common projective line, so the counted nonics on distinct dual planes are distinct curves in the Grassmannian.

## 5. The double nonic has one horizontal component over its generic point

Use $x=X+iY$, $y=iX+Y$ for the monomial seed and project a line to the $X$ coordinates. This is an invertible change, with $Y=0$ on the plane. Write
$$
z=(1-u^2)/2,\qquad \epsilon=(u^3+9u)/12,\qquad
R_z(X)=\sum X_j^6-2z U_X .
$$
At $u_*$, $\epsilon$ is a local parameter and $z=5+2i\epsilon+O(\epsilon^2)$. The defining equation divided by $12i$ is
$$
\frac{R_z(X+iY)-R_z(X-iY)}{12i}+
\epsilon\prod_j(X_j^2+Y_j^2)=0 .
$$
After solving six equations $Y$ is divisible by $\epsilon$. Put $Y=\epsilon V$ with three binary linear forms $V$. After division by $\epsilon$ the terms through order two are
$$
J_z V+p_X^2+\epsilon^2\left(
-\frac{[t^3]R_5(X+tV)}6+
\sum_j (V_j X_{j-1} X_{j-2})^2\right).
$$
Here $J_z V$ uses the six coefficients of $V$ and indices in the sum are cyclic. The odd part in $Y$ gives the factor $-1/6$ in the cubic term.

On a neighborhood of the generic point of $N=0$ use the six rows with indices 1 through 6. Let $V_0$ solve those rows of $J_5 V_0=-p_X^2$. Let $D_3$ be the augmented determinant for $J_5$ with the parenthesized expression at $V_0$ as last column. Adding a multiple of the first six columns does not change it. Thus the divided scalar equation, up to a unit, is
$$
\det[J_z\mid p_X^2]+\epsilon^2 D_3+O(\epsilon^3).
$$
The exact first determinant is
$$
-(z+1)^2\big(-z N+(z-5)(z+1)P^3\big)
\big(-z N+(z-5)(4z-2)P^3\big).
$$
In the normal variables $(N,\epsilon)$ at the generic point the initial quadratic is
$$
-900\left(N-\frac{24i}{5}P^3\epsilon\right)^2+
\left(D_3-5184 P^6\right)\epsilon^2. \tag{2}
$$

To see that $D_3-5184P^6$ is not a square in $\mathbf C(N)$, it suffices to find a simple zero on the smooth part of the curve. Use the affine chart $c=1$ at $(a,b)=(42,72)$ modulo 197. Here the six-row minor is 139, both functions $N,D_3-5184P^6$ vanish, and their Jacobian modulo 197 is
$$
\begin{pmatrix}194&41\\138&55\end{pmatrix},
\qquad \det=87\bmod197 .
$$
These are evaluations of rational functions with unit denominators. The checker uses differences modulo $197^2$ with steps 197, which give the exact derivatives modulo 197. Multivariate Hensel lifting gives a characteristic-zero point with the same nonvanishings. The open set of this finite-type zero scheme over $\mathbf Q$ is consequently nonempty and has a complex point. Transversality gives a zero of order one there.

Thus (2) is irreducible over the function field of the nonic. In the regular local ring at its generic point, the associated graded ring of the hypersurface is the quotient by this initial form and is a domain. Hence the horizontal hypersurface is locally integral there. This proves the uniqueness and generic multiplicity assertion of §1, even though its special divisor is double. It makes no claim that the two local branches over an algebraic closure of the function field are individually defined over that field.

## 6. Positive contributions and their cancellation

The incidence of a degree-nine curve of lines in a plane pushes forward to nine times that plane. Through a general point the pencil of lines cuts the dual curve in degree nine. Thus the contribution from each selected plane, with the multiplicities of §1, is $18[\Pi_L]$ in the **sum** over the horizontal components carrying these curves.

Use $c_*=[\widetilde Z]-(405/6)h^2$ of S. Smooth proper specialization of the graph sum and each plane identifies their characteristic-zero intersection numbers with those in O. In the order of the five seeds, the pairings with $[\widetilde Z]$ are $81,135,135,108,108$. The two cyclic variants also give 81. After subtracting the ambient part the three values are $27/2,135/2,81/2$, all positive. Altogether the listed nonics contribute
$$
18\langle c_*,[\widetilde Z]\rangle=18\cdot37179/2=334611.
$$

**This is a partial contribution.** For an irreducible horizontal surface component $D$ identified above, its universal line gives a threefold over the base. Its fiber over $u_*$ includes every limiting curve on $D$ with its multiplicity. Even when a limiting nonic is unique to one component, the component can carry other limiting curves. [Supplement Y, §4](line-exclusion.md) proves that each component has total pairing zero by specializing at the other fiber $u=1$. Summed over the distinct components carrying the listed nonics, the remaining contributions are exactly $-334611$.

Run `python3 -B checks/split_lines.py`. The [source](../checks/split_lines.py) computes the determinant identities, the five binary forms, the simple-zero test and the graph intersection weights. A separate [marked chart on the target](../archive/continuation/notes/Fano-Kreuzverhaeltnis-drei.md) is used in Y.
