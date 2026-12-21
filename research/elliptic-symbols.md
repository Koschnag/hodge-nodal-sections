# Two mixed directions on a product of four curves

**Research log · 21 December 2026 · AI-assisted, unrefereed.** [Exact checker](../checks/elliptic_rank.py) · [First-order test](marked-motion.md) · [Rank bounds](elliptic-plateaus.md) · [Earlier fourfold search](marked-search.md)

This is a test of the part of the Hodge space missed by the earlier finite cover. We use symmetries of a particular elliptic curve in designing the candidate point sets and equations. The search is restricted and uses the graph geometry. It does not infer a general support from Hodge data.

## 1. Four symbols and two inherited rows

Let $E$ be the smooth projective curve $y^2=x^3-x$ with origin at infinity, and take

$$
X_0=E\times E\times\mathbf P^1_z\times\mathbf P^1_t,\qquad
L=\mathcal O_E(4[0])\boxtimes\mathcal O_E(4[0])\boxtimes\mathcal O(2,2).
$$

Write the second elliptic coordinates as $(X,Y)$. Use the tangent fields

$$
D_1=2y\partial_x+(3x^2-1)\partial_y,\quad
D_2=2Y\partial_X+(3X^2-1)\partial_Y,\quad
D_3=\partial_z,\quad D_4=\partial_t.
$$

At a point with first jet zero let $J_{ij}=D_iD_j s$ in an affine frame. Use the four symbols

$$
\begin{aligned}
U_1&=J_{13}J_{24}-J_{14}J_{23},&
U_2&=J_{12}J_{34}-J_{14}J_{23},\\
V_1&=J_{11}J_{34}-J_{13}J_{14},&
V_2&=J_{22}J_{34}-J_{23}J_{24}.
\end{aligned}
$$

The elliptic fields and their dual differentials are globally defined and nowhere zero. We use the ordered volume frame dual to the four fields. In particular it identifies the repeated elliptic differential in each of the last two expressions with the product of the two elliptic differentials. Each rational factor occurs once. Tensoriality at a first-jet zero thus gives four global symbols with values in $K_{X_0} L^2$.

The primitive complex dimension is four. The rational Hodge rank is also four by [the product calculation](elliptic-plateaus.md), since the elliptic endomorphism algebra contains $\mathbf Q(i)$ via $(x,y)\mapsto(-x,iy)$. Its dimension is at most two because endomorphisms preserve the two complex Hodge lines. By contrast the mixed part is absent from the quotient example on four rational curves.

Lift the two configurations in [the earlier search, §1](marked-search.md) via $(x/2,X/2,z,t)$. Rescaling avoids the branches at $0,\pm1$ on the marked points, since the base coordinates are tenth roots of unity. Each lift is a circuit of $80$ points with evaluation rank $79$ by the deck-character calculation in §4 there. Normalize the relation using the base volume frame repeated on the four sheets. In the invariant elliptic frames this divides the weights by the product of the two derivatives of the covering coordinates. In $U_1,U_2$ those derivatives cancel. In $V_1,V_2$ their ratio changes sign under either deck involution, so the four values sum to zero. This gives inherited columns $(-640,-320,0,0)^{\mathsf T}$ and $(-320,-640,0,0)^{\mathsf T}$. The task is to recover both missing entries without changing $L$.

## 2. A two-level search

Write $A=x^4-3x^2$, $B=3x^2-1$ and $R=A^2-4B^2$. The expressions $A,B$ arise as second-factor derivatives along the diagonal of $yX^2-x^2Y$ and $Y-y$. For $d=1,-1$ take

$$
t^2=d,\quad A+2dB=0,\quad y^2=x^3-x,\quad z=0,\qquad
(X,Y)=(r_d^2 x,r_d y),\quad r_d\in\{1,-1,i,-i\}.
$$

