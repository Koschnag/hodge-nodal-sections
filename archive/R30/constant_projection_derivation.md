# R30 independent theorem: no horizontal constant projection with Delta nonzero

## Statement

Use the original factorization system of R28, with `Q=x S^2+ST+y T^2+b Z^2`, and its definitions `A=a1^(-5)`, `B=a2^(-5)`, `p=eta/(a1^2 a2^2)`. Suppose `AB!=0` and `Delta=x^2 y^2-3xy+1!=0`. Then there is no solution component over a nonconstant eta-base whose projection `(x,y)` is constant. The conclusion includes a singular second reconstruction matrix. Smoothness is not needed for this particular exclusion.

This is a statement about the specified coefficient system and its eta relation, not about arbitrary conics or all algebraic cycles.

## Necessary equations and reduction

The self-contained verifier reconstructs the scaled binary solution `N=adj(M) RHS`, `a=16Delta+x N1`, `d=16Delta+y N4`, and the scaled matrix `L` directly from the coefficients of the original restricted quintic minus `Q` times its cubic quotient. Write `theta=det(L)` and `n_b,n_1,n_2,n_r` for its four column-replacement determinants. Every solution satisfies

    f=n_b n_1-5a n_r^2-5p Delta n_r theta=0,
    g=n_b n_2-5d theta^2-5p Delta n_r theta=0.

These are necessary even when `theta=0`: they follow by multiplying the two remaining equations by `theta^2`, using the adjugate relation. No division by theta is made.

For fixed `(x,y)` with Delta nonzero, the binary solution gives `A,B,c_i` uniquely as affine functions of p. If p were constant, `eta^5=p^5/(A^2 B^2)` would be constant. Consequently a horizontal component would require nonconstant p. Since a nonconstant function on a complex algebraic component is transcendental over C, both necessary polynomials must vanish identically in p. Write their coefficients as `f_j(x,y),g_j(x,y)`, j=0,...,5.

## Exact coefficient-identity locus

The following exact statements are checked from the independently reconstructed coefficients:

1. `g_j(x,y)=f_j(y,x)` for every j.
2. The six sums `f_j+g_j` and six divided differences `(f_j-g_j)/(x-y)` are symmetric polynomials. Write them in `u=x+y,v=xy`, removing only their nonzero scalar rational contents. Call these twelve polynomials `s_0,...,s_11`, in increasing j order, sum first and divided difference second.
3. There is an explicit polynomial ideal-membership identity

       (u^2-4v)^2 in (s_0,...,s_11) over Q[u,v].

   The artifact `membership_certificate.json` records a finite dependency graph expressing the left side as a polynomial combination of those twelve inputs. Every derived node is provided as an explicit polynomial combination of earlier nodes. The verifier checks each identity and the final combination by exact rational polynomial multiplication. No Groebner computation is used by the verifier.

4. On the diagonal, the separate explicit Bezout identity in `diagonal_certificate.json` is

       (x^2+x-1)^5 = sum_{j=0}^5 b_j(x) f_j(x,x).

   Conversely, each diagonal coefficient is divisible by `(x^2+x-1)^5`.

Suppose all original coefficients vanish at `(x,y)` with `x!=y`. Then all twelve symmetric inputs vanish at `(u,v)`. The certified identity forces `(u^2-4v)^2=(x-y)^4=0`, a contradiction. Thus every coefficient-identity point is on the diagonal. The diagonal Bezout identity then forces `x^2+x-1=0`. Conversely those two points annihilate every coefficient. Therefore the exact common zero set is

    x=y,  x^2+x-1=0.

At both points Delta vanishes, because

    Delta(x,x)=(x^2+x-1)(x^2-x-1).

There are no coefficient-identity points at Delta nonzero. This contradicts the necessary condition for a horizontal constant-projection component and proves the theorem.

## Proof artifacts and checks

The runnable verifier `constant_projection_verify.py` requires only Python, SymPy, and the two JSON identity certificates beside it. It imports no earlier-round scripts or pickles. It reconstructs the original equations, checks the scaled coefficient matrices, constructs the necessary quintic polynomials, reconstructs all twelve symmetric generators, verifies the complete ideal-membership dependency graph, and verifies the diagonal Bezout identity.

The certificate uses sparse rational polynomial terms encoded as `[u_power,v_power,hex_numerator,hex_denominator]`. This is exact integer encoding, not numerical approximation. A dependency graph avoids extremely large expanded cofactors while preserving an explicit polynomial-combination proof.

The discovery computation used exact Groebner reduction. Its output suggested the identity; the final certificate does not depend on trusting that output. During artifact generation, two serialization problems were corrected: the Python decimal-integer digit limit for expanded cofactors and a SymPy polynomial-ring pickle error. Neither changed the checked polynomial identities. The successful graph export uses plain JSON and verifies all identities independently on replay.

No formal proof-assistant verification, external expert review, or originality claim is made. The restriction to the displayed geometric ansatz and its parameter relation is essential.
