"""R23-A exact checks (not a formal proof of the geometric claims)."""
from itertools import permutations, product
from math import lcm
import sympy as S
import json
from pathlib import Path
b,k,s,r,T,U=S.symbols('b k s r T U')
eta=(k*s**5-1)/(5*s**6)
D_b=32*5**5/(b*(k-b)**5)-S.Rational(3,4)
D_s=32/eta**5-S.Rational(3,4)
assert S.cancel(D_b.subs(b,s**-5)-D_s)==0
P=128*5**5-3*b*(k-b)**5
assert S.expand(S.diff(P,b)+3*(b-k)**4*(k-6*b))==0
assert S.expand(P.subs(b,0))==128*5**5
assert S.expand(P.subs(b,k))==128*5**5
assert S.expand(P.subs(b,k/6)-5**5*(128-3*k**6/6**6))==0
assert S.simplify(S.diff(P,b,2).subs(b,k/6)-18*(5*k/6)**4)==0
num,den=map(S.expand,S.fraction(S.cancel(D_s)))
assert S.degree(num,s)==30 and S.degree(den,s)==25
P_s=128*5**5*s**30-3*(k*s**5-1)**5
assert S.rem(P_s,k*s**5-1,s)==128*5**5/k**6
assert S.cancel(D_s-P_s/(4*(k*s**5-1)**5))==0
# k^6=-8^6 at v11; scale b=k*r to use rational coefficients.
Pv=S.Poly(128*5**5-3*(-8**6)*r*(1-r)**5,r)
assert S.gcd(Pv,Pv.diff()).degree()==0
# exceptional k^6=6^6*128/3; precisely one double root.
Pe=S.Poly(128*5**5-128*6**6*r*(1-r)**5,r)
assert S.gcd(Pe,Pe.diff()).monic()==S.Poly(r-S.Rational(1,6),r)
# A5 enumeration: cycle orders and independent RH branch arithmetic.
def parity(p):return sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))%2
def order(p):
    seen=set();sizes=[]
    for i in range(5):
        if i not in seen:
            j=i;n=0
            while j not in seen:seen.add(j);n+=1;j=p[j]
            sizes.append(n)
    return lcm(*sizes)
a5=[p for p in permutations(range(5)) if not parity(p)]
orders={m:sum(order(p)==m for p in a5) for m in (1,2,3,5)}
assert orders=={1:1,2:15,3:20,5:24}
assert (6*orders[1]-2*orders[2]+orders[5])==0
# R-H: 10=60(2gq-2)+sum n_m*60(1-1/m)
solutions=[]
for g,n2,n3,n5 in product(range(3),range(5),range(4),range(3)):
    if 10==60*(2*g-2)+30*n2+40*n3+48*n5:solutions.append([g,n2,n3,n5])
assert solutions==[[0,3,1,0]]
# independent check of source equation (2.6)-(2.9)
G=3*T**2*U**2-S.Rational(1,2)*T*U*(1+T)*(1+U)*(1+T*U)+(1-T+T**2)*(1-U+U**2)*(1-T*U+T**2*U**2)
H=T*U*(1-T)*(1-U)*(1-T*U)
J=(1-T+T**2)*(1-U+U**2)*(1-T*U+T**2*U**2)*(1-U*(1+T)+U**2*(1-T+T**2))*(1-T*(1+U)+T**2*(1-U+U**2))
assert S.expand(G**2+S.Rational(3,4)*H**2-J)==0
result={'sympy':S.__version__,'quadratic_relation':'verified in Q(k,s)','v11_k6':-8**6,'v11_numerator_squarefree':True,'exceptional_gcd':str(S.gcd(Pe,Pe.diff()).monic().as_expr()),'base_double_cover_genus':{'ordinary_b':3,'exceptional_b':2,'ordinary_s':17,'exceptional_s':12},'A5_order_counts':orders,'RH_solutions_g_n2_n3_n5':solutions,'source_factorization':'verified','scope':'symbolic identities and finite enumeration only; geometric proof in report'}
print(json.dumps(result,indent=2));Path(__file__).with_name('hodge_r23_zertifikat.json').write_text(json.dumps(result,indent=2)+'\n')
