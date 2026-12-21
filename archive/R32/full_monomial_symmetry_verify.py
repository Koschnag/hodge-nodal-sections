#!/usr/bin/env python3
"""Exact finite-group and coefficient checks for the R32 monomial stabilizer closure.

H = {w in F_5^5 : sum(w)=0}/<ones>; no floating-point or random tests.
Geometric representation and Chow arguments are in the accompanying note.
"""
from itertools import permutations, product
from collections import Counter
from pathlib import Path
import json
import sympy as sp

MOD=5
zero=(0,)*5
identity=tuple(range(5))

def canonical(w):
    out=tuple((x-w[-1])%MOD for x in w)
    assert sum(out)%MOD==0
    return out

H=sorted({canonical((a,b,c,(-a-b-c)%5,0)) for a,b,c in product(range(5),repeat=3)})
assert len(H)==125

def add(a,b): return canonical(tuple((x+y)%5 for x,y in zip(a,b)))
def sub(a,b): return canonical(tuple((x-y)%5 for x,y in zip(a,b)))
def scale(k,a): return canonical(tuple(k*x%5 for x in a))
def act(p,a):
    out=[0]*5
    for i in range(5): out[p[i]]=a[i]
    return canonical(tuple(out))
def compose(p,q): return tuple(p[q[i]] for i in range(5))
def order(p):
    q=identity
    for i in range(1,121):
        q=compose(p,q)
        if q==identity: return i
    raise AssertionError('bad permutation')
def mul(g,h):
    a,p=g;b,q=h
    return add(a,act(p,b)),compose(p,q)
def power(g,n):
    r=(zero,identity)
    for _ in range(n): r=mul(r,g)
    return r

perms=list(permutations(range(5)))
assert len(perms)==120
checked_prime_elements=Counter()
checked_involutions_by_support=Counter()
for p in perms:
    ell=order(p)
    if ell not in (2,3): continue
    inverse_ell=pow(ell,-1,5)
    for w in H:
        if power((w,p),ell)!=(zero,identity): continue
        # b = -(1/ell)*sum_j j sigma^j w, so (1-sigma)b=w when Nw=0.
        b=zero;current=w
        for j in range(ell):
            b=add(b,scale(-inverse_ell*j,current))
            current=act(p,current)
        assert sub(b,act(p,b))==w
        # h_b^{-1}(h_w sigma)h_b = sigma, in the projective phase quotient.
        conjugated=mul(mul((scale(-1,b),identity),(w,p)),(b,identity))
        assert conjugated==(zero,p)
        checked_prime_elements[ell]+=1
        if ell==2:
            checked_involutions_by_support[sum(p[i]!=i for i in range(5))]+=1
assert checked_involutions_by_support==Counter({2:50,4:375})

cycle5=[p for p in perms if order(p)==5]
assert len(cycle5)==24
twisted_five_count=0
fixed_point_checks=0
for p in cycle5:
    for w in H:
        # A determinant-one phase lift times a five-cycle has actual fifth power I.
        # The projective test is supplemented by sum(w)=0 below.
        assert sum(w)%5==0
        assert power((w,p),5)==(zero,identity)
        phases=[]
        for rho in range(5):
            eigen=[None]*5;eigen[0]=0;current=0
            for step in range(4):
                nxt=p[current]
                eigen[nxt]=(w[nxt]+eigen[current]-rho)%5
                current=nxt
            assert p[current]==0
            assert (w[0]+eigen[current]-rho)%5==0
            for i in range(5):
                assert (w[p[i]]+eigen[i]-eigen[p[i]]-rho)%5==0
            # Each z_i^5=1. Product z_i=zeta^theta is a fifth root of unity.
            theta=sum(eigen)%5
            phases.append(theta)
            fixed_point_checks+=1
        assert len(set(phases))==1
        twisted_five_count+=1
assert twisted_five_count==3000

# The projective obstruction for five-cycles is real: not every mixed 5-cycle
# is H-conjugate to the pure cycle. There are exactly five such classes.
p=(1,2,3,4,0)
image={sub(b,act(p,b)) for b in H}
assert len(image)==25
theta=lambda w:sum((-j)*w[j] for j in range(5))%5
counts=Counter(theta(w) for w in H)
assert counts==Counter({i:25 for i in range(5)})
assert image=={w for w in H if theta(w)==0}

# Nontrivial pure phase action on a torus-meeting conic gives three distinct
# monomial weight groups, all occupied. Determinant-one condition forces the
# two possible group-size patterns shown here.
positive_sizes=[(n0,n1,5-n0-n1) for n0 in range(1,4) for n1 in range(1,5-n0) if 5-n0-n1>0]
permitted=set()
for a,d in product(range(5),range(1,5)):
    weights=(a,(a+d)%5,(a+2*d)%5)
    assert len(set(weights))==3
    for ns in positive_sizes:
        if sum(n*t for n,t in zip(ns,weights))%5==0:
            permitted.add(ns)
assert permitted=={(1,3,1),(2,1,2)}

