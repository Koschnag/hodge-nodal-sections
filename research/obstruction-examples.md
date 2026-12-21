# The same Hodge row can hide different motion obstructions

**Research log · 21 December 2026 · AI-assisted, unrefereed.** [Reduced value spaces and formal lifts](reduced-obstruction.md) · [Exact checker](../checks/marked_obstruction.py)

The first example uses two different supports for a single nonzero primitive line on one smooth fourfold. The same equation on that fourfold gives two sets of sixteen marked points. Both sets have the same evaluation ranks. Only one can follow a specified first-order deformation. The second example gives a positive first-order criterion at a configuration of $439$ nodes.

## 1. Two surfaces in one quadric fibration

Use coordinates $[u:v]$ on $\mathbf P^1$ and $[a:b:c:d]$ on $\mathbf P^3$. Define

$$
A=ab-b^2+c^2+2d^2,\quad B=c^2+d^2,\quad C=ac+c^2+d^2+bd,\qquad
F=u^2 A+uv B+v^2 C .
$$

Write $Y=V(F)$, $E_0$ for the smooth projective curve $y^2=x^3-x$ with origin at infinity, $X=Y\times E_0$ and $L=\mathcal O_Y(1,3)\boxtimes\mathcal O_{E_0}(4[0])$. Take $P_j=[1:j:0:0]$ for $j=0,1$ and $S_j=\mathbf P^1\times\{P_j\}\times E_0$.

The determinant of the Hessian of $F$ in $(a,b,c,d)$ is binary of degree eight. At $v=1$ it has degree eight and discriminant $-2316568528093184$. Each singular quadric fiber has corank one and its vertex is smooth in the total space, since the nonzero derivative of the determinant pairs the matrix derivative nontrivially with the kernel direction. Thus $X$ is smooth.

On the chart $a=1$, the functions $A,C,d$ are local coordinates in the second factor at both points and $dB$ vanishes there. The normal map to the equation is $(u^2,v^2,0)$ in these coordinates. On either surface the normal bundle in $X$ is $\mathcal O(-2,0)\oplus\mathcal O$ with the first summand mapped to $(v^2,-u^2,0)$ and the second to the $d$ direction. On $S_j$ we write the elliptic degree using the origin.

Both supports have the same cohomology class. For $\eta,\theta$ the two hyperplane classes and $e$ the elliptic point class, weak Lefschetz and duality on $Y$ give

$$
[S_j]=(\theta^2-\eta\theta)/2 .
$$

Indeed this pairs to $1,0$ with $\eta,\theta$ on the threefold, since $\int_Y\eta\theta^2=\int_Y\theta^3=2$. Its primitive projection for $\eta+3\theta+4e$ is nonzero. The class is independent of the three products of the polarization with $\eta,\theta,e$, as verified in the basis $\eta\theta,\theta^2,\eta e,\theta e$. These span the relevant product sector, and $H^2(X)$ is spanned by the three divisor classes since $H^1(Y)=0$.

This example has nonzero infinitesimal test space. The Euler characteristic of $Y$ is $(2-8)4+8\cdot3=0$ by the eight singular fibers, since a smooth quadric surface has Euler characteristic four and a quadric cone has three. Thus $b_3(Y)=6$. Adjunction gives $K_Y=\mathcal O_Y(0,-2)$, so $h^{3,0}(Y)=0$ and $h^{2,1}(Y)=3$. Hence $h^{3,1}(X)=3$. All of it is primitive because $h^{2,0}(X)=0$.

### Checking the twists used by the first-jet quotient

Here $K_X L$ and $K_X L^2$ have projective bidegrees $(1,1)$ and $(2,4)$, with elliptic degrees four and eight. They have no higher cohomology by Kodaira vanishing, and $L$ is very ample with vanishing higher cohomology. The remaining vanishing in [the motion log](marked-motion.md) follows from that of $\Omega_X^3 L$ by the exterior filtration. As $\Omega_X^3=K_X T_X$, it suffices to check $T_Y(1,1)$. The ambient tangent bundle restricted and twisted by $(1,1)$ is acyclic in positive degrees by the Euler and hypersurface sequences. Its normal map on sections surjects onto $H^0(\mathcal O_Y(3,3))$. In fact the two first-factor partials of $F$ times forms of bidegree $(2,1)$ and the four other partials times forms of bidegree $(1,2)$ span the entire ambient degree-$(3,3)$ piece. The exact matrix has $80$ rows and $104$ columns and rank $80$. The normal sequence proves the assertion.

