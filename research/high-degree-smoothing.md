# One smooth representative at every sufficiently large ambient coefficient

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** [Arithmetic checks](../checks/smoothing_twists.py) · [Application to the sextic](invariant-lattice.md) · [Earlier simultaneous construction](../papers/simultaneous.pdf)

## 1. Statement and scope

Let $X$ be a smooth connected projective complex variety of dimension $2p$, $p\ge2$, and write $h=c_1(\mathcal O_X(1))$ for a very ample class. Let $z\in\mathrm{CH}^p(X)$ have integral coefficients, allowing signs. Put $q=(p-1)!$.

**Proposed lemma.** For every sufficiently large integer $n$ there is a smooth irreducible closed $p$-fold $Y_n\subset X$ with
$$
[Y_n]=qz+n h^p \quad\text{in }\mathrm{CH}^p(X).
$$

For a fourfold $q=1$. The starting cycle may have several components, arbitrary singularities and negative coefficients. The threshold depends on the input. The quantifier on $n$ concerns **every** large integer, including when $q>1$.

The smoothing method uses classical Chern class and rank-locus arguments. See [Kleiman, *Geometry on Grassmannians and applications to splitting bundles and smoothing cycles*](https://www.numdam.org/item/PMIHES_1969__36__281_0/), [*Smoothing surfaces on fourfolds*, introduction](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/smoothing-surfaces-on-fourfolds/71AD4FADE0EE92EDE18D4768FACAE54F) and, for the range below middle dimension, [Kollár and Voisin](https://arxiv.org/abs/2311.04714). The point of the calculation here is how to choose twists for the entire tail of ambient coefficients. No priority claim is intended.

## 2. A bundle with adjustable top class

Write $z=\sum n_i[Z_i]$ and put $V=(-1)^{p-1}\sum n_i[\mathcal O_{Z_i}]$ in $K_0(X)$. Smoothness and projectivity give finite locally free resolutions, so $V=[U_+]-[U_-]$ for two fixed bundles of the same rank $r_0$. We use the leading Chern class formula for the support filtration, [Fulton, *Intersection Theory*, Example 15.3.6](https://doi.org/10.1007/978-1-4612-1700-8) (see also [the filtration and sign on p. 3 here](https://www.math.uni-bielefeld.de/lag/man/440.pdf#page=3)). For a sheaf supported in codimension at least $p$ the smaller positive Chern classes vanish and the $p$-th is $(-1)^{p-1}q$ times its codimension-$p$ cycle. This formula is integral. Additivity in degree $p$ follows from the lower vanishings. Twisting the sheaf leaves the leading cycle unchanged. Hence for any $t$,
$$
c_j(V(t))=0\quad(0<j<p),\qquad c_p(V(t))=qz .
$$

We shall replace $V$ by $V_k$ corresponding to $z+k h^p$. It is important to control the ranks and degrees in a bundle presentation while $k$ varies. Set
$$
r=r_0+p\,2^{p-1},\qquad m=r+2p .
$$
Let $L$ be a large multiple of $2q$, put $t=L/2$ and let $W$ be the list of $m$ copies of $L$ and $p-1$ copies of $1$. Write $e_i$ for elementary symmetric functions and put
$$
C=e_p(W),\qquad D=e_{p-1}(W)=\sum_{j=0}^{p-1}\binom mj\binom{p-1}j L^j,\qquad
b=\lceil D^{1/p}\rceil .
$$
Then $\gcd(D,q)=1$ and $b=O(L^{1-1/p})$. In particular $t-pb$ tends to infinity.

For each $0\le k<D$, expand $k=\sum_{i=0}^{p-1} k_i b^i$ with $0\le k_i<b$. For digit $i$ take $p$ degrees $a_{i,j}$ given by $i$ copies of $b$, one copy of $k_i$ and $p-i-1$ copies of $1$. Add to $V$ the following $K$-class for that digit,
$$
(-1)^{p-1}\prod_{j=1}^p(1-[\mathcal O_X(-a_{i,j})]).
$$
For a positive digit the Koszul complex identifies the product with the structure sheaf of a general complete intersection of those degrees. Its class in codimension $p$ is $k_i b^i h^p$. A zero digit gives zero, and we keep the cancelling summands in its expansion. Thus $V_k=[F_+]-[F_-]$ with $F_\pm$ the corresponding $U_\pm$ plus $p\,2^{p-1}$ line bundles each, all added twists between $-pb$ and zero. The leading Chern class of $V_k(t)$ is $q(z+k h^p)$.

For large $L$, both $F_+(t)$ and $F_-^\vee(L-t)$ are globally generated, uniformly in $k$. A general map
$$
F_-(t)\longrightarrow \mathcal O_X(L)^m
$$
is a subbundle inclusion. Failure of full rank has expected codimension $m-r+1=2p+1$ and evaluation of the space of maps is surjective at every point. Denote the locally free cokernel by $B$. For any integer $R\ge1$ define the globally generated rank-$(m+p)$ bundle
$$
E=F_+(t)\oplus B\oplus\mathcal O_X(1)^{p-1}\oplus\mathcal O_X(R).
$$
By the exact sequence and the vanishings for $V_k(t)$,
$$
c_p(E)=qz+(qk+C+DR)h^p .
$$
Choose $L$ once, large enough also for §3. Given $n\ge C+q(D-1)+D$, take the unique $0\le k<D$ with $qk\equiv n-C\pmod D$, then $R=(n-C-qk)/D\ge1$. This proves the claimed coverage. Introducing the $p-1$ copies of $\mathcal O_X(1)$ makes the step $D$ coprime to the factorial.

## 3. Smoothness and irreducibility

Take $m+1$ general sections of $E$. Their dependence locus has expected codimension $p$ and the next rank drop has codimension $2(p+1)>2p$. Global generation gives transversality to the smooth rank strata by the evaluation map and generic smoothness. Thus the first locus is smooth if nonempty, of class $c_p(E)$ by the degeneracy locus formula. For all sufficiently large $n$ its intersection number with $h^p$ is positive, ensuring nonemptiness.

Consider also the zero locus of the universal linear combination of the sections on $X\times\mathbf P^m$. It projects isomorphically to the dependence locus because the kernel there is a line bundle, as can also be seen by solving at any nonzero maximal rank-$m$ minor. The section of $E\boxtimes\mathcal O(1)$ is regular by the dimension count.

We detail the uniform vanishing used for connectedness. For $1\le i\le m+p$ we have
$$
H^j(X,\bigwedge^i E^\vee)=0\qquad (j<2p)
$$
once $L$ is sufficiently large, for every allowed $k$ and $R$. Indeed $E^\vee$ is the kernel of the surjection
$$
P=F_+^\vee(-t)\oplus\mathcal O_X(-L)^m\oplus\mathcal O_X(-1)^{p-1}\oplus
\mathcal O_X(-R)\ \longrightarrow\ Q=F_-^\vee(-t)
$$
induced on the second summand by the subbundle inclusion. The exterior power has an exact resolution to the right by $\bigwedge^{i-a}P\otimes\operatorname{Sym}^a Q$, $0\le a\le i$, as seen by locally splitting the sequence. Each summand involving a factor from $F_\pm^\vee(-t)$ or $\mathcal O_X(-L)$ is a member of a fixed finite collection of bundles twisted down by at least $\min(t-pb,L)$. Use Serre duality and Serre vanishing. All other terms are strictly negative line bundles, so Kodaira vanishing and duality apply. The resolution is in nonnegative cohomological degrees, proving the displayed vanishing.

In the Koszul resolution on the product, the term of degree $-i$ is $\bigwedge^i E^\vee\boxtimes\mathcal O(-i)$. For $i>0$ its cohomology can occur only in degree $2p+m$ by Künneth. Since $i\le m+p$, these terms have total degree at least $p$. Hence $H^0(Y_n,\mathcal O_{Y_n})=\mathbf C$. A smooth connected variety is irreducible. This completes the argument.

## 4. What remains for Hodge classes

For a rational middle class $\alpha$, algebraicity over $\mathbf Q$ implies that some positive integer $a$ makes $a\alpha$ the class of an integral cycle. Applying the lemma gives one smooth representative of $qa\alpha+n h^p$ for each large $n$. Conversely even one such representative, for nonzero $a$, recovers $\alpha$ by subtraction and division. **Constructing the first algebraic class from Hodge data is the missing direction.** This reformulation supplies no uniform bound on $a$, the degrees of the input resolutions or the threshold on $n$.

The [finite checks](../checks/smoothing_twists.py) test the arithmetic for $2\le p\le7$, including zero digits, signed twists and the reconstruction of $n$. The proof above uses the degree bound on the digits for arbitrary $p$. The finite checks do not certify the geometry.
