# Supplement H. From algebraic tensors on powers to a projector on the square

**Research draft · 21 December 2026 · AI-assisted, unrefereed.** We continue [Supplement G](frobenius-obstruction.md) at the single parameter $t=5/3$. Our statements concern the projected classes of algebraic cycles. The question whether all Hodge tensors are algebraic remains open.

## 1. The target of the reduction

Retain $V=H^4_{\rm prim}(X,\mathbf Q)^G(2)$, its symmetric polarization $q$ and its algebraic projector $P$. For $m\ge1$ put

$$
\mathcal A_m=P^{\otimes m}\operatorname{cl}\big(\mathrm{CH}^{2m}(X^m)_{\mathbf Q}\big)\subset V^{\otimes m}.
$$

Permutations, products, rational linear combinations and contractions by $q$ preserve algebraicity. The inverse pairing is represented by the projector $P$ under the correspondence identification. All permutations here are of even-degree cohomology. Call a tensor **invariant** in this note if fixed by the full special orthogonal group $\mathrm{SO}(V,q)$.

**Theorem.** The following conditions are equivalent.

1. For some $m$ an element of $\mathcal A_m$ is not invariant.
2. There is a projected algebraic correspondence on $X^2$ acting nonscalarly on $V$.
3. The middle Hodge line in $V$ is rational and its orthogonal projector is algebraic on cohomology.

The implication from 1 to 2 has an explicit contraction formula. It does not use algebraicity of the volume. This gives a test for a new tensor from any power. It does not assert that the test is positive for any actual cycle.

## 2. Two Frobenius operators constrain the stabilizer

Fix $T\in\mathcal A_m$ and let $H\subset\mathrm{SO}(V,q)$ be its stabilizer, defined over $\mathbf Q$. We use the two fixed geometric Frobenius lifts of Supplement G in the twisted realization over $k=\mathbf Q_{41}$. By spread and comparison, a positive power of each fixes $T$. After a further positive power both belong to $H^\circ(k)$. This uses the finite component group and makes no openness or semisimplicity assumption on the full Galois representation.

**The first operator supplies a full torus.** At 17 the eigenvalues after twisting are $1,\lambda,\lambda^{-1},\mu,\mu^{-1}$. On the four nontrivial eigenvalues the local splitting group acts cyclically by a 4-cycle, by the irreducible separable quartic modulo 41. Inversion commutes with the cycle and has no fixed point on these four entries. It is the square of the cycle. Label the eigenvalues so a generator sends $\lambda\mapsto\mu\mapsto\lambda^{-1}$.

If $\lambda^a\mu^b$ is a root of unity for integers $a,b$, then $\mu^a\lambda^{-b}$ is also one. It follows that $\lambda^{a^2+b^2}$ is a root of unity. By the distinct valuations in Supplement G this forces $a=b=0$. Consequently the powers of any positive power of the 17-operator are Zariski dense in the two-dimensional diagonal torus with entries $1,x,x^{-1},y,y^{-1}$ in this eigenbasis. Indeed a Laurent polynomial vanishing on them would give a linear combination of geometric sequences with distinct bases, impossible by Vandermonde. Denote the torus by $D$. It lies in $H^\circ$.

**The connected stabilizer is larger than $D$.** Otherwise a positive power of the 31-operator commutes with the 17-operator. All eigenvalues of that power are simple. It has at least three individual eigenlines defined over $k$ since the original 31-operator has three linear factors there. Each would be a $k$-eigenline for the 17-operator, which has just one. This is impossible.

**The Lie algebra leaves only two possibilities.** Over an algebraic closure, write $V=L\oplus W$ for the 17-eigenline of eigenvalue 1 and its orthogonal four-space. Under $D$ the four weight lines of $W$ have weights $\pm e_1,\pm e_2$. Identify $\mathfrak{so}(V)$ with $\bigwedge^2V$ by the form. The zero weight space is $\operatorname{Lie}D$. The other weight spaces are one-dimensional and occur in two orbits of the local splitting group.

* $L\wedge W$ has the four weights $\pm e_1,\pm e_2$.
* The remaining four weights are $\pm e_1\pm e_2$ inside $\bigwedge^2W$.

Since $\operatorname{Lie}H$ is stable under $D$ and defined over $k$, it contains every weight space in any orbit it meets. It must meet at least one orbit by the strict dimension inequality above. If it contains $L\wedge W$, the brackets of $\ell\wedge u$ and $\ell\wedge v$ for $0\ne\ell\in L$ give $u\wedge v$ up to the nonzero factor $\pm q(\ell,\ell)$. In that case the Lie algebra is all of $\mathfrak{so}(V)$. Otherwise it equals $\mathfrak{so}(W)$.

In characteristic zero the corresponding connected stabilizers are $\mathrm{SO}(V)$ and the subgroup $\mathrm{SO}(W)$ fixing $L$ pointwise. Indeed the common fixed space in the second case is exactly $L$, and equality then follows by dimension. As the Lie algebra of the stabilizer was originally defined over $\mathbf Q$, its fixed space is a rational line in this case, obtained as a kernel before extending scalars. The Hodge circle lies in the connected stabilizer because $T$ has type $(0,0)$. Thus $L$ is the middle Hodge line. Its orthogonal complement $W$ is a rational Hodge substructure.

## 3. Extracting the rank-one projector by contractions

