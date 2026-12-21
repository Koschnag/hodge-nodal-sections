# Supplement AG. Obstructions for equivariant extensions of plane bundles

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** We test [AF](equivariant-bundle.md) on its connected example. There are genuine nonsplit equivariant extensions. We give a dimension bound that survives arbitrary choices of extension classes on the six specified orbits.

## 1. Scope and conclusions

Keep $X_*,K,B_P,c_*$ and the numbering of the fourteen signed types in AF. For a type $j$ choose one plane $P$ of that type. For a finite-dimensional complex representation $V$ of its stabilizer $K_P$ let
$$
A_j(V)=\operatorname{Ind}_{K_P}^K(B_P\otimes V).
$$
This is the direct sum over that orbit, with the plane bundles carrying their natural linearizations from evaluation. Each of the fourteen types is a single $K$-orbit. For a nonmonomial type the projection $K_P\to D^+$ is an isomorphism as checked below.

**Claim 1.** With the natural action, all equivariant extensions of one such orbit bundle by another split when both multiplicity spaces are trivial representations. More generally, an equivariant filtration with factors $A_j(V)$ for arbitrary one-dimensional $V$ cannot give (1) of AF, even using all fourteen types.

**Claim 2.** Allow arbitrary $V$, repetitions and any finite filtration by equivariant subbundles with these quotients. If only types $2,3,4,5,6,13$ occur and $\operatorname{ch}_2(E)^\circ$ is a nonzero multiple of $c_*$, then
$$
\dim\operatorname{Ext}^2(E,E)^K>2.
$$
This includes any common positive scaling of the connected input in AF, §7. We do not exclude bundles obtained by other operations, filtrations that are not equivariant, or deformation by a method that does not require the dimension in AF.

## 2. The local representations

For $r=1,2$ there are natural isomorphisms
$$
\operatorname{Ext}^r(B_P,B_Q)\simeq
\operatorname{Ext}^r(\mathcal I_P,\mathcal I_Q)\simeq
\operatorname{Ext}^r(\mathcal O_P,\mathcal O_Q).
$$
The argument of AF, §6 extends to $r=2$. In addition one uses $H^3(B_Q(1))=H^3(\mathcal I_Q)=0$, $\operatorname{Ext}^3(\mathcal I_P,\mathcal O(-1))=\operatorname{Ext}^3(\mathcal O_P,\mathcal O)=0$, by the same sequences and Serre duality. All identifications respect the joint stabilizer. The linear forms and the twisting line bundle in the evaluation sequence have cancelling scalar actions.

* For equal planes the degree-one group vanishes. It is $H^0(N_{P/X_*})$ since $H^1(\mathcal O_P)=0$. An infinitesimal motion of a graph $y=Lx$ has the form $L+\epsilon A$ and hence gives $\nabla R(Lx)\cdot Ax=0$. The three partials of the smooth ternary form are a regular sequence of quintics and have no linear syzygy.
* For disjoint planes both groups vanish. For a transverse intersection at a point $p$ only degree two contributes, with character $\det T_p Q$. This follows by the Koszul complex of the two equations of $P$ restricted to $Q$, using $N_{P/X_*,p}=T_p Q$.
* For a common line $L$ the degree-one group is $H^0(L,N_{L/Q})$. Indeed the restrictions of the two local equations of $P$ generate the Cartier ideal of $L$ on $Q$. Locally take them to $(z,0)$ where $z$ cuts out $L$. The degree-zero Hom sheaf vanishes. In degree one the kernel modulo image of the dual Koszul complex is the normal line of $L$ in $Q$ inside $N_{P/X_*}|_L$, by the differential of those equations. Hence the identification glues and is equivariant. For the two-space $S$ of the line inside the three-space $T$ of $Q$, the section space is $\operatorname{Hom}(S,T/S)$.

In the sum over ordered plane pairs, invariants are computed on one representative of each orbit by taking invariants under its stabilizer. The multiplicity coefficient for the pair is $V_P^\vee\otimes V_Q$. The same rule works for any two factors in a filtration. Finite group invariants over $\mathbf C$ are exact, so equivariant extensions are the invariant ordinary extensions. Equivalently the higher group cohomology in the Ext spectral sequence vanishes.

## 3. Finite orbit calculation and Claim 1

