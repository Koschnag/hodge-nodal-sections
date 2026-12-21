# A degree-54 surface and the integral invariant class

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** [Exact computation](../checks/half_surface.py) · [Earlier degree-84 equations](split-surface.md) · [Plane pairings and saturation](surface-pairings.md) · [Pullbacks in degree $6m$](cover-defect.md)

## 1. Statement and equations

Use coordinates $(x,y,z,w,h,j)$ on $\mathbf P^5$, with
$$
r=xy,\quad s=zw,\quad t=hj,\quad M=rst,\quad q=r+s+t,\qquad
F=x^6+y^6+z^6+w^6+h^6+j^6-10M,
$$
$$
a=x^3-y^3,\quad b=x^3+y^3,\quad c=z^3-w^3,\quad d=z^3+w^3,\quad
e=h^3-j^3,\quad f=h^3+j^3 .
$$
Let $X=V(F)$, $Y=X\cap V(q)$, and write $\eta,H$ for their hyperplane classes. Write $i^2=-1$ and work over $\mathbf C$ unless otherwise specified.

**Proposed result.** The least degree of an effective Weil divisor on this particular $Y$ whose class lies outside $\mathbf ZH$ is **54**. Two geometrically integral examples are defined over $\mathbf Q(i)$. For a suitable sign, twelve translates on $X$ give the integral primitive invariant generator after subtracting the ambient term. This gives equations for the class whose earlier construction used integral topology and an ample twist. The degree bound concerns divisors on $Y$ only.

In $S=\mathbf Q(i)[x,y,z,w,h,j]$ take
$$
\begin{aligned}
 U&=s(sh^2+j^4), & V&=r(rh^2+j^4), & L&=bU-i dV,\\
 P(v)&=4hj^2 v^2+(7h^2j^3-h^5)v+j^4(h^3+j^3),\\
 A_\pm&=sP(s)a\ \pm\ i rP(r)c .
\end{aligned}
$$
Put
$$
 J=(q,F,L),\qquad K_\pm=J:(A_\mp),\qquad W_\pm=\operatorname{Proj}(S/K_\pm).
$$
Here $L$ has degree nine and $A_\pm$ degree twelve. The colon takes the **opposite** sign. We also use $W_\pm$ for the corresponding divisor cycles.

## 2. Finding the square and testing the coefficient

Allow the sextic coefficient to be $k$ and replace $j^4$ in $U,V$ by $Cj^4$. On the chart $j=1$ write $h=\xi$, $s=-r-\xi$, $K=k+6$. The identity $r^3+s^3+t^3=3M$ gives
$$
 b^2+d^2=D=Krs\xi-(\xi^3+1)^2 .
$$
Together with $L=0$ this gives, wherever $\Delta=U^2-V^2\ne0$,
$$
 a^2=r^2 N(r)/\Delta,\qquad c^2=-s^2 N(s)/\Delta,\qquad
 N(r)=-D(r\xi^2+C)^2-4r\Delta .
$$
In $N(s)$ interchange $r,s$ throughout, including the sign of $\Delta$. Making $N$ a polynomial square would split the two signs.

This test has just one solution over $\mathbf C$ in the stated two parameters. Write $N_j=[r^j]N$. The leading coefficient $N_4=\xi^2((K-16)\xi^3+16C)$ would have odd degree in $\xi$ unless $K=16$. The constant coefficient is $C^2(\xi^3+1)^2$, hence $N_1(-1)=4(C-1)(3C+1)$ must vanish. At $C=-1/3$ take constant term $C(\xi^3+1)$ of a putative root. Its linear coefficient is then $B=N_1/(2C(\xi^3+1))=7\xi^5-\xi^2$. But $(N_2-B^2)(-1)=-608/9$. This leaves $(k,C)=(10,1)$, where $N(r)=P(r)^2$ in the chart. These coefficient checks do not exclude other choices of $L$, other splitting methods or other supports. The next step checks the complete projective equations, including $\Delta=0$ and $j=0$.

## 3. Global decomposition and a nonzero test

The [checker](../checks/half_surface.py) calculates over $\mathbf Q(i)$ and over $\mathbf F_5$ at $i\mapsto2$. In each ring it finds
$$
 A_+A_-\in J,\qquad
 \dim S/J=3,\quad \deg S/J=108,\quad
 \dim S/(J,A_+,A_-)=2,\quad
 (\dim S/K_\pm,\deg S/K_\pm)=(3,54).
