# Two explicit degree-84 surfaces on the Dwork sextic

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** [Direct intersection and lattice calculation](surface-pairings.md) · [Bundle and inverse test](surface-bundle.md) · [Conic identities](../checks/split_conic.py) · [Exact ideal calculations](../checks/split_surface.py)

## 1. Equations over the rationals

Write the six homogeneous coordinates as $(x,y,z,w,h,j)$ and set
$$
r=xy,\quad s=zw,\quad t=hj,\quad M=rst,\quad q=r+s+t,\qquad
F=x^6+y^6+z^6+w^6+h^6+j^6-10M .
$$
Let $X=V(F)\subset\mathbf P^5$, $Y=V(F,q)$. Use the six cubics
$$
a=x^3-y^3,\quad b=x^3+y^3,\quad
c=z^3-w^3,\quad d=z^3+w^3,\quad
e=h^3-j^3,\quad f=h^3+j^3 .
$$
We use three forms of degree fourteen.
$$
H=r^2t^2d^2-sa^2e^2,\qquad
G_\epsilon=(s-t)abce-\epsilon\,rdf(a^2-2M),\qquad \epsilon\in\{+1,-1\}.
$$
In the homogeneous polynomial ring define
$$
J=(q,F,H),\qquad
K_\epsilon=J:(G_{-\epsilon}),\qquad Z_\epsilon=\operatorname{Proj}(S/K_\epsilon).
$$
Here $J:(g)$ consists of the polynomials $B$ such that $Bg\in J$. In particular **$Z_-$ uses the colon by $G_+$**. The degree-fourteen form $H$ here is unrelated to the hyperplane square, denoted below by $\eta^2$.

**Proposed result.** The $Z_\epsilon$ are geometrically integral surfaces of degree 84. On $X$ their primitive components are negatives of one another. Each projects nontrivially onto the primitive line fixed by the product-one diagonal group. The [companion calculation](surface-pairings.md) gives
$$
D_5(Z_-)=216,\qquad D_5(Z_+)=-216,\qquad (P[Z_-])^2=456.
$$
The ideal and intersection calculation proves nonvanishing for the cycles independently of the irreducibility argument, the complex nodal period formula and the crystalline normalization of Supplement T. The equations give an explicit alternative to choosing a large divisor on the blowup. They make no minimal degree assertion.

## 2. How the conic appears

On $Y$ one has $r^3+s^3+t^3=3M$ and $a^2+c^2+e^2=4M$. Work first on $M\ne0$. Put
$$
u=\frac{a^2}{4M},\quad v=\frac{c^2}{4M},\quad w'=\frac{e^2}{4M},\qquad
A=-r^3/M,\quad B=-s^3/M,\quad C=-t^3/M .
$$
Thus $u+v+w'=1$, $A+B+C=-3$, $ABC=-1$. The three remaining squares divided by $4M$ are $u-A,v-B,w'-C$. In particular the product of the six linear factors is a square on this cover of the plane. To make the cover split over a curve, try to pair some of its branch factors. Imposing
$$
v-B=-4Buw'
$$
pairs three of them and makes the numerator for $v$ a square up to sign. This is precisely $H=0$ on the torus. Put $L=-1/(4B)$. Solving gives
$$
v=-\frac{(u-1/2)^2}{u+L},\qquad
w'=-\frac{L(u+B-1)}{u+L},\qquad
w'-C=-\frac{(L+C)(u-A)}{u+L}.
$$
For the last identity use $L(A+B+C-1)+AC=0$. Thus the remaining branch factors also pair. On the slice $s=1$, where $t=-1-r$, one has $4M(L+C)=t^2(1-t)^2$. Substitution gives
$$
(rt d)^2=(ae)^2,\qquad t^2(1-t)^2 c^2 b^2=(a^2-2M)^2 f^2 .
$$
Combining the two choices of sign and returning to homogeneous coordinates gives $G_+G_-=0$ on the conic pullback.

**Dependence on the coefficient.** For $\sum z_i^6=kM$, $k\ne6$, replace $4M$ in the normalization by $(k-6)M$ and multiply $A,B,C$ by $T=4/(k-6)$. On $s=1$ the root condition becomes
$$
L(A+B+C-1)+AC=\frac{M(T-1)(2T+1)^2}{4T}.
$$
The other root gives $k=-2$. In that case $4M(L+C)/T=4t^2(r^2+r+1)$ is nonsquare in $\mathbf C(r)$. Thus this same rational square argument singles out ten. This test concerns only the stated choice of conic and slice. Both identities are checked in [split_conic.py](../checks/split_conic.py).

## 3. Global cycle decomposition, including characteristic five

The [Singular calculation](../checks/split_surface.py) works separately over $\mathbf Q$ and $\mathbf F_5$, in the six-variable homogeneous ring. The results over both fields are
$$
G_+G_-\in J,\qquad
\dim S/J=3,\qquad \deg S/J=168,\qquad
\dim S/(J,G_+,G_-)=2,\qquad \deg S/K_\pm=84 .
$$
The dimensions are affine cone dimensions. In particular $J$ is a complete intersection, so all its associated primes have height three. No such prime contains both signs. At a generic point of its support exactly one sign is a unit, so the other vanishes in the localized quotient. The two colons pick out the two groups of components with their full generic multiplicities. Each $S/K_\epsilon$ embeds into $S/J$ up to a grading shift by multiplication by the opposite sign. Thus it has no embedded associated primes. Interchanging $z,w$ exchanges the two signs up to a common factor $-1$. The cycle decomposition on $X$ gives
$$
[Z_+]+[Z_-]=28\eta^2
$$
for the hyperplane class $\eta$. In particular the same equations work for every smooth $V(F+qD)$ with $D$ a quartic, since the ideals on replacing $F$ are literally unchanged. The diagonal projection calculation is specific to the symmetric member.