The [checker](../checks/extension_bounds.py) enumerates the $2916$ elements by an even block permutation and a product-one diagonal normalized at the first coordinate. For each of fourteen initial planes it checks the stabilizer order against the size of its type and takes orbits of that stabilizer on the other planes. This gives the following table for **ordered** pairs sharing a line. Absolute type means reduction of the index modulo seven.

| Absolute types | Stabilizer order | Pair orbits | Normal representation |
| --- | ---: | ---: | --- |
| Different | 6 | 60 | irreducible of dimension two |
| Equal | 6 | 4 | irreducible of dimension two |
| Equal | 4 | 12 | the two faithful characters of the cyclic group |
| Equal | 2 | 2 | two copies of the nontrivial character |

Here are details on verifying representations by reduction. Use the place of [AD](split-catalog.md), where the incidence dimensions and the distinction between planes are preserved. In the coordinates of the second graph, the action is a matrix $M$ obtained from the new first block, using the graph equation if the blocks are exchanged. If $n$ cuts out the common line, $nM=\lambda n$. The checker uses $M|_{\ker n}/\lambda$, dual to the action on the normal sections. Noncommuting matrices certify irreducibility over $\mathbf C$ since a reducible two-dimensional finite representation would be a sum of characters. An order-six group with such matrices is $S_3$. In the order-four rows two matrices square to $-I$ and have trace zero. In the order-two rows the nonidentity acts by $-I$. These character tests lift since a finite-order action of order prime to five has the same root-of-unity multiplicities at the chosen place, by the integral eigenprojectors. For a point orbit take a vector on the point with eigenvalue $\mu$. The test for triviality in degree two uses $\det(M)/\mu^3$.

There are therefore no invariant degree-one groups with trivial multiplicities. Twisting by characters can only give extensions within a single absolute type. Vanishing across distinct absolute types propagates along the filtration by the long exact sequences in either variable. Thus each filtered bundle splits equivariantly into blocks by absolute type.

The primitive Chern character of each block is a scalar times the corresponding nonzero vector in [AB, §4](split-minimum.md), by additivity and the full orbits. Each vector fails the first derivative test along the curve. Indeed the checker finds a common nonzero residue triple from AD, §6 within each signed type, and its orbit size is prime to five. Some block must have nonzero primitive character if their sum does. Its first-order obstruction along the curve is nonzero, and hence so is the diagonal obstruction on the direct sum. The two transverse obstructions of AF are independent of this one by the total character test there. This proves Claim 1.

## 4. Higher multiplicities do allow some extensions

For nonmonomial types all multiplicities can be viewed as representations of $D^+$ via the stabilizer projection. At every other plane the representation can be taken from this same global quotient of $K$. Write
$$
D^+=(C_3\times C_3)\rtimes C_4 .
$$
A block swap composed with a transposition generates the last factor. It acts on the two cyclic factors by exchanging them and inverting one, so its square acts by inversion. All involutions are conjugate. On the nontrivial characters of $C_3^2$ the orbits of $C_4$ have size four. Decomposing into weight spaces gives four one-dimensional irreducibles from the quotient and two four-dimensional irreducibles induced from nontrivial characters. Indeed a vector in any nontrivial weight space and its four cyclic translates span an invariant space of dimension four. Each four-dimensional irreducible restricts to the regular representation of any order-four subgroup, since that subgroup permutes the four distinct weights regularly. Its trace at any element of order three is at least $-2$, as the four eigenvalues occur in inverse pairs.

For instance take the line orbit of types $3,4$. Its stabilizer $S_3$ projects injectively into $D^+$. Pick a character of $C_3^2$ nontrivial on its order-three subgroup and induce to $D^+$. The resulting four-dimensional $V$ contains the standard representation on restriction to this $S_3$, since the order-three subgroup acts nontrivially. By §3 this gives a nonzero equivariant $\operatorname{Ext}^1$ from $A_3(V)$ to $A_4(\mathbf C)$. A nonzero class yields a nonsplit extension of vector bundles. The class and obstruction dimension of a proposed full construction still need to be tested.

## 5. A lower bound independent of the extension classes

Let $A$ be the sum of the filtration factors, and write $h^r(A)=\dim\operatorname{Ext}^r(A,A)^K$. Then
$$
h^2(E)\ \ge\ h^2(A)-2h^1(A). \tag{1}
$$
Indeed the invariant Euler characteristic is additive in both variables, and $h^0(E)\le h^0(A)$ by the two filtrations. Equivariant Serre duality gives $h^{4-r}=h^r$ since $K$ fixes the volume form by its determinant and equation. Substitute in the Euler characteristic and use $h^1(E)\ge0$.

