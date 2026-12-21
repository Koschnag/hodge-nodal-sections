# Supplement AH. An invariant obstruction bound for all fourteen plane types

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** This closes the filtration search proposed in [AG](extension-bounds.md). The separate [nodal construction](nodal-quadric.pdf) on the target is independent of this calculation.

**Proposition.** Let $E$ be any nonzero bundle with a finite equivariant filtration by the factors $A_j(V)$ of AG, allowing all fourteen types and arbitrary complex stabilizer representations. Then
$$
\dim\operatorname{Ext}^2(E,E)^K>\frac{11}{4}\sum_{a=1}^{84}m_a^2
$$
where $m_a$ counts the irreducible orbit factors in the associated graded object. In particular none meets the dimension-two sufficient criterion of [AF](equivariant-bundle.md). This bound does not prohibit deformation with a larger obstruction space.

## 1. Stabilizer representations

The [checker](../checks/orbit_euler.py) uses the group action in AG and records a group element carrying the chosen representative of each type to each plane. The group law on monomial matrices is projective, normalized to make the nonzero entry in the first row one. For each of the fourteen stabilizers $H$ it verifies a split product $N\rtimes C_r$ where $N$ is elementary abelian of order nine and $r=2$ for the two monomial types or $4$ otherwise. It checks the complement order, the coset decomposition and that its involution acts by inversion. In particular every nontrivial character of $N$ has orbit of length $r$.

There are $r$ linear characters of the quotient. Induce one character from each nontrivial orbit in the dual of $N$. The characters with a given kernel line occur in inverse pairs, contributing two on the line and minus one elsewhere in $N$. Their induced character vanishes off $N$. This gives the other $8/r$ irreducibles, six in total per type. Orthogonality is checked with Gaussian integers.

Order the types as in AG and use the exact order of the characters in the script. Planes in a group orbit need consistent identifications of their representations. If $g$ carries the representative to $Q$, evaluate its character at $g^{-1}sg$ for an element $s$ fixing $Q$. This also works for the two monomial stabilizers, which do not project isomorphically to $D^+$.

## 2. First and second Ext matrices

Let $U_a$ range over the 84 irreducible orbit bundles. Compute the matrices
$$
(B_i)_{ab}=\dim\operatorname{Ext}^i(U_a,U_b)^K,\qquad i=1,2.
$$
For each ordered pair orbit and joint stabilizer $J$, add the average over $s\in J$ of $\overline{\chi_a(s)}\chi_b(s)$ times the appropriate local character, with the transports just described. The local identifications are those of AG, §2.

* At a transverse point only degree two contributes, by the determinant of the tangent action on the second plane.
* At a common line the normal sections in AG give degree one. Degree two vanishes since $H^1(\mathcal O_L(1))=0$ and the top sheaf Ext is $\det N_{P/X_*}|_L=\mathcal O_L(-3)$ by adjunction and the restricted Koszul complex.
* Disjoint pairs contribute zero. For an equal pair $P=\mathbf P(T)$ degree one vanishes. In degree two the local-to-global sequence gives $H^1(N_{P/X_*})$ since $H^2(\mathcal O_P)=H^0(\det N_{P/X_*})=0$. Its character is
$$
 \operatorname{tr}\operatorname{Sym}^6(T^\vee)
 -\operatorname{tr}\big(T^\vee\otimes(\mathbf C^6/T)\big)
$$
by the normal sequence and infinitesimal rigidity from AG. The action preserves the sextic equation with its scalar fixed. The two displayed representations are independent of changing our chosen lift by a diagonal cube-root scalar.

Use the same place over five as [AD](split-catalog.md). Each lift used in these character calculations has order dividing twelve. Indeed the projective elements have order dividing four or three, and cubing an element of projective order three gives the identity already on the six coordinates. In the latter case its permutation has two three-cycles or just one or none. With two cycles any common scalar from cubing has square one by the product condition and is a cube root. With a fixed coordinate it is one. The twelfth roots stay distinct, so integral eigenprojectors preserve their multiplicities. Compute traces by lifting the residue eigenvalues to powers of $z=i\omega$ in the basis $1,z,z^2,z^3$ with $z^4=z^2-1$. The local traces used in the program all turn out to be rational integers. The finite arithmetic uses integers, including in the character products.

## 3. Certificate valid at every multiplicity

Set $Q=B_2-B_1-B_1^t$. Inequality (1) of AG gives the lower bound $m^t Qm$ for the invariant second Ext dimension. The [integer certificate](../checks/orbit_minor.txt) is a symmetric $84\times84$ matrix $C$. Its two required properties are
$$
 C\text{ is positive definite},\qquad C_{ab}\le (48Q-132I)_{ab}\quad\text{for every }a,b.
$$
For discovery we alternated approximate projections onto positive matrices with an entrywise upper bound and rounded after scaling. The checker uses only fraction-free elimination on the supplied integer matrix, checking every division, every leading principal minor and every entrywise inequality against the recomputed $Q$. Since all multiplicities are nonnegative and some are positive,
$$
 48m^t Qm\ \ge\ 132m^tm+m^tCm\ >\ 132m^tm .
$$
This proves the bound, without a cutoff or a condition on the primitive character. Run `python3 -B checks/orbit_euler.py`. The test verifies the finite inputs and the matrix inequality. The Ext identifications and the filtration argument require mathematical review.