$$
The complete intersection is unmixed. Each colon quotient embeds, up to shift, into $S/J$ by multiplication. Thus it is unmixed and saturated. At each generic point of the complete intersection exactly one sign is a unit. The other vanishes in that local ring. This partitions the whole cycle with its multiplicities and gives
$$
 W_++W_-\sim 9H,\qquad [W_+]+[W_-]=18\eta^2\text{ on }X .
$$
Swapping $z,w$ fixes $L$ and exchanges the two ideals. Over the local ring of $\mathbf Z[i]$ at $(5,i-2)$ the complete intersection is flat because the reduced sequence remains regular. Specialize its decomposition. Each effective sign specializes inside its own sign equation, and there is no shared surface component. Hence each special colon has exactly the desired specialized cycle, by the argument of [the degree-84 calculation, §3](split-surface.md#3-global-cycle-decomposition-including-characteristic-five).

On the Fermat reduction the plane $(y,w,j)=2(x,z,h)$ meets the signs in dimension zero with respective lengths **11 and 7**. The plane is regularly embedded in the smooth fourfold. On each unmixed sign the first local parameter of this proper intersection is regular, so its Koszul intersection number is at most the length. The sum of both numbers is 18 by the total class. Thus both bounds are equalities, as in [the plane calculation, §3](surface-pairings.md#3-five-projected-planes-and-sixty-length-pairs).

Inverse cube-root scalings in each coordinate pair preserve both ideals. In the last pair $(h,j)\mapsto(\omega h,\omega^{-1}j)$ multiplies $U,V,P(r),P(s)$ by the common factor $\omega^2$. Thus the same numbers apply to the 27 planes making up $T=V(y^3-3x^3,w^3-3z^3,j^3-3h^3)$ over the algebraic closure of the residue field. With the specialization pairing of [the plane calculation, §§1–2](surface-pairings.md),
$$
 D_5(W_\pm)=2(W_\pm)_5\cdot T-9\deg W_\pm
 =2\cdot27\cdot(11\text{ or }7)-9\cdot54=\pm108 .
$$
As $2[T]-9\eta^2$ is primitive and invariant, both signs have nonzero primitive invariant projection. This part uses neither the class-group calculation below nor irreducibility.

## 4. The integral divisor class group

We recall the integral argument to control the index of the classes. The [node computation](../papers/nodal-quadric.pdf#page=2) gives 432 ordinary double points and no other singularities. The evaluation ranks in degrees eight and nine are 431 and 432, also checked by [nodal_rank.py](../checks/nodal_rank.py). The weighted degree-four block lies in the degree-eight block because the partials of $q$ span the linear forms. By the [nodal defect formula](../papers/nodal-rank.md#2-algebraicity-and-the-dimension-of-the-relations), $b_4(Y)=2$.

Let $\widetilde Y$ be the blowup of the nodes with exceptional quadrics $E_p$. The exponential sequence identifies $\operatorname{Pic}(\widetilde Y)$ with $H^2(\widetilde Y,\mathbf Z)$ by the [vanishing calculation](../papers/nodal-rank.md#2-algebraicity-and-the-dimension-of-the-relations). By Poincaré duality this is $H_4(\widetilde Y,\mathbf Z)$. Modding out by the exceptional surfaces gives $\mathrm{Cl}(Y)$ on the divisor side since $Y$ is normal. On the homology side it gives $H_4(Y,\mathbf Z)$ by the exact sequence of the pair, as $H_3(E_p,\mathbf Z)=0$. These identifications respect cycle classes.

Let $\Delta_p$ be the difference of the two bidegrees of the restriction of a lift to $E_p$, ordering its rulings arbitrarily. This is well defined since $\mathcal O(E_p)|_{E_p}=\mathcal O(-1,-1)$. The common kernel is precisely $\mathbf ZH$. Indeed equal bidegrees can be removed by exceptional twists. A class trivial on all $E_p$ comes from $H^2(Y,\mathbf Z)$ by the pair sequence and collapse. This group is generated by the hyperplane. To see the integral statement, replace the local cones by Milnor fibers of a smoothing. Both pieces have zero first and second homology and the links are $S^2\times S^3$. Mayer–Vietoris identifies the first and second homology with those of the smooth complete intersection, compatibly with $H$. Apply integral weak Lefschetz and universal coefficients, as in [the link argument](invariant-lattice.md).

At the real point $p=[\sqrt2:\sqrt2:1:-1:1:-1]$, take a local projective slice $t=-1$ and write $r=2+v$, $s=-1-v$, $h=1+u$, $j=-1/h$. On $V(q)$ the four functions $a,d,v,u$ are local coordinates, using $b(p)=4\sqrt2$ and $c(p)=2$. On this quadric $F=a^2+d^2+e^2-4s^3-4M$. The initial forms at $p$ are
$$
 N=a^2+d^2+8v^2+36u^2,\quad
 L_1=4\sqrt2(v+6u)-6i d,\quad
 (A_\pm)_1=-12a\pm4i(8v-6u).
$$
On $L_1=0$ one has $144N=(A_+)_1(A_-)_1$. Thus the strict transform of $L$ meets the exceptional quadric in two distinct lines with multiplicity one. On the strict transform of each sign its own linear form must vanish on the exceptional locus. The two forms select different lines, so precisely one line belongs to each sign. In particular $|\Delta_p(W_+)|=1$.

The group modulo $\mathbf ZH$ embeds in the direct sum of the ruling differences and has rank one. The unit value at this one node therefore proves
$$
 \mathrm{Cl}(Y)=\mathbf ZH\oplus\mathbf Z W_+ .
$$
There is a field obstruction on this support. The real quadric $N=0$ has no real points. Intersecting a real divisor of bidegree $(u',v')$ there with a real hyperplane gives a zero-cycle of even degree $u'+v'$, so $u'-v'$ is even as well. A real Weil divisor on $Y$ lifts by strict transform over $\mathbf R$. Consequently no real divisor on this $Y$ can have odd $W_+$ coefficient, even after an ambient twist. This does not obstruct algebraic cycles on $X$ over $\mathbf C$.

## 5. Relation to degree 84 and the exact invariant generator

Write $W=W_+$. For the [earlier degree-84 signs](split-surface.md), $D_5(Z_-)=216$ and $D_5(Z_+)=-216$. A relation in $\mathrm{Cl}(Y)$ pushes to a cohomology relation on $X$. For the cycles here, comparison at a common place above five and smooth proper base change transport this relation to the special fiber. Thus we may apply the detector to it. The detector kills the pushforward $2\eta^2$ of $H$, so the coefficients of $W$ in $Z_-,Z_+$ are respectively $2,-2$. Comparing degrees using $H^3=12$ gives
$$
 Z_-\sim 2W_+-2H,\qquad Z_+\sim 2W_--2H .
$$
In particular the degree-42 class $W-H$ is a half of $Z_-$ in the divisor class group. Section 6 shows why that half needs an ambient twist to become effective.

Let $\mathcal P$ denote averaging over the product-one diagonal sixth roots modulo scalars followed by projection away from $\eta^2$. The [direct computation for $Z_-$](surface-pairings.md#4-square-and-integral-lattice) gives $(\mathcal P[Z_-])^2=456$ and the saturated invariant Hodge lattice with primitive generator $A=6\mathcal P[Z_-]$. Hence $(\mathcal P[W])^2=114$. Let $g_{\alpha\beta}$ multiply $y,w,j$ by the powers $\alpha,\beta,-\alpha-\beta$ of a fixed primitive sixth root, $0\le\alpha<2$, $0\le\beta<6$. Then
$$
 \boxed{A=\sum_{\alpha,\beta}(g_{\alpha\beta})_*[W]-108\eta^2,\qquad A^2=16416.}
$$
Indeed $2[W]=[Z_-]+4\eta^2$ on $X$. Substitute in the earlier twelve-translate identity for $2A$ and cancel two in the torsion-free $H^4(X,\mathbf Z)$. This avoids any extra symmetry assumption on the new equations. The displayed representative has integral coefficients. For the ambient correction one can take 108 codimension-two linear sections. The invariant line and its integral algebraicity were already obtained by [a lift through the links](invariant-lattice.md). Here the representative uses only the displayed colon ideals, translates and an ambient correction.

## 6. Why degree 54 is minimal on this threefold

Over $\mathbf Q(i)$ the [minimal resolution calculation](../checks/half_surface.py) gives the following shifts for $S/K_+$. Superscripts in brackets give multiplicities. Swapping $z,w$ gives the same table for $S/K_-$.

| Homological degree | Shifts |
| ---: | --- |
| 0 | $0$ |
| 1 | $2,6,9^{[20]}$ |
| 2 | $8,10^{[30]},11^{[38]}$ |
| 3 | $11^{[12]},12^{[72]}$ |
| 4 | $12^{[2]},13^{[42]}$ |
| 5 | $14^{[8]}$ |

Take a general hyperplane section $B$ of $Y$, smooth and disjoint from the nodes. In the following intersection calculations restrict all divisors to $B$. We have $K_B=3H$ and $H^2=12$. If the Hilbert series of $S/K_+$ is $h(z)/(1-z)^3$, the table gives $h(1)=54$, $h'(1)=213$ by dividing the alternating numerator by $(1-z)^3$. A general linear form is regular by unmixedness. The resulting curve has Hilbert polynomial $54(l+1)-213$ in degree $l$, so $p_a=160$. On the smooth locus an unmixed codimension-one subscheme is a Cartier divisor, since locally the height-one primary components are principal in a regular local ring. Adjunction therefore gives
$$
 W^2=2\cdot160-2-3\cdot54=156,\qquad R=W-\tfrac92 H,\qquad
 R\cdot H=0,\quad R^2=-87 .
$$
By [geometric integrality of $Z_\pm$](split-surface.md#4-geometric-integrality-in-characteristic-zero) and Bertini, their general hyperplane curves are integral. Their classes on $B$ are $7H\pm2R$ and both have square $588-348=240$. They are nef, since intersections with other integral curves on a smooth surface are nonnegative.

Now take any effective Weil divisor $D\sim nW+uH$ on $Y$, $n\ne0$, and choose $B$ general also for $D$. With $d_D=54n+12u$ its degree, the two nef inequalities give
$$
 7d_D\ \ge\ 174|n| .
$$
For $|n|\ge3$ this forces $d_D\ge75$. For $|n|=2$ the degree is divisible by 12, hence at least 60. For $|n|=1$ interchange the signs if necessary, so $D\sim W+uH$. If $d_D<54$, then $u<0$ and
$$
 D+W_-\sim(9+u)H.
$$
This effective Cartier divisor would give a nonzero section on $Y$ of degree below nine vanishing on $W_-$. Indeed the inclusion of divisor cycles implies scheme-theoretic vanishing by unmixedness and the height-one local description. All sections of $\mathcal O_Y(l)$ lift from polynomials by the complete intersection sequence. The saturated ideal $K_-$ has only multiples of $q,F$ below degree nine, a contradiction.

Thus every effective divisor of degree 54 outside $\mathbf ZH$ has class $W_+$ or $W_-$. At least one of its prime components lies outside $\mathbf ZH$. That component exhausts its degree with multiplicity one. This proves geometric integrality for both colon schemes by unmixedness. In particular neither degree-42 half is effective. The bound does not require the general nodal period formula.

## 7. A rank-four bundle with primitive second Chern class exactly $A$

Apply the [presentation and generation argument](surface-bundle.md#1-a-bundle-from-the-explicit-equations) to the table in §6. On $X$ drop the row for $F$ and the Koszul column in degree eight. The remaining twist degrees are
$$
 D_0=(2,9^{[20]}),\qquad D_1=(10^{[30]},11^{[38]}).
$$
The second kernel of $\mathcal I_{W/X}$ is a bundle by the same depth argument. It has rank $68-21+1=48$, first Chern class $-536\eta$ and second Chern class $[W]+140661\eta^2$. Its generator degrees are bounded by $\max(12,9+6)=15$ using the third differential and the lifted Koszul vectors with $F$. Twist by 15 and quotient by 44 general trivial sections. Dependence has expected codimension five, so global generation gives a bundle $E$ of rank four with
$$
 c_1(E)=184\eta,\qquad c_2(E)=[W]+16581\eta^2 .
$$
Take the direct sum of the twelve $(g_{\alpha\beta}^{-1})^*E$, again quotient by 44 general trivial sections, and twist the rank-four quotient by $-552$. Before twisting the ambient coefficient of the second Chern class, apart from the sum of the translates, is $12\cdot16581+\binom{12}{2}184^2=2433468$. The resulting algebraic bundle $E_0$ satisfies
$$
 c_1(E_0)=0,\qquad c_2(E_0)=A+605352\eta^2.
$$
This construction starts with the explicit ideal and allows choices of sections over $\mathbf C$. There is no assertion of an equivariant structure or an algorithm for constructing a bundle from arbitrary Hodge data.

## 8. Verification

Run `python3 -B checks/half_surface.py` with SymPy and Singular. It checks the parameter test, local jets, ideal dimensions, degrees, signs, Betti numbers, plane lengths and numerical consequences. The [old sign checker](../checks/split_surface.py) supplies the independent graph and saturation arithmetic. The arguments about the class group, geometry of the degree-84 curves, specialization, effectivity and vector bundles require mathematical review.