## 2. One equation and two circuits

Let $H=x^2-4$ and $K=x^2-9$ denote sections of the degree-four bundle on $E_0$. Use

$$
s=a\big((-v A-u C)H+a d(u-2v)K\big).
$$

It lies in $H^0(X,L)$ and vanishes on both supports. Elsewhere it may have additional singularities. For $t=u/v$ the two components of the normal derivative on each support are

$$
P=(t^3-1)H,\qquad Q=(t-2)K .
$$

The zero set consists of twelve points with $t^3=1,x^2=9$ and four with $t=2,x^2=4$, including both signs of $y$ in each case. There are no zeros at either infinity, as the two factors in each variable have disjoint homogeneous zero sets. All points are simple intersections of the derivatives, hence nodes. Write $Z_j$ for the set on $S_j$.

The restriction maps on $L$, $K_X L$, $K_X L^2$ are onto by using the powers of $a$ and the free factors. The bundle $N^\vee L|_{S_j}$ is $\mathcal O(3,4)\oplus\mathcal O(1,4)$, so the trace vanishings hold by Kodaira vanishing. The negative term $\det N\, L^{-1}|_{S_j}=\mathcal O(-3,-4)$ has vanishing $H^0,H^1$. Thus the trace and formal comparison apply separately to both supports. In particular the score lines coincide because both are integration over the same nontrivial projected class.

Evaluation of $K_X L^2$ has rank $15$ on each set, with every relation weight nonzero. The evaluations of $L$ and $K_X L$ in compatible frames have the same image of dimension seven. Thus the raw value cokernel has dimension nine but the space $D$ of the [reduced test](reduced-obstruction.md) has dimension $16-7-7=2$, in agreement with $h^1(N)=2$.

## 3. One motion is obstructed

Deform the threefold by replacing $B$ by $B+\tau a(a-b)$, keeping the elliptic curve fixed. The cohomology class $(\theta^2-\eta\theta)/2$ stays algebraic, and its primitive projection remains a Hodge class. In fact $S_1$ stays in the threefold product with its original equation $s$ through it. Its marked nodes lift uniquely near the original ones by simplicity of the normal zeros.

Near a point of $Z_j$ keep $A,d,t,x,y$ fixed in the local chart and use the hypersurface equation to solve for $C$. Its first derivative in $\tau$ is $-t(1-j)$ because the differential of $B$ at $P_j$ is zero. Thus the value variation of $s$ is

$$
b_j=(1-j)t^2H .
$$

For $j=0$ it cannot be interpolated by $H^0(L)$. Hold the elliptic point with $x^2=9$ fixed. The value is a nonzero constant times $t^2$ at the three cube roots of unity, whereas ordinary sections have degree at most one in $t$. No motion of the points corrects these values because the first jets vanish. Direct calculation gives ranks eight and seven on adjoining $b_0,b_1$ to the respective evaluation images. This distinguishes the two lifts with no reliance on a formal comparison theorem.

### The shorter functionals really miss it

Label the elliptic factor as above and let $W_0=\mathbf P^1\times\mathbf P^3\times E_0$. For a line bundle $L$ on the ambient product with the indicated restriction, write $\mathcal D(L)$ for first-order operators with scalar symbol. There is an exact sequence on $X$

$$
0\to\mathcal D_X(L)\otimes K_X\to
\mathcal D_{W_0}(L)|_X\otimes K_X\to
\mathcal O_Y(2,0)\boxtimes\mathcal O_{E_0}\to0 .
$$

The last map is the normal symbol. The middle term has no sections. For the scalar and elliptic parts this follows from $H^0(K_X)=0$. For the two projective tangent parts use the hypersurface sequence for $\mathcal O_Y(2,-2)$ and for the restriction of $\mathcal O_{\mathbf P^1}\boxtimes T_{\mathbf P^3}(-2)$, with the Euler sequence on $\mathbf P^3$. In the second restriction the kernel has first factor $\mathcal O(-2)$ and second factor $T_{\mathbf P^3}(-4)$ with no sections, so its first cohomology vanishes.

The connecting map therefore identifies the three binary quadrics with the full three-dimensional shorter input $H^1(\mathcal D_X(L)\otimes K_X)\simeq H^{3,1}_{\rm prim}(X)$. At a marked point the ambient derivative of $s$ is $-tH$ times that of $F$ in the chosen frames. Locally lift each normal symbol to an ambient operator and apply it to the displayed extension of $s$. Differences of these local results are the connecting cocycle evaluated on $j^1 s$. This is the one-step shorter sequence in Čech form. On the marked set the resulting representatives, up to a common sign and global ambiguity, are

