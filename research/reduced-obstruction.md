# The value obstruction after removing the ambiguity in the shorter sequence

**Research log · 21 December 2026 · AI-assisted, unrefereed.** [First-order formula](marked-motion.md) · [Two exact tests](obstruction-examples.md) · [Complete intersections from periods](period-square.md)

We give a criterion for when first-order period tests distinguish actual obstructions to moving a marked equation. We also compare the full formal deformation problems when the nodes come from a smooth support. These are local results at configurations already in hand.

## 1. The correct pair of quotient spaces

Retain the hypotheses and notation of [the motion calculation, §§1–2](marked-motion.md). In particular $X$ is smooth projective of dimension $2p$, $p\ge2$, $L$ is very ample with the indicated vanishings, $E=J^1 L\otimes L^{-1}$ and $T=j^1 s$. Put $P=K_X L^{p-1}$, so $PL=M$. Let $Z$ be distinct marked nodes of the equation with an evaluation relation $\ell$ on $M$ having full support. Minimality is unnecessary here. Denote the two spaces of values and their global images by

$$
A=H^0(L|_Z),\quad B=H^0(P|_Z),\qquad
U=\operatorname{im}H^0(L)\subset A,\quad W=\operatorname{im}H^0(P)\subset B .
$$

Pair $A$ and $B$ by $\sum_x\ell_x a(x)b(x)$. This is perfect because no weight vanishes. We have $U\perp W$ by multiplication. Thus there is a perfect pairing on

$$
D=W^\perp/U,\qquad D^\vee=U^\perp/W,\qquad
\dim D=|Z|-\dim U-\dim W .
$$

This corrects a possible ambiguity in using the earlier first-order formula. The last term $v_{p-1}$ of a chosen shorter sequence defines a functional on $A/U$. Its class as a functional on that **whole** cokernel can depend on the choice. The canonical functional is on $D$.

Indeed the shorter sequence starts from $v\in H^{p-1}(\bigwedge^{p+2}E)$ and solves $\bar\partial v_j=T\wedge v_{j-1}$. Its final term on $Z$ is determined modulo $W$ by the same descent as for the longer sequence. The formula with zero deformation and an arbitrary global section of $L$ puts its value vector in $U^\perp$. Write

$$
R(v)=[v_{p-1}|_Z]\in D^\vee.
$$

For a polarized deformation $\xi\in H^1(E^\vee)$ for which $s$ extends, choose $\bar\partial b=\langle\xi,T\rangle$. Its obstruction to moving the marked nodes is $o(\xi)=[b|_Z]\in A/U$. Take the zero initial shorter class represented by zero through index $p-2$ and an arbitrary holomorphic section of $P$ at index $p-1$. The first-order formula then shows that $b|_Z$ annihilates $W$. Therefore $o(\xi)$ lies in $D$, and

$$
\boxed{F([\iota_\xi v])=\langle o(\xi),R(v)\rangle.}
$$

For any chosen vector space of such deformations let $O=\operatorname{im}o\subset D$. The period test is sufficient for lifting the **marked section and points to first order** along that space precisely when

$$
O\cap(\operatorname{im}R)^\perp=0 .
$$

Equivalently the matrix of the displayed bilinear form has rank $\dim O$. The equivalence follows by factoring the matrix through the surjection onto $O$. In particular the period matrix has rank at most $|Z|-\dim U-\dim W$. The criterion concerns vanishing value and gradient. It does not impose persistence of the evaluation relation or require a simultaneous lift of any chosen support.

### A fourfold with trivial canonical bundle

When $p=2$ and $K_X\simeq\mathcal O_X$, fix a nowhere vanishing volume form. Now $P=L$ in that frame. The form on $D=U^\perp/U$ is nondegenerate symmetric and complex bilinear. The exterior identification $\bigwedge^4 E\simeq E^\vee\otimes K_X$ makes the shorter equation precisely the first-order extension equation, up to convention for sign. In particular if $H^1(L)=0$ and all polarized deformations are used, $R$ identifies with $o$. The infinitesimal period matrix for the row is a Gram matrix of the obstruction vectors, up to sign. It detects all obstructions if and only if their image has zero radical. A nonzero isotropic vector alone does not force degeneracy of the restriction. Surjectivity onto $D$ suffices for nondegeneracy.

## 2. Identification for marked points supplied by a smooth support

Suppose $S\subset X$ is smooth connected of dimension $p$, $s|_S=0$ and the normal derivative $\sigma\in H^0(N^\vee L_S)$ has simple zero set **exactly** $Z$, where $N=N_{S/X}$ and $L_S=L|_S$. Use the trace relation of [the motion log, §3](marked-motion.md). Assume its hypotheses, the surjectivity of restriction from $X$ to $S$ on $L$ and $P$, $H^1(S,L_S)=0$ and

$$
H^q(S,\textstyle\bigwedge^j N\otimes L_S^{1-j})=0
\qquad(2\le j\le p,\ 0\le q<p).
$$

All these conditions hold for sufficiently high powers for fixed $S$. The negative twists use Serre duality. There is a natural identification

$$
\boxed{D\simeq H^1(S,N).}
$$