Collect all multiplicities of type $j$ in a single representation $V_j$ of dimension $d_j$. The six vectors in AF, §7 force
$$
(d_2,d_3,d_4,d_5,d_6,d_{13})=(n,2n,n,n,m,m),\qquad n\ge1,\quad m\ge0
$$
by equating all five coordinates. For the lower bound in (1) count selected point orbits in degree two and **all** line orbits in degree one. The following orbit data for the six types are checked in both orders.

* Within each type there are no lines between distinct planes, and two point orbits of stabilizer order three and one of order two, all with trivial point character.
* For $(2,13),(3,4),(3,5),(4,6)$ there is one line orbit with stabilizer $S_3$ and a point orbit of stabilizer order four. For $(6,13)$ there is one line orbit of stabilizer order four. This exhausts line contacts among the six types.
* Each of $(2,6),(4,13)$ has two point orbits with stabilizers of order two.

**Within a type.** Write $d=d_j$, let $t$ be the trace on an involution, and let $a,b$ be the traces at generators of the two order-three point stabilizers. The three point contributions by averaging are
$$
\frac76d^2+\frac{t^2}2+\frac23(|a|^2+|b|^2).
$$
All order-three traces are real. At least $|t|$ dimensions are in characters, on which the traces at order three equal one. On the remaining four-dimensional irreducibles those traces are at least $-2$. Hence $a,b\ge(3|t|-d)/2$. The contribution is at least
$$
\frac76d^2+\frac{t^2}2+\frac13(3|t|-d)_+^2
\ \ge\ \frac{11}{10}d^2+t^2. \tag{2}
$$
Here $z_+=\max(z,0)$. For $3|t|\ge d$ the difference in the second inequality is $(5|t|-2d)^2/10$. For $3|t|\le d$ use $t^2\le d^2/9$.

**Types 6 and 13 together.** On the order-four line orbit the two normal characters have total trace $2,0,-2,0$ in cyclic order. Each ordered pair of types contributes $(m^2-t_6t_{13})/2$ to $h^1(A)$. With (2), the two same-type bounds and both line directions together give at least
$$
m^2/5+(t_6+t_{13})^2\ \ge\ m^2/5
$$
on the right of (1).

**Different absolute types.** Work one ordered pair at a time and divide its contribution by the product of the dimensions, omitting pairs of zero size. First take irreducible multiplicities. On any of the four $S_3$ edges, two characters have zero degree-one contribution. Otherwise the dimension of invariants in degree one is bounded by half the product of dimensions, since it is the multiplicity of the two-dimensional irreducible. The order-four point contributes one quarter of the product because one factor is regular there. The normalized contribution is thus at least $-3/4$, improved to zero for two characters. On $(2,6),(4,13)$ there is a lower bound of $1$ if either input is four-dimensional, since restriction to an involution then gives equal multiplicities of both signs in the coefficient space. For two characters use zero.

The four terms connecting $\{2,4\}$ with $\{6,13\}$ in that direction together have lower bound $-nm/2$. Indeed if both inputs on $6,13$ are four-dimensional, the two positive terms contribute at least $2$ in normalized units against at worst $-3/2$. If both are characters, each negative contribution requires a four-dimensional input on $2$ or $4$ and is covered by its positive term. If exactly one is four-dimensional, one positive term contributes at least $1$, against at worst $-3/2$. The same bound in the reverse direction gives $-nm$. All these estimates persist for arbitrary representations by averaging over independent choices of irreducibles at each type, with probabilities proportional to their dimensions including multiplicities. Each ordered cross term is bilinear.

**Total.** For types $2,3,4,5$ use the weaker $7d^2/6$ in each same-type bound. The two edges $(3,4),(3,5)$ cost at most $6n^2$ together in both directions. All omitted terms are nonnegative. Thus
$$
h^2(E)\ge (49/6-6)n^2+m^2/5-nm
=\frac{11}{12}n^2+\frac15(m-5n/2)^2.
$$
This exceeds two for $n\ge2$. For $n=1$ the four types $2,3,4,5$ have dimensions at most two and hence only character constituents. The cost $6n^2$ can be omitted, proving Claim 2 also in that case.

Run `python3 -B checks/extension_bounds.py`. This checks the finite representation inputs. The local Ext identifications, filtration bound and inequalities are arguments in prose. A larger collection of types, a different object or a method allowing a larger obstruction space would require its own analysis.