$$
-tH,\quad -t^2H,\quad -t^3H .
$$

Modulo the complementary evaluation image the first and last vanish, since $t^3H=H$ on the grid. The middle term is nonzero by the interpolation calculation. Yet all three pair to zero with $b_0$ in the weighted pairing. For instance $t^4H^2=tH^2$ on the grid, a value of an adjoint section. For the other two this follows from $b_0\in W^\perp$. The checker verifies the pairings directly in the coordinate algebra. This gives a **nonzero** shorter image of dimension one whose annihilator contains the nonzero motion obstruction. It rules out a converse based solely on vanishing of the first-order period test for this chosen configuration.

### Ramification matters

The marked configuration at $S_0$ can still move after a ramified change of parameter. In $a=1$ solve $A=C=0$ near $P_0$ for $b,c$ in terms of $d$. Both have order at least two in $d$. Then $B+\tau(1-b)=0$ gives $\tau=-d^2$ times a unit. The resulting points in the second projective factor supply a family of supports after this base change. To lift the equation, subtract a section extending its restriction to each moving support, using $a^3$ times functions of the free factors. This correction vanishes at the central fiber. The marked points then lift. This distinction between an unramified first-order motion and a branched family is important in the variational problem.

## 4. A positive control with a perfect obstruction pairing

On the smooth sextic fourfold

$$
F=\sum_{i=0}^2 (y_i x_i^5+y_i^6)=0\quad\text{in }\mathbf P^5
$$

take the plane $S=\{y_0=y_1=y_2=0\}$, $L=\mathcal O_X(19)$ and $s=\sum y_i x_{i+1}^{18}$ with indices cyclic. The partial derivatives of $F$ cannot vanish at a projective point, as each pair would have to vanish. Here $K_X$ is trivial. The required twist vanishing for $T_X(19)$ follows from the Euler and normal sequences. The only possible positive cohomology obstruction is the degree-$25$ Jacobian quotient, zero since its socle degree is $24$. The other line-bundle vanishings follow by Kodaira. For the plane the normal sequence is

$$
0\longrightarrow N\longrightarrow\mathcal O(1)^3
\xrightarrow{(x_i^5)}\mathcal O(6)\longrightarrow0.
$$

Restriction of the required line bundles is onto. The negative term is $\det N\, L_S^{-1}=\mathcal O(-22)$, with $H^0,H^1$ zero. The trace vanishings follow by duality or the normal sequence. The two rows $(x_i^5)$ and $(x_{i+1}^{18})$ must be proportional at the normal zeros. No coordinate can vanish there. In $x_0=1$ the equations are $x_2^{18}=x_1^{23}$ and $x_1^{18}x_2^5=1$. The exponent matrix has absolute determinant $439$ and gives simple zeros

$$
(x_1,x_2)=(r^{18},r^{23}),\qquad r^{439}=1.
$$

Evaluation in degree $19$ has $210$ different characters. Degree $38$ has all characters except $373$, giving a single full-support relation with weights $r^{-373}$. Thus $\dim D=439-2\cdot210=19$.

For an arbitrary sextic perturbation $G$ of $F$ the value column is $-r^{324}G|_Z$, obtained by differentiating in $y_0$ with the other local coordinates fixed. Modulo ordinary degree-$19$ values, the surviving plane monomials of degree six are exactly those with each exponent at most four. Their nineteen characters are distinct. Hence the obstruction image is all of $D$. For two perturbations the weighted product retains precisely the coefficient of $x_0^4x_1^4x_2^4$ in their restricted product, up to common scaling. This follows by checking $648+18i+23j\equiv373\bmod 439$ for $i+j\le12$ with $i,j\ge0$. The only solution is $i=j=4$. Thus the pairing is a permutation matrix up to scale, pairing complementary monomials.

Here the first-order test does detect every obstruction. The line is supplied by the known plane and the conclusion is local at this equation. It gives no general method of finding an initial support.

Run `python3 -B checks/marked_obstruction.py`. The script checks the discriminant, the ambient Jacobian surjection, the support matrices, both value tests on the reduced coordinate algebra, and the character and pairing calculations. The theoretical interpretation requires separate review.
