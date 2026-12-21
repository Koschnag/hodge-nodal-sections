#!/usr/bin/env python3
"""Exact checks for Dwork jet spanning, rational character purity and norm barrier."""
from collections import Counter, defaultdict
from itertools import product, combinations_with_replacement
from math import factorial, gcd, prod
from fractions import Fraction
import json
from pathlib import Path
import sympy as s


def profile(a,d):
    lifts=[]
    for k in range(d):
        b=tuple((x+k)%d for x in a)
        if all(b):
            assert sum(b)%d==0
            lifts.append((k,sum(b)//d-1,b))
    return lifts

def pure(a,d):
    lifts=profile(a,d)
    return bool(lifts) and all(q==(d-2)//2 for _,q,_ in lifts)

def ratpure(a,d):
    return all(pure(tuple((u*x)%d for x in a),d) for u in range(1,d) if gcd(u,d)==1)

def count_dimensions(d):
    total=cp=rp=0; ex=None; h=Counter()
    for a in combinations_with_replacement(range(1,d),d):
        if sum(a)%d: continue
        n=factorial(d)//prod(factorial(v) for v in Counter(a).values())
        total+=n; h[sum(a)//d-1]+=n
        if pure(a,d):
            cp+=n
            if ratpure(a,d): rp+=n
            elif ex is None:
                u=next(u for u in range(1,d) if gcd(u,d)==1 and not pure(tuple((u*x)%d for x in a),d))
                ex={'a':a,'u':u,'profile':[q for _,q,_ in profile(a,d)],'conjugate_profile':[q for _,q,_ in profile(tuple((u*x)%d for x in a),d)]}
    assert total==((d-1)**d+(d-1))//d # root-of-unity filter, d even
    return {'dimension_primitive':total,'hodge_numbers':dict(sorted(h.items())),'complex_pure_rank':cp,'rational_pure_rank':rp,'example_nonrational_pure_character':ex}

# Enumerate all Fermat lifts of the sextic, grouped by the restriction of characters to G.
d=6; groups=defaultdict(list)
for e in product(range(d-1),repeat=d):
    if sum(e)%d: continue
    a=tuple(x+1 for x in e)
    key=tuple((x-a[0])%d for x in a)
    groups[key].append(e)
assert sum(map(len,groups.values()))==2605
hist=Counter(); covered=set(); pure_lifts=set(); coefficients=[]
for key,es in groups.items():
    qs=tuple(sorted(sum(e)//d for e in es));hist[qs]+=1
    if set(qs)=={2}:
        pure_lifts.update(es);continue
    low=[e for e in es if sum(e)//d<2]
    conjugate=not low
    if conjugate:
        low=[tuple(d-2-x for x in e) for e in es if sum(e)//d>2]
    assert low
    e=low[0]; q=sum(e)//d
    found=set()
    for k in range(d):
        raw=tuple(x+k for x in e); target=tuple(x%d for x in raw)
        if d-1 in target: continue
        r=sum(x//d for x in raw); qp=q+k-r
        assert qp==sum(target)//d
        # derivative d^k (q+k)!/q!, then Griffiths reduction factors
        coef=Fraction(d**k*factorial(q+k),factorial(q))
        pole=q+k+1
        for x in raw:
            while x>=d:
                coef*=Fraction(x-d+1,d*(pole-1));pole-=1;x-=d
        assert pole==qp+1 and coef!=0
        expected=Fraction(d**(k-r)*factorial(qp),factorial(q))*prod(x-d+1 for x in raw if x>=d)
        assert coef==expected
        coefficients.append(coef)
        if conjugate: target=tuple(d-2-x for x in target)
        found.add(target)
    assert found==set(es)
    covered.update(found)
assert len(pure_lifts)==1170 and len(covered)==1435 and not(pure_lifts&covered)

# Monodromy-stable coordinate lattice from R05, not claimed to be integral Betti lattice.
M=s.Matrix
A=M([[0,0,0,0,-1],[1,0,0,0,-1],[0,1,0,0,-1],[0,0,1,0,-1],[0,0,0,1,-1]])
B=M([[0,0,0,0,1],[1,0,0,0,-5],[0,1,0,0,10],[0,0,1,0,-10],[0,0,0,1,5]])
T=A.inv()*B;v=M([1,0,1,0,1]);Ts=[A**j*T*A**(-j) for j in range(6)]
K=M.hstack(v,*[t*v for t in Ts[:4]])
assert K.det()==243
G=M([[3,-29,-29,-29,-29],[-29,3,131,419,579],[-29,131,3,131,419],[-29,419,131,3,131],[-29,579,419,131,3]])/18
matrices=[K.inv()*p*K for p in [A]+Ts]
for p in matrices:
    assert all(x.q==1 for x in p) and abs(p.det())==1 and p.T*G*p==G
u,b,d,t=s.symbols('u b d t',real=True)
a=u+s.Rational(64,3)*d+t;b=-d-u
z=M([a,b,0,0,d]);n=s.expand(18*(z.T*G*z)[0]);expected=s.Rational(640,3)*d*d+128*d*t+s.Rational(640,3)*d*u+3*t*t+64*t*u+64*u*u
assert s.expand(n-expected)==0
# R13: b<-d, a+b>(61/3)d. On integral vectors d,u>=1.
# For d=1, a integer -> t>=2/3. For d>=2, positivity gives n> 620.
assert n.subs({d:1,u:1,t:s.Rational(2,3)})==620
assert (s.Rational(640,3)*d*d+s.Rational(640,3)*d*u+64*u*u).subs({d:2,u:1})>620
# Exact bounded candidate search in coordinate lattice; inequality only, not Hodge point test.
# For Q<=100, n<=1800, d<=2 and u<=5 by 640/3*d^2+64*u^2 <= 1800.
# t<=sqrt(600)<25, hence a <= u+64d/3+25.
small=[]
for D in range(1,3):
    for U in range(1,6):
        for aa in range(U+(64*D)//3+1,U+(64*D)//3+26):
            bb=-D-U;zz=M([aa,bb,0,0,D]);q=(zz.T*G*zz)[0]
            if q<=100 and gcd(gcd(aa,bb),D)==1: small.append([aa,bb,D,str(q)])
small.sort(key=lambda z: Fraction(z[3]));assert small[0]==[23,-2,1,'310/9']
# Correct global d,u bounds for this cutoff: d<=2, u<=5.
assert s.Rational(640,3)*9>1800 and 64*36>1800
result={'sextic':{'number_character_blocks':len(groups),'profiles':{','.join(map(str,k)):v for k,v in sorted(hist.items())},'jet_rank':len(covered),'pure_rank':len(pure_lifts),'number_nonzero_jets':len(coefficients),'min_jet_coefficient':str(min(coefficients))},'general_even_degree':{str(d):count_dimensions(d) for d in [4,6,8,10]},'norm':{'basis_det':int(K.det()),'gram':[[str(x) for x in row] for row in G.tolist()],'monodromy_integral_matrices':[[[int(x) for x in row] for row in p.tolist()] for p in matrices],'min_lower_bound':'310/9','bound_expansion':str(n),'primitive_candidates_norm_at_most_100':small}}
path=Path(__file__).with_name('hodge_r15_zertifikat.json');path.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