Specialization can be done without assuming that arbitrary ideal quotients commute with reduction. Over $\mathbf Z_{(5)}$ the complete intersection specializes to the displayed special complete intersection with multiplicities. Indeed the equations stay a regular sequence modulo five, so the total quotient has no five-torsion. Each generic sign cycle specializes effectively, supported on the corresponding sign because that equation vanishes on its closure. Their sum specializes to the total cycle. Since the two special signs have no common surface component, each specialization equals the cycle of its computed special colon. See [Fulton, *Intersection Theory*, §20.3](https://doi.org/10.1007/978-1-4612-1700-8) for specialization of cycles.

## 4. Geometric integrality in characteristic zero

Here are details to distinguish the two surfaces from smaller components of a split cycle. On the complement of the coordinate hyperplanes normalize $s=1$, so there are two choices of overall scale. Work over an algebraic closure of $\mathbf C(r)$ for the generic fiber, and use $u$ as the remaining transcendental coordinate. Generically set $rt d=\delta ae$ with $\delta=\pm1$. For a fixed sign $\epsilon$ the second equation becomes
$$
t(1-t)cb=\epsilon\delta f(a^2-2M).
$$
Thus after selecting $a,b,c,e$ one recovers $d,f$ uniquely on a dense open set. The four squares of $a,b,c,e$ are respectively
$$
4Mu,\quad 4M(u-A),\quad -4M\frac{(u-1/2)^2}{u+L},\quad
-4ML\frac{u+B-1}{u+L}.
$$
Their square classes are independent. First test the valuations at $0,A,1-B$ to remove the first, second and fourth entries, then use $-L$ for the third. The indicated places and $1/2$ are pairwise distinct for generic $r$. This gives a field of degree 16 with all four independent sign changes.

Next adjoin cube roots of $(a+b)/2,(c+d)/2,(e+f)/2$ to recover $x,z,h$, then use the pair products to recover $y,w,j$. We verify independence modulo cubes. At infinity in $u$ the quadratic extension obtained from the four square roots has ramification index two, since over the algebraically closed constant field every local unit is a square. The functions $a,b,c,d$ have simple poles and $e,f$ are units. In each pair the product of the half-sum and the half-difference in the order $(b+a,b-a)$, $(d+c,d-c)$, $(f+e,f-e)$ is respectively $r^3,1,t^3$. Hence the first two half-sums have valuations $\pm1$ and the third has valuation zero. Changing the signs of $b$ and $c$ independently realizes both changes of these valuation signs, since $d=\delta ae/(rt)$. A product that is a cube must therefore have the first two exponents divisible by three. At $u=-L$ the ramification index is again two, and $e,f$ have simple poles. The third exponent is divisible by three as well. This gives another field extension of degree 27 by the elementary [Kummer argument](https://stacks.math.columbia.edu/tag/09I6). More explicitly, adjoining earlier roots gives a basis of root monomials with distinct characters. If the next radicand were a cube there, its root would be a character eigenvector, contradicting the independence just proved.

These successive separable root equations describe the entire generic preimage for fixed $\epsilon,\delta$. The converse follows by reconstructing the pair coordinates and substituting the displayed identities. Overall multiplication of all six coordinates by $-1$ changes $\delta$ and preserves $\epsilon$, so the two normalized sheets for a fixed sign give a single generically reduced projective component.

Finally no surface component has escaped the open calculation. At fixed nonzero pair products on $s=1$ the map to $(u,v,w')$ is finite, by the monic equations for the six cubics and the individual coordinates. The conic is a nonzero equation on the plane for every such $r$, and for generic $r$ the coefficient and constant in the linear equation for $v$ have no common root in $u$. Hence no vertical surface occurs on the torus. On a coordinate hyperplane, say $x=0$, the equation $H=0$ forces $s=0$, $y=0$ or $e=0$. In the first case all products vanish and the sextic cuts curves on the resulting coordinate planes. In the second the quadric and sextic cut at most a curve in the remaining $\mathbf P^3$. In the third $e=0$ imposes one of three linear relations between $h,j$, the quadric still cuts, and the sextic is monic in $y$. For $h=0$ the same argument exchanges the outer pairs. For $z=0$, the equation is $r^2t^2 w^6=0$, already covered by the zero-product or zero-pair cases. The complementary coordinates in each pair give the identical dimension bounds. Together with unmixedness in §3 this proves the stated geometric integrality.

## 5. Scope

This supplies a specific surface by equations. It does not show that the surface is smooth, nor that an arbitrary rational Hodge class has such a presentation. [Zheng, Theorem 24.1](https://hexagonmath.org/pdf/2612.04681v1#page=48) addresses products at a common very general parameter. A prescribed coefficient such as ten needs its own argument. We make no priority claim.