X,Y,a,b,c,d,e,eta,rho,xi=sp.symbols('X Y a b c d e eta rho xi')
forms=[a*X**2,b*X**2,c*X*Y,d*Y**2,e*Y**2]
F=sp.expand(sum(f**5 for f in forms)-5*eta*sp.prod(forms))
expected=(a**5+b**5)*X**10+(c**5-5*eta*a*b*c*d*e)*X**5*Y**5+(d**5+e**5)*Y**10
assert sp.expand(F-expected)==0
# The (1,3,1) alternative has uncancellable nonzero endpoint coefficients.
forms_bad=[a*X**2,b*X*Y,c*X*Y,d*X*Y,e*Y**2]
Fb=sp.Poly(sp.expand(sum(f**5 for f in forms_bad)-5*eta*sp.prod(forms_bad)),X,Y)
assert Fb.coeff_monomial(X**10)==a**5
assert Fb.coeff_monomial(Y**10)==e**5

# rho=-a/b, xi=-d/e are fifth roots of unity from endpoint cancellation.
# The corresponding plane is z1+rho*z2=z4+xi*z5=0, with z3 free.
z1,z3,z4=sp.symbols('z1 z3 z4')
plane=[z1,-z1/rho,z3,z4,-z4/xi]
Fp=sp.together(sum(z**5 for z in plane)-5*eta*sp.prod(plane))
numerator,denominator=sp.fraction(Fp)
target=z3*(z3**4-5*eta*z1**2*z4**2/(rho*xi))
diff=sp.together(Fp-target)
num,_=sp.fraction(diff)
assert sp.rem(sp.rem(sp.expand(num),rho**5-1,rho),xi**5-1,xi)==0
# Explicit allowed phase maps the plane to the standard paired plane.
phase=[1,rho,1/(rho*xi),1,xi]
assert sp.prod(phase)==1
assert sp.expand(plane[0]*phase[0]+plane[1]*phase[1])==0
assert sp.expand(plane[3]*phase[3]+plane[4]*phase[4])==0
# In that standard plane each residual conic is invariant under (12)(45),
# acting as (z1,z3,z4)->(-z1,z3,-z4).
t=sp.symbols('t')
Q=z3*z3-t*z1*z4
assert sp.expand(Q-Q.subs({z1:-z1,z4:-z4},simultaneous=True))==0
assert sp.det(sp.hessian(Q,(z1,z3,z4))/2)==-t*t/4

# R31's order-three argument gives an actual involution stabilizer, not just
# Chow vanishing. Verify the elementary coordinate identities used to
# replace every order-three fixed locus by an involution fixed locus.
aa,bb,cc,tt,uu,vv,oo,alpha,beta=sp.symbols('aa bb cc tt uu vv oo alpha beta')
z3cycle=[aa*tt+uu+vv,aa*tt+oo*uu+oo**2*vv,
         aa*tt+oo**2*uu+oo*vv,bb*tt,cc*tt]
red3=lambda f:sp.rem(sp.expand(f),oo**2+oo+1,oo)
F3=red3(sum(x**5 for x in z3cycle)-5*eta*sp.prod(z3cycle))
assert sp.expand(F3.subs(tt,0)-15*uu*vv*(uu**3+vv**3))==0
Qzero=alpha*tt**2+beta*uu*vv
assert sp.expand(Qzero-Qzero.xreplace({uu:vv,vv:uu}))==0
Qone=alpha*tt*uu+beta*vv**2
Qtwo=alpha*tt*vv+beta*uu**2
assert sp.expand(Qone.xreplace({uu:vv,vv:uu})-Qtwo)==0
assert red3(z3cycle[1]-z3cycle[2].xreplace({uu:vv,vv:uu}))==0

result={
 'status':'all exact assertions passed',
 'H_order':len(H),'G_order':len(H)*len(perms),
 'prime_order_2_3_elements_conjugated':dict(checked_prime_elements),
 'involution_projection_types':{'transposition':checked_involutions_by_support[2],'double_transposition':checked_involutions_by_support[4]},
 'twisted_five_cycles_checked':twisted_five_count,
 'fixed_eigenpoints_checked':fixed_point_checks,
 'five_cycle_phase_conjugacy_classes':5,
 'five_cycle_class_sizes':dict(counts),
 'five_cycle_fixed_point_condition':'eta*zeta^theta=1; hence eta^5=1',
 'pure_phase_group_sizes':sorted([list(t) for t in permitted]),
 'surviving_pure_phase_group_sizes':[2,1,2],
 'involution_fixed_loci_suffice':425,
 'order_three_to_involution':'After H conjugation, the R31 order-three proof supplies a genuine odd transposition fixing the conic; conjugating back gives an involution in G.',
 'pure_phase_factorization':str(target),
 'conclusion':'Every torus-meeting smooth conic with nontrivial H semidirect S5 stabilizer over nonconstant eta has an involution in its stabilizer. Exactly425 involution fixed loci suffice. Such a conic is an H-phase image of a conic with nontrivial S5 stabilizer, so the resulting quotient-class span equals the R31 symmetry span. Geometric representation and Chow assertions are proved in the accompanying note, not formally verified by this finite program.'
}
Path(__file__).with_name('full_monomial_symmetry_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
