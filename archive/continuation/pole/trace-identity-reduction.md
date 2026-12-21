# Exact two-field reduction for the X10 inert-prime condition

Status: proved algebraic reduction and character-sum formula, not a proof of the required identity, positive density, Asai correspondence, or algebraicity.

Let a=Tr(F_p), b=Tr(F_p^2) on the untwisted invariant primitive rank-five representation. Assume p is good, chi19(p)=-1. Orthogonality after twist gives normalized eigenvalues {-1,u,u^-1,v,v^-1}, with multiplicities allowed. Set x=u+u^-1, y=v+v^-1. Then tau=a/p^2=-1+x+y and e2=2-x-y+xy. Consequently

Delta=(a-p^2)^2+p^4-b=p^4 P_p(p^-2)=2p^4(2-x)(2-y).

Purity implies x,y in [-2,2], hence 0<=Delta<=32p^4. Delta=0 is equivalent to eigenvalue +1, and in that case

P_p(T)=(1-p^2 T)^2(1+p^2 T)(1+(p^2-a)T+p^4 T^2).

This works without assuming Frobenius semisimplicity: characteristic roots and reciprocal multiplicities suffice.

For q congruent to 1 modulo 6, let g_q(m) be the Gauss sums for a generator omega of the character group; let lambda=10^-6. With alpha={1/6,1/3,1/2,2/3,5/6}, beta={1,1,1,1,1}, and z=(3/5)^6, the definition in Dembélé-Panchishkin-Voight-Zudilin equation (3.3) and Gauss multiplication give

H_q(z)=1/[q(q-1)] sum_{m=0}^{q-2} omega(lambda)^m g_q(6m)g_q(-m)^6 -1/q.

The correction -1/q comes from the m=0 term, where g(0)=-1 and the identity g(m)g(-m)=q omega(-1)^m cannot be used. Omitting it is an error.

Independently, character orthogonality counts

N_q=#{(y1,...,y6) in (F_q*)^6 : sum yi=10, product yi=1}
 =(q-1)^5/q +1/[q(q-1)] sum_m omega(lambda)^m g_q(6m)g_q(-m)^6.

Therefore H_q=N_q-C_q, C_q=q^4-5q^3+10q^2-10q+5. Using the established projective comparison, H_{p^r}=Tr(F_p^r). The missing identity becomes exactly

N_{p^2}-C_{p^2}=(N_p-C_p-p^2)^2+p^4.

A proof just for all primes p congruent to 13 modulo 228 would already give density 1/72 under all primes: that progression has p congruent to 1 modulo 6 and chi19(p)=-1. Notiz 10013 would then imply the global invariant line. No such proof is supplied here; this is a sharply specified finite-field identity target.

PARI convention warning: with hgminit(alpha,beta), this paper's z corresponds to hgmeulerfactor(H,1/z,p). Independent torus counts N-C at p=11,13,17,23,31 were -5,-6,154,364,637 and matched t=15625/729; direct t=729/15625 instead gave 164,-6,154,-70,669. Agreement at 17 alone does not establish orientation. The wrong orientation fails the +1 condition at inert29.

Primary references: https://arxiv.org/html/1906.07384v3 equations (3.3), (3.8), and Conjecture 5.1. Notiz 10013 and Notiz 10048 were read live. Their density implication is used as a project premise, not independently re-proved here.