There are $32$ distinct points. The factors of $R$ have simple disjoint roots away from the elliptic branches, as checked by $\gcd(R,R'(x)(x^3-x))=1$. The last coordinate choice is independently made on each of the two levels. This gives sixteen pairs.

For evaluation in $K_{X_0}L^2$, discard columns containing positive powers of $z$. The remaining $192$ monomials come from the two bases $1,x,\ldots,x^4,y,xy,x^2y$ and their second-factor analogues, times $1,t,t^2$. Use the reduced coordinate algebra at each level, with basis $t^a y^b x^c$ for $0\le a,b\le1$ and $0\le c<4$. The checker computes the following exact distribution over the Gaussian rationals.

| Choice | Pairs | Rank |
|---|---:|---:|
| $r_1\ne r_{-1}$ | 12 | 32 |
| $r_1=r_{-1}=r$ | 4 | 31 |

For equal choices the relation in the invariant volume frame is

$$
\ell=\frac{r}{4 t y R'(x)} .
$$

Indeed products on the graph reduce to $x^j$ with $j\le8$ and $yx^j$ with $j\le6$, times $1,t,t^2$. Summing over signs of $y,t$ with these weights leaves only $tyx^j$ with $j\le6$. The resulting sums are $r\sum_{R(x)=0}x^j/R'(x)=0$ by Lagrange interpolation in degree seven. All weights are nonzero. The checker also constructs this functional by lifting the two levels using the Chinese remainder theorem and checks that every evaluation column is annihilated.

## 3. Equations and Hessian scores

For each of the four common values $r$ set $a=X/r^2$ and $b=Y/r$. Use the equation

$$
s_r=y a^2-x^2 b+2t^2(b-y)
       +z\big(t^2(x^2 a^2-3x a)+2(3x a-1)\big).
$$

It has pole orders at most four on the two elliptic factors and separately degrees at most two in $z,t$, so defines a section of $L$. It contains the surface given by $a=x,b=y,z=0$. Along this surface the normal derivatives in the second elliptic direction after undoing the automorphism, and in the $z$ direction, are

$$
h=A+2t^2B,\qquad g=t^2A+2B.
$$

Since $A,B$ are a base-point-free pencil on $E$ as sections of $\mathcal O_E(8[0])$, their simultaneous equations $h=g=0$ force $t^4=1$. The assertion at infinity follows by homogenizing both equations in $t$, and at the elliptic origin $A$ is nonzero in the degree-eight frame. The common zeros are exactly the points in §2. With the dot denoting $D_1$ on the graph, at the marked points put

$$
J_*=\dot h\,g_t-\dot g\,h_t=4 t y R'(x).
$$

This follows from $\dot g=d\dot h$ and $g_t=-d h_t$ there. Direct differentiation gives

$$
\det(J_{ij})=(J_*/r)^2,\qquad
32r\,(U_1,U_2,V_1,V_2)=J_*\,(-16,-8,-24r,24/r).
$$

For example $J_{11}=-\dot h$, $J_{22}=\dot h/r^2$, $J_{12}=0$, $J_{14}=-h_t$, $J_{24}=h_t/r$, $J_{13}=\dot g/2$ and $J_{23}=\dot g/(2r)$. These formulas use antisymmetry of the first part of the equation and symmetry of the coefficient of $z$ in the untwisted coordinates. The checker differentiates the whole equation before restriction and verifies the identities at both levels by polynomial reduction.

The Hessian is invertible at every marked point. Weighting by $\ell=r/J_*$ and summing gives the column on the right. Using $r=1,i$ after the two inherited columns yields

$$
\begin{pmatrix}
-640&-320&-16&-16\\
-320&-640&-8&-8\\
0&0&-24&-24i\\
0&0&24&-24i
\end{pmatrix},
\qquad \det=353894400\,i .
$$

The weights annihilate the denominator of the first-jet quotient, so this is a basis test for both the symbols and the functionals. In particular $r_1=4$ in the exponent notation of the rank log. Here the subscript denotes the exponent, unrelated to the two choices of phase in §2. The imaginary determinant reflects the chosen complex frames and basis. It is not a discriminant of a rational intersection form.

## 4. Which motions fail?

Deform the equations of the two curves independently by adding $b_1,b_2$ to the right sides of their cubic equations. Use the same polynomial expression for $s_r$. At the nodes $y,Y$ are nonzero, so we may differentiate at fixed $x,X$. The two derivative columns are

$$
c_1=\frac{x^2-2d}{2y},\qquad c_2=-r^{-2}c_1 .
$$

Evaluation of $H^0(L)$ at this grid has rank $22$. Adjoining $c_1,c_2$ raises it to $23$. Thus the linearized value equations can be corrected by moving the section exactly when the parameter velocities satisfy $\dot b_2=r^2\dot b_1$. The Hessians then solve the point velocities. This does not impose persistence of the evaluation relation.

For an independent check, the $y$-odd, $t$-even part of an ordinary section restricted to either level is $y$ times a polynomial of degree at most two in $x$. Dividing $c_1$ by $y$ and reducing modulo $A+2dB$ gives $3x^3/4+5x/2$ for $d=1$ and $3x^3/4-13x/2$ for $d=-1$. The nonzero cubic term obstructs interpolation. The two selected configurations allow different tangent lines, whose intersection is zero. This is a concrete instance of the first-order obstruction, independent of the inequality for generic fibers.

## 5. Both obstructions on a single equation

One can realize the two mixed columns at the same time and still at exponent one. Write $W_r=s_r|_{z=0}$, $M_0=(x^2+X^2)/2$ and set

$$
G=t^2(x^2 X^2-3M_0)+2(3M_0-1),\qquad s=W_1+zG+z^2 W_i.
$$

At $z=0$ use the grid with $r=1$. At $z=\infty$ use the grid with $r=i$ and the local equation $W_i+z'G+(z')^2 W_1$ with $z'=1/z$. After either untwisting $M_0=(x^2+a^2)/2$ and $x^2X^2=x^2a^2$. The new coefficient is symmetric, with the same restriction and first derivatives on the corresponding graph as in §3. Only the second derivative in the local $z$ coordinate can change in the Hessian. Its cofactor is zero by the two-dimensional zero tangent block in adapted coordinates. None of the four symbols uses this entry. Choose the volume frames in the two charts separately and absorb the sign in the local relations.

The two marked sets are disjoint. Evaluation of $K_{X_0}L^2$ separates them by the degree-zero and degree-two coefficients in $z$, with the same property for $L$. Thus the union has evaluation rank $31+31=62$ on $64$ points. Each subset is a circuit. The union has two independent relations. The two relation columns are unchanged. The value evaluation for $L$ has rank $44$ and adding the two deformation columns gives rank $46$. No nonzero combination of the two indicated curve deformations can preserve all the marked singularities to first order, even after changing the equation. This calculation concerns the selected points and allows other singularities.

Run `python3 -B checks/elliptic_rank.py` and `python3 -B checks/marked_circuits.py` from the repository root. The first script checks the new configurations and combines them with the inherited scores checked by the second. It also checks the primitive square-free counts for $1\le p\le4$. The general family argument and its cohomological comparisons remain mathematical arguments for review.
