# A rational differential form as the next construction target

**Research plan · 21 December 2026 · AI-assisted, unrefereed.** [Exact controls](../checks/rational_primitive.py) · [General divisor criterion](detection-in-families.md) · [Restrictions on the search](pencil-screen.md) · [Two local lifts](contact-orbits.md)

## 1. The target in any dimension

Let $X$ be smooth connected complex projective of dimension $n=2p$, polarized by a very ample line bundle. Let $\alpha$ be a nonzero primitive **rational** Hodge class of degree $n$. Choose a smooth affine open $U$ and a regular top form $\xi$ on it representing the restriction of $\alpha$ over $\mathbf C$. A known nonzero complex multiple is equally good. Such a form exists by [algebraic de Rham comparison](https://www.ihes.fr/~dustin/files/AlgebraicDeRham/Lec5.pdf) and acyclicity of coherent sheaves on $U$.

Seek a rational $(n-1)$-form $\beta$ on $X$ satisfying
$$
                         d\beta=\xi \quad\text{over }\mathbf C(X). \tag{1}
$$
This means a single identity at the generic point, with no bound specified in advance on the poles. Here rational form means meromorphic with algebraic coefficients in the function field. The Betti rationality of the input is a separate condition. Replacing $\xi$ by another representative changes it by an exact form on $U$.

**Why it suffices.** The equation holds on a nonempty Zariski open. Enlarge its complement to an effective divisor $D$ in a power of the polarization. Then $\alpha$ vanishes on $X\setminus D$ also with rational coefficients. By the long exact sequence with supports and duality, its Poincaré dual comes from $H_n(D,\mathbf Q)$. Thus $\alpha|_D\ne0$, since $\int_X\alpha^2\ne0$ by Hodge–Riemann. Conversely if $\alpha$ is algebraic, remove its supporting cycle and restrict to a smaller smooth affine open. Algebraic de Rham comparison there gives (1).

Consequently, a proof of existence of (1) for every such $X,\alpha$ would imply the rational Hodge conjecture by the [induction on codimension and dimension](detection-in-families.md#1-what-would-suffice). This is the support-in-codimension-one formulation of the problem. Compare [Thomas](https://arxiv.org/abs/math/0212216) and [Saito](https://arxiv.org/abs/0806.1461) on detecting a primitive class. For one specified class, vanishing on a complement is a stronger request than nonzero restriction to the removed divisor.

In dimension four (1) already implies algebraicity of that class. Indeed the weight $-4$ part of $H_4(D)$ comes from resolutions of its components by proper descent. The pushforward to $H_4(X)$ only needs this part by strictness. On the smooth threefold resolutions, polarizable pure Hodge structures split the map onto its image, so a rational Hodge preimage can be taken. By duality it is a divisor class, and Lefschetz $(1,1)$ applies. The same argument in higher dimension needs the corresponding lower-codimension input. See [Deligne's theory of weights and descent](https://webusers.imj-prg.fr/~fouad.elzein/Hodge.pdf).

**The missing theorem is existence.** Neither a flat de Rham representative nor absoluteness gives a primitive in the function field. There is no reason to expect (1) for all complex classes of type $(p,p)$. A universal construction has to use the rational structure. No claim of novelty is made for this reformulation.

## 2. A polynomial test on the sextic

On a smooth affine hypersurface $F(x_1,\ldots,x_{n+1})=0$ write $\Omega$ for the residue volume form, and $\xi=f\Omega$. Define
$$
 D_{ij}=F_j\partial_i-F_i\partial_j,\qquad F_j=\partial_j F,\qquad i<j.
$$
They annihilate $F$ and have divergence zero for $\Omega$. This follows also by taking the residue of the ambient volume form divided by $F$, preserved by these vector fields. They span the tangent bundle as a sheaf and generate the module on the affine chart since the partials generate the unit ideal there. Contraction with $\Omega$ identifies vector fields with $(n-1)$-forms.

Thus (1) is equivalent to finding polynomials $P,A_{ij}$ with $P\ne0$ in the affine coordinate ring and
$$
 \boxed{f P^2=\sum_{i<j}\big(PD_{ij}A_{ij}-A_{ij}D_{ij}P\big)\pmod F.} \tag{2}
$$
Indeed take $\beta=\sum (A_{ij}/P)\iota_{D_{ij}}\Omega$ and differentiate. For a fixed $P$ and numerator degree bound this is a finite linear system. A denominator search is nonlinear. For a proposed divisor $Q=0$ try $P=Q^k$, so after cancellation (2) becomes
$$
 fQ^{k+1}=\sum_{i<j}(QD_{ij}A_{ij}-kA_{ij}D_{ij}Q)\pmod F.
$$
Allowing all $k$ and numerator degrees characterizes vanishing on that affine principal open, by localization. Failure at a particular bound only excludes that bound. On a sextic fourfold there are ten operators. The form $f$ must be verified to represent the specified class, for example by reduction of its residue periods. A zero right hand target or an exact representative of the zero class solves no part of the existence problem.

## 3. A positive control in every even dimension

On the projective quadric with affine chart $\sum_{i=1}^{2p+1}x_i^2=1$ take $t=x_{2p+1}$ and $f=1$. The residue volume form is nonzero in cohomology. Its integral on the real unit sphere is, up to orientation, half its volume. The chart retracts onto this sphere, as is seen by writing a complex point as $u+iv$ with $u\cdot v=0$ and $|u|^2=1+|v|^2$. The restriction of the primitive middle line generates this cohomology by the Gysin sequence for the smooth odd-dimensional quadric at infinity. Its class is the difference of the two rulings up to scale.

Put
$$
 W=\tfrac12\sum_{j=1}^{2p}x_j D_{2p+1,j},\qquad
 g(t)=\frac{\int_1^t(1-z^2)^{p-1}\,dz}{(1-t^2)^p},
$$
where $D_{ji}=-D_{ij}$. Then $W(t)=1-t^2$ and $\operatorname{div} W=-2pt$. Hence
$$
 d\big(g\,\iota_W\Omega\big)=\big((1-t^2)g'-2ptg\big)\Omega=\Omega .
$$
The numerator has a zero of order $p$ at $1$. The only finite pole is at $t=-1$, the tangent section. For the fourfold $g=-(t+2)/(3(1+t)^2)$. The [checker](../checks/rational_primitive.py) tests the identities for $p=1,\ldots,12$ and clears (2) independently for the fourfold. The calculation illustrates how a nonzero class on an affine chart can become exact upon removing another divisor.

As a negative control the global holomorphic volume form of a smooth sextic fourfold cannot be exact on a dense open. A supported degree-four class comes from degree two on resolutions with a $(1,1)$ shift, as in §1, and has no $(4,0)$ component. This checks that the rational primitive problem has genuine obstructions.

## 4. A starting denominator of degree 36

Use the [mixed marked curve](moving-class.md#4-a-second-order-separation-on-one-curve) in [the three-parameter family](../papers/three-parameters.md), with $(h,b,w)=(1+s,s,0)$. Its fiber at $s=0$ is the coefficient-ten Dwork fourfold. The class $c$ is the full transported combination, distinct from its invariant projection. The central fiber already has a representative in the [known orbit](sum-recovery.md#2-two-sharp-lengths-in-this-orbit).

Use labels $A_i,B_i$ for the two triples, with indices modulo three. Let $M_i$ pair $A_i$ with $B_i$ and match each remaining pair internally. Let $N_j$ pair $A_i$ with $B_{i+j}$ for every $i$. For a matching $m$ let $p_1,p_2,p_3$ be its three coordinate products. Write $M$ for the product of all six coordinates. Put
$$
 Q_0=\prod_{m\in\{M_0,M_1,M_2,N_0,N_1,N_2\}}
       \big(p_1^3+p_2^3+p_3^3-3M\big).
$$
Each factor is the product of the three quadrics $p_1+\omega^b p_2+\omega^{-b}p_3$ for $b=0,1,2$ and $\omega$ a primitive cube root. Thus $Q_0$ is rational and has 18 distinct quadric factors. The weights on their three-term averages are $1,1,1,-4/3,-1/3,-1/3$. By the [endpoint period check](../checks/nodal_sums.py), the corresponding primitive combination is a nonzero multiple of $c_1$. The ambient class $h_X^2$ is also supported on this union, by cutting a component with a hyperplane and dividing by two. Therefore (1) holds off this union at the center. This proves existence of some power of the dehomogenized $Q_0$ for (2) at the center without giving the numerators. The [specialization test](pencil-screen.md#1-a-limit-must-carry-the-right-combination) explains why fewer factors from the same orbit cannot serve as the entire limit for this curve.

The mixed family and $Q_0$ are preserved by product-one cube roots separately in each triple and simultaneous permutations of the triples' indices. As a first search use the invariant degree-36 sections. Phase invariance means the exponents within each triple have a common residue modulo three. Simultaneous permutations then permute three ordered pairs of exponents. Counting these orbits gives 5,291 invariant degree-36 polynomials and 2,409 invariant degree-30 polynomials. Quotient by multiples of the invariant sextic, using exactness of finite group invariants. This gives **2,882** invariant section coordinates before projectivizing, out of 424,766 in the full linear system. This restriction is optional and is imposed on the denominator, with no symmetry assumption on affine numerators.

## 5. Original plan and stopping rule

**Update.** The [central certificate and moving residue](sextic-primitive.md) address the first two steps. The [projective pole bound](nodal-pole-bound.md) gives a finite test for specified nodal sections. The [current search](next-run.md) begins with a coupled moving divisor.

1. Recover a top-form representative $f_s\Omega_s$ of the marked line over the function field of the mixed curve, up to verified nonzero scale. Fix a chart with smooth infinity at the center. Compare against the known periods and the horizontal equations. Do not use the algebraicity of a class on nearby fibers as input.
2. Run the quadric and holomorphic-form controls. For $Q_0$ first calibrate the pole order and a numerator bound at the center. Use sparse reduction modulo the affine equation. Preserve kernels of choices. The section count in §4 is not an estimate of the size of the numerator system.
3. Seek $Q_s$ specializing to $Q_0$ and numerator coefficients solving (2) at fixed bounds. Use the first linearized equations as a filter. Test a candidate by exact polynomial reduction over the function field or a finite extension and verify $Q_s\ne0$ modulo $F_s$. Allow ramification. A bounded-order Taylor solution gives no generic-fiber certificate.
4. A solution over the moving curve would address algebraicity there by §1. It would leave the full marked germ and arbitrary varieties open. For a general argument derive the poles from the rational Hodge input alone. Withhold the central support in a separate recovery experiment. A rule assuming a cycle, a divisor carrying the class or an algebraic inverse Lefschetz operator already assumes the difficult input.
