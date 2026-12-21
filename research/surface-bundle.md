# A rank-four bundle and a test for a nodal support

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** [Sign ideals](split-surface.md) · [Independent projection calculation](surface-pairings.md) · [Resolution check](../checks/split_surface.py) · [Cubic control](../checks/split_conic.py)

## 1. A bundle from the explicit equations

Let $Z=Z_-\subset X_{10}$ be the degree-84 surface and $\eta$ the hyperplane class. We construct a globally generated algebraic rank-four bundle $E$ with
$$
c_1(E)=830\eta,\qquad c_2(E)=[Z]+342541\eta^2,\qquad
\big(P c_2(E)\big)^2=456 .
$$
Here $P$ averages over the product-one diagonal group and removes the ambient part. The last equality uses the direct graph computation. The rank-four bundle depends on choices of general sections. We specify the construction by polynomial operations and degrees.

Use $S=\mathbf Q[x,y,z,w,h,j]$, $R=S/(F)$, and the ideal $K_-$ of [the equations](split-surface.md). The [checker](../checks/split_surface.py) computes the graded minimal resolution of $S/K_-$ over $S$ in characteristic zero. In the following table $d^{[a]}$ denotes $a$ copies of $S(-d)$.

| Homological degree | Shifts |
| ---: | --- |
| 0 | $0$ |
| 1 | $2,6,14^{[7]},15^{[11]},16^{[42]}$ |
| 2 | $8,16^{[28]},17^{[209]}$ |
| 3 | $17^{[6]},18^{[316]}$ |
| 4 | $18,19^{[167]}$ |
| 5 | $20^{[16]},21^{[7]}$ |

Choose $q,F$ as the first two generators, possible since $F$ is independent of the multiples of $q$. On passing to $R$ omit the row for $F$ and the degree-eight Koszul relation of $q,F$. Sheafifying on $X$ gives an exact sequence
$$
0\longrightarrow B\longrightarrow L_1\longrightarrow L_0\longrightarrow
\mathcal I_{Z/X}\longrightarrow0,
$$
where $L_0,L_1$ are sums of line bundles with negative twists of degrees in the lists
$$
D_0=(2,14^{[7]},15^{[11]},16^{[42]}),\qquad
D_1=(16^{[28]},17^{[209]}).
$$
Indeed any relation on the remaining generators modulo $F$ lifts to a relation over $S$ by adding a coefficient of $F$. The removed degree-eight relation projects to zero. This argument uses a presentation and does not assume that reducing the entire resolution is exact.