The direct precursor is [Thomas, §5, equation (5.1)](https://arxiv.org/pdf/math/0212216#page=7). In particular the normal obstruction injection and the negative-twist Koszul argument there are prior work.

Let $\mathcal K$ be the kernel of $N\to\mathcal I_{Z/S} L_S$ given by $\sigma$. It has the resolution

$$
0\to\textstyle\bigwedge^p N L_S^{1-p}\to\cdots\to
\textstyle\bigwedge^2 N L_S^{-1}\to\mathcal K\to0 .
$$

The vanishings give $H^0(\mathcal K)=H^1(\mathcal K)=0$ by successive exact sequences. They also give an injection of $H^2(\mathcal K)$ into $H^p(\bigwedge^p N L_S^{1-p})$, with the identity in this step for $p=2$. Thus the sequence

$$
0\to H^1(N)\to H^1(\mathcal I_{Z/S}L_S)
  \to H^p(\det N\, L_S^{1-p})
$$

is exact through the middle. The middle term is $A/U$. The last arrow on values is the full Koszul boundary. Under Serre duality its dual is restriction of $H^0(K_S\det N^\vee L_S^{p-1})=H^0(P|_S)$ to $Z$ in the trace pairing. To see the weights, multiply the twisted Koszul complex by such a section and take the boundary to $H^p(K_S)$, the trace calculation of the motion log. Thus the kernel is $W^\perp/U$, as asserted.

For an ambient first-order deformation for which $s$ extends, the usual embedded obstruction of $S$ maps to $o(\xi)$ up to sign. Locally lift $S$ and restrict the lifted equation. The restriction errors at the nodes equal the variation of the equation there because its first jet is zero. On overlaps the differences of the errors are the differences of the local lifts contracted by $\sigma$. These cocycles compute the indicated map.

This makes the separation question concrete. The possible normal obstructions can have components invisible to the period pairing, in agreement with the role of semiregularity in the variational problem. See [Pridham](https://arxiv.org/abs/1208.3111) for the general obstruction theory. The argument here uses only the displayed complexes.

## 3. Formal comparison with the support

Fix the special fiber $(X,L,s,S)$ as above and label all the points of $Z$. Consider smooth deformations of $(X,L)$ over local Artinian complex algebras with residue field $\mathbf C$, with a section extending $s$. For each such prescribed deformation compare the following two sets of lifts, with the given special-fiber identifications.

* A smooth embedded deformation of $S$ on which the section vanishes.
* A list of lifts of the marked points on which both the value and the relative first derivatives of the section vanish.

Only labels at $Z$ are imposed. Additional singularities away from it are allowed. There is no condition on the evaluation rank over the Artinian base. We compare framed lifts over the same ambient data, without quotienting by automorphisms.

**Claim.** If $H^0(\mathcal K)=H^1(\mathcal K)=0$, these two functors of lifts are naturally isomorphic. In particular formal reversibility in this statement uses the special support. It does not find a first support for a prescribed class.

A lifted support gives the unique labelled lifts of the simple zeros of its normal derivative by the relative implicit function theorem. They are singular points of the lifted equation. An invertible Hessian gives uniqueness of a lift as a critical point in a fixed local frame once existence is known.

For the other direction induct through small extensions $A'\twoheadrightarrow A$ with kernel $J$ killed by the maximal ideal of $A'$. Assume the support is already lifted over $A$ and the given labelled nodes lift over $A'$. Locally choose smooth embedded lifts of the support by lifting its regular parameters. Their restriction errors for the section lie in $J\otimes L_S$. At a marked point compare the prescribed lift with a point of the local lifted support over its predecessor, which exists by smoothness. The two points differ by a displacement in $J$. Their section values agree to first order because the lifted gradient vanishes and $J^2=0$. Thus the error lies in $J\otimes\mathcal I_{Z/S}L_S$.

The surjection from $N$ to this ideal twist permits local corrections of the lifted support by normal sections, killing the error. Two corrected lifts differ on overlaps by a section of $J\otimes\mathcal K$. The differences form an additive cocycle since the extension is small. Its class vanishes by $H^1(\mathcal K)=0$, and the glued lift is unique by $H^0(\mathcal K)=0$. Its normal zeros coincide with the prescribed labels by uniqueness at an invertible Hessian. This proves the assertion by induction and uniqueness ensures compatibility with base change. Passing to compatible systems gives the formal statement.

If $H^1(\mathcal I_{S/X} L)=0$, any given embedded deformation of $S$ allows the equation through it to be lifted across small extensions as well, by the ideal sequence. Over a moving ambient variety the existence of some such marked equation therefore remembers the full embedded lifting problem at this seed. This also explains why a mere Hodge tangent calculation can miss obstructions.

## 4. Tests

The [examples](obstruction-examples.md) give two different outcomes. In one, even the same section at two sets with identical class lines and evaluation dimensions has different lifting behavior. In the other, the symmetric form on a nineteen-dimensional obstruction space is perfect. The examples distinguish local reversibility of the flag construction, first-order separation by periods, and the still open global problem of finding configurations for arbitrary rational Hodge classes.
