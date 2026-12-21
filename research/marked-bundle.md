# An integral representative of the moving class and its deformation obstruction

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** [Exact checks](../checks/marked_bundle.py) · [Degree-54 ideals](half-surface.md) · [Derivative tests](moving-class.md) · [Curvature criterion](curvature-test.md)

## 1. Forty-five effective terms on the central fiber

Let $X=X_{10}$ be the coefficient-ten Dwork sextic, $\eta$ its hyperplane class, and $c$ the **full** transported primitive class at $u=1$ of [Supplement S](../papers/split-transport.md). Use $P_0$ for the product-one diagonal average on primitive cohomology. The full and projected norms are different, by S and [Supplement T](../papers/formal-lift.md).
$$
 c^2=45927-405^2/6=37179/2,\qquad (P_0c)^2=41553/8 .
$$
For a surface $W$ write $[W]^\circ=[W]-(\deg W/6)\eta^2$. Choose the sign of the [unaveraged nodal class](jet-tests.md#2-recovering-a-low-degree-supporting-equation-from-a-full-class) so that $\gamma=[Z_-]^\circ$. Indeed both are on the primitive image line of the defect-one section, and their projections have the same nonzero square 456. By the [divisor relations](half-surface.md#5-relation-to-degree-84-and-the-exact-invariant-generator),
$$
 [W_\pm]^\circ=\pm\gamma/2 .
$$
Use the 15 matchings and 12 phases of [the orbit calculation](sum-recovery.md#1-the-orbit-on-the-coefficient-ten-fourfold). Label the coordinates by $0,\ldots,5$, in triples $012$ and $345$. Order each matching $m$ by increasing first member, writing the smaller member first in each pair. The permutation $\sigma_m$ sends the original ordered list of three consecutive pairs to this list. Apply $\sigma_m$, then scale the second member of each new pair by the respective power of a primitive sixth root with exponents $g=(0,b,-b)$, $b=0,2,4$. Denote the composite by $f_{m,g}$. Set
$$
 a_m=\begin{cases}
 1 & \text{one edge between the triples},\\
 -1 & \text{three edges between the triples},
 \end{cases}
 \quad \epsilon_m=\operatorname{sgn}(\sigma_m)a_m,\qquad
 D=\sum_{m,g}(f_{m,g})_* W_{\epsilon_m}.
$$
Every term of $D$ is effective of degree 54. The sign of $\sigma_m$ compensates for the residue volume form. Define $\theta$ to be the class called $\eta$ in [the endpoint calculation](jet-tests.md#5-recovering-a-previously-transported-class-at-the-endpoint). In the normalized $\gamma$ coordinates its constant term is 1, each within-triple edge has coefficient 1, each between-triple edge has coefficient $-1/3$, and the 120 single-matching frequencies vanish. There $c=\pm(27/8)\theta$.

For $2[D]^\circ$ the even phase sum kills every single-matching frequency. Its constant coordinate is $3(9-6)=9$. Every within-triple edge occurs in three positive matchings, giving 9. Each other edge occurs in one positive and two negative matchings, giving $-3$. This proves
$$
 \deg D=2430,\qquad
 \boxed{\Delta=[D]-405\eta^2=(9/2)\theta=\pm(4/3)c .}
$$
In particular $\Delta^2=33048$ and $(P_0\Delta)^2=9234$. The checker compares all 1,751 bounded degree-twelve monomials with the independently specified marked table. The choice of common period orientation affects the displayed global sign only.

## 2. Minimal number with integral multiplicities in this orbit

Consider any integral combination of these half-classes, allowing **all twelve phases** on each of the 15 matchings and both signs. Count terms with absolute multiplicities. Suppose its primitive part is a nonzero multiple of $c$. Double the class to use $\gamma$ coordinates, absorb each orientation into the integer coefficient and let $n$ be the resulting constant coordinate. Its edge totals are $n$ and $-n/3$.

The eight frequencies unique to each matching vanish. Fourier inversion on its order-twelve phase group implies that the weights are constant on cosets of the order-three subgroup of even phases, as in [the packet calculation](sum-recovery.md#2-two-sharp-lengths-in-this-orbit). Within each coset all three edge signs agree from one element to the next. Hence every edge total is divisible by three, so $9\mid n$.

Apply the functional that takes the constant plus all six within-triple coordinates minus all nine between-triple coordinates. On one column it is 1 plus three signs with product $-1$, up to global orientation. Indeed a matching has an odd number of between-triple edges and the three phase signs multiply to 1. The absolute value on every column is therefore 2. On the desired vector it is $|n+6n+3n|=10|n|$ in absolute value. Thus at least $5|n|\ge45$ terms are necessary. Section 1 attains equality. The earlier minimum of 18 counts distinct translates with arbitrary rational weights. Neither result bounds the degree of arbitrary surfaces on $X$.

## 3. A rank-four candidate and a smooth representative

Take the 45 corresponding globally generated bundles $E_i$ of [the half-surface construction, §7](half-surface.md#7-a-rank-four-bundle-with-primitive-second-chern-class-exactly-a), transporting them with the surfaces $W_i$. Interchanging $z,w$ in the original coordinates exchanges the two signs. We have
$$
 c_1(E_i)=184\eta,\qquad c_2(E_i)=[W_i]+16581\eta^2 .
$$
Put $B=\bigoplus_i E_i$. Quotient by 176 general sections to get $E'$ of rank four. Global generation and expected dependence codimension five ensure independence everywhere. The Chern classes of $B$ and $E'$ agree. The sum formula gives
$$
 c_1(E')=8280\eta,\qquad c_2(E')=\Delta+34263990\eta^2 .
$$
For $E_0=E'(-2070)$ the result is
$$
 \det E_0\simeq\mathcal O_X,\qquad c_2(E_0)=\Delta+8554590\eta^2 .
$$
Here $\operatorname{Pic}(X)=\mathbf Z\eta$ by Lefschetz. The primitive part of $\operatorname{ch}_2(E_0)$ is $-\Delta$. We make no equivariance assumption about the choices of sections.

For $G=E'(1)$ take the dependence surface $S$ of three general sections. It has class
$$
 [S]=c_2(G)=\Delta+34288836\eta^2,\qquad \deg S=205733016 .
$$
Indeed rank at most one has expected codimension six and is absent. Transversality for general sections and the nonzero Porteous class give a smooth surface. The unique relation identifies it with the zero scheme of a section of the ample bundle $G\boxtimes\mathcal O(1)$ on $X\times\mathbf P^2$. The [connectedness argument](surface-bundle.md#2-two-consequences) gives irreducibility. This large degree is only an existence bound.

## 4. The quotient and the smooth surface are obstructed too

**Claim.** Over any nonzero tangent vector of the three-dimensional marked germ through $X$, none of $B,E',E_0,G$ lifts to a bundle on the corresponding first-order deformation. The surface $S$ has no embedded flat lift in that direction.

First, the obstruction to lifting $B$ is block diagonal, by functoriality of the Atiyah class for direct sums. A lift of any $E_i$ would force its second Chern character to pass the first-order Hodge test. Its primitive component is an individual nonzero half-translate, which fails in every such direction by [the three-row test](moving-class.md#2-first-derivatives-and-the-individual-classes). Hence $B$ cannot lift.

For the quotient step we need the vanishing
$$
 H^2(X,E'(\ell))=0\qquad\text{for all integers }\ell .
$$
Indeed the rank-48 bundle $B_i$ before twisting and quotienting in the construction of $E_i$ has a presentation
$$
 0\longrightarrow B_i\longrightarrow L_1\longrightarrow L_0
 \longrightarrow\mathcal I_{W_i/X}\longrightarrow0
$$
with $L_j$ sums of line bundles. The last map is surjective on sections in every twist. The ideal upstairs is saturated, the chosen forms generate it modulo the defining equation, and sections on $X$ in all degrees are restrictions of polynomials. Splitting at the first kernel and using the vanishing of intermediate cohomology of line bundles on $X$ gives $H^2(B_i(\ell))=0$. Quotients by the trivial subbundles preserve this vanishing since $H^3(\mathcal O_X(\ell))=0$. This gives the assertion for each $E_i$, for $B$ and then for $E'$.

Since $K_X\simeq\mathcal O_X$, Serre duality yields $\operatorname{Ext}^2(E',\mathcal O_X)=0$. If $E'$ lifted, the extension
$$
 0\longrightarrow\mathcal O_X^{176}\longrightarrow B\longrightarrow E'\longrightarrow0
$$
would lift too. In detail let $i:X\hookrightarrow\widetilde X$ denote the special fiber over the dual numbers. For a flat lift $\widetilde Q$ of $Q$,
$$
 \operatorname{Ext}^k_{\widetilde X}(\widetilde Q,i_*\mathcal O_X)
 \simeq\operatorname{Ext}^k_X(Q,\mathcal O_X)
$$
by derived adjunction and base flatness. Applying $\operatorname{Hom}(\widetilde Q,-)$ and its derived functors to the square-zero sequence of the structure sheaf gives surjectivity on extension classes when the degree-two group vanishes. The lifted middle term is flat with locally free special fiber, hence locally free. Apply this with $Q=E'$. The resulting lift of $B$ is impossible. Twisting by a relative hyperplane power is reversible, proving the bundle claims.

Finally the maximal minors yield
$$
 0\longrightarrow\mathcal O_X^3\longrightarrow G
 \longrightarrow\mathcal I_{S/X}\otimes\det G\longrightarrow0 .
$$
This is the codimension-two minors resolution, also seen locally by splitting off two independent sections. For the last term $Q$ we have $\operatorname{Ext}^2(Q,\mathcal O_X)=0$ by the long exact sequence, using $H^1(\mathcal O_X)=0$ and $H^2(G)=0$. A flat embedded deformation lifts its ideal and $\det G$ is a hyperplane power. The same extension argument would lift $G$, a contradiction. This first-order result leaves open ramified families with zero initial base derivative and other representatives of the class.

## 5. How far the candidate misses the curvature bound

Let $o$ be the obstruction map and $Q$ the nondegenerate Serre pairing of [the curvature calculation, §4](curvature-test.md#4-eight-invariant-dimensions-suffice-on-the-sextic). For $E_0$ on the full slice, $o^*Q$ has rank 423 and radical the three-dimensional marked tangent space. The kernel of $o$ lies in that radical, where §4 proves injectivity. Thus the image contains a nondegenerate 423-space and an orthogonal totally isotropic three-space. The latter requires an orthogonal complement of dimension at least six. Consequently
$$
 \dim\operatorname{Ext}^2(E_0,E_0)\ \ge\ 429 .
$$
For an equivariant example take $\bigoplus_{g\in K}g^*E_0$ with its natural permutation linearization. The primitive character scales by $|K|$ since $K$ fixes $c$. The identity block retains the obstruction on the marked tangent. Applying the same argument on the ten-dimensional fixed slice, with nondegenerate rank seven, gives **at least 13 invariant dimensions**. The corresponding sufficient bounds are 424 and 8. The nonlifting proof uses actual obstructions, independently of these bounds.

For a proposed extension $0\to P\to E\to Q'\to0$ of bundles, a useful preliminary test is $\operatorname{Ext}^1(P,Q')$. If it vanishes, a quotient of a lifted $E$ lifts by the relative Quot obstruction theory, so both endpoints would lift as well. A construction meant to mix obstructed constituents must allow this group to be nonzero. Its nonvanishing alone supplies no lift.

## 6. Reproduction

Run `python -B checks/marked_bundle.py`. This checks coefficients, all normalized moments, the dual bound on all 180 columns, the Chern arithmetic and finite-dimensional rank inputs. The ideal presentations, period normalization and earlier derivative calculations enter through the linked notes. The extension and deformation arguments are mathematical arguments, without a formal proof-assistant verification.