At every closed point of $Z$ its local ring has depth at least one by unmixedness. Hence its ideal in the regular local ring of $X$ has depth at least two and projective dimension at most two by [Auslander–Buchsbaum](https://stacks.math.columbia.edu/tag/090U). Away from $Z$ the ideal is locally free. Thus $B$ is a bundle everywhere. Its rank is $237-61+1=177$. In $K_0(X)$ its class is $[L_1]-[L_0]+[\mathcal O_X]-[\mathcal O_Z]$, giving
$$
c_1(B)=-3064\eta,\qquad
c_2(B)=[Z]+\tfrac12\left(3064^2+\sum_{a\in D_0}a^2-\sum_{b\in D_1}b^2\right)\eta^2
=[Z]+4667565\eta^2 .
$$
The sign follows from the leading term of the Chern character of $\mathcal O_Z$ in codimension two.

**Generation in twist 22.** Write $d_2$ for the second differential of the original polynomial resolution, into the free module on the generators. Lift any homogeneous relation among the projected columns to a vector $v$ over $S$, setting its degree-eight component to zero. All components of $d_2 v$ except the one for $F$ are multiples $F w_j$. Since this is a syzygy and $S$ is a domain,
$$
d_2v=\sum_j w_j(F e_j-f_j e_F)
$$
where $f_j$ are the retained generators. Choose a homogeneous preimage under $d_2$ of each Koszul vector on the right, of degree $6+\deg f_j\le22$. Subtract their combination from $v$. The remainder belongs to the image of the third differential, generated in degrees 17 and 18. Projecting back and reducing modulo $F$ proves that the kernel is generated in degrees at most 22. Thus $B(22)$ is globally generated. Twisting gives rank 177, first Chern class $830\eta$ and second Chern class $[Z]+342541\eta^2$.

Take 173 general sections of $B(22)$. The expected codimension of dependence is five, larger than the dimension of $X$. Surjective evaluation therefore makes their span a trivial subbundle. The quotient is the required rank-four $E$, with the same Chern classes. All choices can be made over $\mathbf Q$, since the nonempty open set of choices in affine space has rational points.

## 2. Two consequences

**An invariant bundle class.** For the twelve maps $g_{ab}$ of [the plane calculation, §3](surface-pairings.md#3-five-projected-planes-and-sixty-length-pairs), take the direct sum of $(g_{ab}^{-1})^*E$, then quotient by 44 general sections. The rank-four quotient has first Chern class $9960\eta$. Its second is $\sum (g_{ab})_*[Z]+49577892\eta^2$ by the sum formula. Twist by $-2490$ to obtain a bundle $E_0$ with
$$
c_1(E_0)=0,\qquad c_2(E_0)=2A+12377460\eta^2,\qquad A=6P[Z].
$$
The primitive component is exactly twice the integral invariant generator. Invariance of this class does not assert an equivariant structure on the bundle.

**A smooth surface with the original primitive component.** The rank-four $E(1)$ is ample and globally generated. The dependence locus of three general sections is smooth of codimension two, since the next rank stratum has codimension six. Its class is
$$
c_2(E(1))=[Z]+345037\eta^2 .
$$
Its degree is $2070306$, so it is nonempty. The relation line identifies the locus with the zero scheme of a section of $E(1)\boxtimes\mathcal O(1)$ on $X\times\mathbf P^2$. This bundle is ample since it is a quotient of a sum of the ample external product of the two hyperplane line bundles. The zero scheme is connected by the [ample bundle argument](../papers/simultaneous-equivalence.md#1-starting-with-an-arbitrary-algebraic-cycle). In this case the complement of the induced hyperplane in the projective bundle of line quotients is affine of complex dimension nine. It is an affine space bundle over the complement of the zero scheme, so that complement has zero homology above nine. Duality on the six-dimensional base gives vanishing of relative cohomology in degrees zero and one, proving connectedness. Smoothness then gives irreducibility. The degree is a sufficient value, with no optimality claim.

## 3. Starting with periods instead of an ideal

A separate inverse test clarifies which part of this approach can be used without knowing a surface in advance. It uses the proposed [nodal period formula](../papers/nodal-rank.md) and is independent of the explicit sign calculation.

Let $F,q$ define smooth hypersurfaces in $\mathbf P^5$ of degrees $d\ge3,e\ge1$ with $d>4e-6$, and suppose their threefold intersection $Y$ has only ordinary nodes $\Sigma$. Write $I_\Sigma$ for the reduced saturated point ideal, $J_F$ for the gradient ideal, and $l=3d-6$. Let $\phi$ be the degree-$l$ primitive residue functional of a rational Hodge class $\alpha$ on $X=V(F)$. Then
$$
\boxed{\alpha\text{ is in the primitive image of }Y
\quad\Longleftrightarrow\quad (I_\Sigma)_l\subseteq\ker\phi.}
$$
In particular testing $qS_{l-e}\subseteq\ker\phi$ alone is only a way to find candidates.

For the proof put $m=2d+e-6,\ n=d+2e-6$, and at the nodes write $dF_s=\lambda_s\,dq_s$. Both $m,n$ exceed $6(e-2)$, the socle degree for the Jacobian ring of $q$ when $e\ge2$. For a linear form its partials already generate the unit ideal. Consequently all degree-$m$ forms can be expressed as $\sum \partial_i q\,R_i$. The corresponding $\sum\partial_i F\,R_i$ have degree $l$. With $E_j$ denoting evaluation of degree-$j$ forms and $\Lambda=\mathrm{diag}(\lambda_s)$, we get
$$
\mathrm{ev}_\Sigma((J_F)_l)=\Lambda\operatorname{im}E_m,\qquad
\Lambda\operatorname{im}E_n\subseteq\operatorname{im}E_m .
$$
The second assertion uses the same replacement at degree $n$.

The nodal formula gives necessity. Conversely the inclusion in the box writes $\phi(P)=\sum_s b_s P(s)$. The period kills $(J_F)_l$, so $(\lambda_s b_s)_s$ annihilates both blocks $[E_m\mid\Lambda E_n]$. Thus the nodal formula produces a class with precisely these moments up to a common nonzero residue normalization. The primitive pairing identifies the complex span. Rationality of the image and of $\alpha$ gives membership over $\mathbf Q$. The blowup of the nodal threefold and Lefschetz $(1,1)$ give algebraicity there. In this application $\alpha$ is primitive, so its possible ambient correction is algebraic on the hypersurface as well.

**Projected targets.** For a rational projector induced by averaging projective symmetries and removing the ambient class, one can search for a complex functional $\psi$ killing $((J_F)+I_\Sigma)_l$ whose projected functional is $\phi$. Here the action on the moments includes the determinant from the residue volume. Such functionals killing the indicated sum are exactly the complexified primitive image just computed, by the same evaluation proof. The projected image is defined over $\mathbf Q$, so rational membership again follows. This permits testing an auxiliary equation even when it fails to annihilate the projected target itself. On the coefficient-ten example the full quadratic kernel is a line and the projected quadratic kernel vanishes, as [the earlier example](jet-tests.md#2-recovering-a-low-degree-supporting-equation-from-a-full-class) demonstrates.

## 4. A control on a different fourfold

On the Fermat cubic fourfold $\sum z_i^3=0$ take $q=\sum z_i$. The nodes of the section have three signs of each kind among six entries $\pm1$, modulo common sign. The gradient condition gives exactly these points. The restricted Hessian has only the radial direction in its kernel. The [exact check](../checks/split_conic.py) gives $\operatorname{rank}E_1=5$ and $\operatorname{rank}E_3=10$. Thus the primitive image has dimension five. In the Jacobian ring $\mathbf C[z_i]/(z_i^2)$, multiplication by $q$ from degree two to degree three has rank fifteen in a target of dimension twenty. The dual space of primitive moments annihilating $qS_2$ also has dimension five. In this example equality of dimensions makes the simple test sufficient.

For a general rational Hodge class the existence of an appropriate support or of a family of supports whose projected images contain the class remains open. The bundle construction above starts from the sign ideal. The nodal criterion tests an auxiliary equation and does not produce one in general.