Suppose $T$ is not invariant. Form an algebraic map $\Phi_T:V\otimes V\to V^{\otimes m}$ by

$$
A_{u,v}(x)=q(v,x)u-q(u,x)v,\qquad
\Phi_T(u\otimes v)=\sum_{i=1}^{m}(A_{u,v})_iT,
$$

where the subscript means application in a single slot. The formula uses only $T$, pairings and permutations. Its transpose $\Phi_T^\dagger$ for the tensor pairings is algebraic by the same operations. Define

$$
R=\Phi_T^\dagger\Phi_T,\qquad A=\operatorname{Tr}_2 R\in\operatorname{End}(V).
$$

The partial trace is ordinary contraction of the second output against the second input. In particular $A$ is represented by an element of $\mathcal A_2$.

The kernel of $\Phi_T$ is precisely $\operatorname{Sym}^2V\oplus\bigwedge^2W$. This follows from §2 since on alternating tensors the map is the infinitesimal action on $T$ up to a nonzero factor. The image is a Hodge substructure, so the tensor polarization restricts nondegenerately. Consequently $R$ has the same kernel. The orthogonal complement of this kernel is the alternating copy of $L\otimes W$. It is irreducible under $\mathrm{SO}(W)$ as the standard four-dimensional representation. By equivariance and Schur's lemma $R$ is a nonzero scalar $\gamma$ times the orthogonal projector onto $L\wedge W$.

Let $E$ denote the orthogonal projector onto $L$ and put $F=I-E$. With $\tau$ the interchange of the two slots, the latter alternating projector is

$$
\tfrac12(I-\tau)(E\otimes F+F\otimes E).
$$

The two swapped terms have zero partial trace since $EF=FE=0$. Hence

$$
A=\tfrac{\gamma}{2}(4E+F),\qquad
\operatorname{tr}R=4\gamma,\qquad J(A)=9\gamma^2>0.
$$

This proves 1 implies 2. Supplement G proves 2 implies 3, including explicit recovery of $E$. The rank-one projector in 3 is itself a non-invariant element of $\mathcal A_2$, proving 1. The map is a quadratic construction in $T$. In the invariant case $\Phi_T=0$.

## 4. Conditional description in all powers

Only this section assumes a nonzero algebraic volume $\omega\in\bigwedge^5 V$, the preprint dependency in [Supplement C](invariant-test.md). Subject to this input, exactly one of the following descriptions holds for the entire collection $\mathcal A_m$. Generation allows tensor products, contractions, permutations and rational linear combinations.

| Case | Generators besides the pairing, its inverse and $\omega$ |
| --- | --- |
| All projected algebraic tensors are invariant | None |
| There is a non-invariant tensor and $\mathcal A_1=0$ | The algebraic line projector $E$ |
| $\mathcal A_1\ne0$ | A nonzero algebraic vector $v$ spanning the line |

**Proof.** In the first case use the first fundamental theorem for the special orthogonal group, for example [Lehrer–Zhang, Corollary 4.2](https://arxiv.org/pdf/1612.03998). In the remaining cases the line from §2 is the same for every non-invariant tensor because there is just one complex middle Hodge line. Every projected algebraic tensor is therefore fixed by $\mathrm{SO}(W)$. The theorem gives an algebraic projector $E$. Fix a nonzero rational generator $v$ of $L$, initially without assuming it algebraic.

Split slots by $E$ and $I-E$. The same invariant theory on $W$ spans the $W$-slots by pairings with at most one alternating volume, which may be taken to be the contraction of $\omega$ by $v$. The $L$-slots are spanned by tensor powers of $v$. These spanning statements descend to rational coefficients by scalar extension since all displayed tensors are rational. Each pair of occurrences of $v$ can be supplied by $v\otimes v$, given by applying $E$ in one slot of the inverse metric and multiplying by $q(v,v)$. Thus every spanning tensor is either algebraically generated by the pairing, $\omega$ and $E$, or of the form $D(v)$ where $D:V\to V^{\otimes m}$ is algebraically generated by those same inputs. A volume on $W$ counts as one occurrence of $v$ in this argument.

If $v$ is algebraic, $E$ is already generated by $v$ and the pairing. Otherwise $\mathcal A_1=0$. For any algebraic tensor $T$ we then have $D^\dagger T=0$, so $T$ is orthogonal to every $D(v)$. The same holds for any linear combination $T_0$ of the first group of spanning tensors, since those are algebraic. Express $T=T_0+\sum D_i(v)$. The difference $T-T_0$ is orthogonal to itself and of Hodge type $(0,0)$. The polarization is positive definite on real vectors of this type. Thus $T=T_0$. This proves the table.

## 5. What can and cannot be inferred

This gives a way to test an algebraic tensor on any power for information beyond the full orthogonal-volume invariants. The result is a projector when the test succeeds. The argument leaves open which row of the table applies to $X_{5/3}$. In particular no argument above transfers the Frobenius constraints to arbitrary rational Hodge tensors without proving their algebraicity.

[The finite linear algebra checks](../checks/tensor_reduction.py) cover the weight orbits, the short-weight brackets and the partial trace identity, with positive and negative controls. The geometric inputs and the stabilizer argument are in prose.

[Supplement I](odd-tensors.md) studies representatives over number fields. It gives an unconditional classification for cycles defined over $\mathbf Q$ and an odd-power criterion for an algebraic vector. The distinction between rational coefficients and field of definition is essential.
