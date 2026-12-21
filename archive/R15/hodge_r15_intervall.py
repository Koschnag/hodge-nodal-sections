#!/usr/bin/env python3
"""Certified rational intervals for the period coefficients and A,C on real rays.
Only integer/Fraction arithmetic for proof; no float approximations in assertions.
Uses R11/R13 identities and strict monotonicity, which are external mathematical inputs.
"""
from fractions import Fraction as F
from math import factorial, prod, isqrt
from pathlib import Path
import json
from functools import lru_cache

S=2**100
class I:
    def __init__(self,l,h=None):
        if isinstance(l,I): self.l,self.h=l.l,l.h;return
        l,h=F(l),F(l if h is None else h); assert l<=h
        self.l=F((l*S).__floor__(),S);self.h=F((h*S).__ceil__(),S)
    def __add__(self,b):
        b=I(b);return I(self.l+b.l,self.h+b.h)
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,b):return self+-I(b)
    def __rsub__(self,b):return I(b)+-self
    def __mul__(self,b):
        b=I(b);v=[x*y for x in [self.l,self.h] for y in [b.l,b.h]];return I(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=I(b); assert b.l*b.h>0
        return self*I(1/b.h,1/b.l)
    def __rtruediv__(self,b):return I(b)/self
    def __pow__(self,n):
        assert n>=0; r=I(1)
        for _ in range(n):r=r*self
        return r
    def pairs(self):return [str(self.l),str(self.h)]
    def decimal_outer(self,places=8):
        p=10**places;a=(self.l*p).__floor__();b=(self.h*p).__ceil__()
        return [str(F(a,p)),str(F(b,p))]

# Gamma(j/6) = 6 integral_0^infty s^(j-1) exp(-s^6) ds.
# On [0,2] integrate Taylor polynomial exactly; even truncation upper,
# odd lower (Lagrange remainder sign). Tail in Gamma variable t>=64
# <= exp(-64) < 2^-64, since 0<j/6<=1.
@lru_cache(None)
def gamma(j):
    if j<0: return gamma(j+6)/F(j,6)
    assert 1<=j<=6
    if j==6:return I(1)
    hi=6*sum((F((-1)**k*2**(j+6*k),(j+6*k)*factorial(k)) for k in range(261)),F(0))
    lo=hi-F(6*2**(j+6*261),(j+6*261)*factorial(261))
    return I(lo,hi+F(1,2**64))

def atan_inv(n):
    # Alternating series with 40 terms (last term negative) and next positive.
    lo=sum((F((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(40)),F(0))
    return I(lo,lo+F(1,81*n**81))
pi=16*atan_inv(5)-4*atan_inv(239)
G=prod(gamma(j) for j in range(1,6))/(18*pi**2)
d=[(-1)**m*G*prod(gamma(k-m) for k in range(5) if k!=m)/gamma(5-m)**5 for m in range(5)]
assert all(x.l>0 for x in d)
assert d[2].l<=F(16,3)<=d[2].h
# Exact value established in R09/R11.
d[2]=I(F(16,3))

@lru_cache(None)
def f_and_df(m,x,N=140):
    z=x**6; assert 0<x<1
    # term n = c_n x^(m+6n). Ratio c_(n+1)/c_n<1.
    t=x**m; ss=t; ds=t*m/x
    for n in range(N):
        t*=z*F((m+1+6*n)**5,prod(m+1+l+6*n for l in range(1,6)))
        ss+=t;ds+=t*(m+6*(n+1))/x
    # Tail after n=N: t_N z^j bounds term N+j (j>=1).
    tail=t*z/(1-z)
    dtail=t/x*((m+6*N)*z/(1-z)+6*z/(1-z)**2)
    return I(ss,ss+tail),I(ds,ds+dtail)

@lru_cache(None)
def evaluate(x):
    fs,dfs=zip(*(f_and_df(m,x) for m in range(5)))
    P,p=fs[2],dfs[2]
    B=P-2*sum((-1)**m*d[m]*fs[m] for m in range(5));b=p-2*sum((-1)**m*d[m]*dfs[m] for m in range(5))
    N=P-2*sum(d[m]*fs[m] for m in range(5));n=p-2*sum(d[m]*dfs[m] for m in range(5))
    W=P*b-p*B;assert W.l>0
    return {'r':B/P,'s':N/P,'A':(B*n-b*N)/W,'C':(N*p-n*P)/W}

# From R13, r strictly increasing, C strictly decreasing, s_r=-C>1,
# A'= -r C'. Thus the unique global minimum occurs at r=0.
# A_min=-s(root)>-s(777/1000)>97/2 by exact bounds at the right bracket.
right=evaluate(F(777,1000));left=evaluate(F(776,1000))
assert right['r'].l>0 and left['r'].h<0
assert right['s'].h<-F(97,2)
# More readable strict interval bounds (also exactly checked).
assert F(8,1000)<right['r'].l<right['r'].h<F(9,1000)
assert -F(48572,1000)<right['s'].l<right['s'].h<-F(48570,1000)
# Bound N=18Q = 3a^2-1152d^2+3u^2+(58a-1152d)u.
# d>=1,u>=1; a>97d/2. For d>=2, N> 23619 >18000.
assert 4*(3*F(97,2)**2-1152)>18000
# d=1 -> a>=49. For N<=18000, a<=79 and u<=7.
assert 3*80**2-1152>18000
assert 3*49**2-1152+3*8**2+(58*49-1152)*8>18000
assert 3*49**2-1152+3+(58*49-1152)==7744
# Every candidate in the coordinate lattice with Q<=1000 lies among these.
cands={}
for a in range(49,80):
    for u in range(1,8):
        n=3*a*a-1152+3*u*u+(58*a-1152)*u
        if n<=18000:cands.setdefault(-1-u,[]).append(a)

# Find strict rational bracket for C=c by interval bisection. No numerical root claims.
# Start with rational bracket valid for all c=-2,...,-8; intervals are checked.
# Stop only after A is certified within one open unit interval using derivative monotonicity.
brackets={}
for c,aa in sorted(cands.items()):
    lo,hi=F(1,4),F(9,10)
    vlo,vhi=evaluate(lo),evaluate(hi)
    assert vlo['C'].l>c>vhi['C'].h
    for _ in range(26):
        mid=(lo+hi)/2;vm=evaluate(mid)
        if vm['C'].l>c:lo,vlo=mid,vm
        elif vm['C'].h<c:hi,vhi=mid,vm
        else:raise ArithmeticError('interval sign unresolved')
        # A monotone on this bracket if r has same nonzero sign at endpoints.
        if vlo['r'].l>0 or vhi['r'].h<0:
            al=min(vlo['A'].l,vhi['A'].l);ah=max(vlo['A'].h,vhi['A'].h)
            if al.__floor__()==ah.__floor__() and al>al.__floor__() and ah<al.__floor__()+1:
                floor=al.__floor__();assert all(not al<=a<=ah for a in aa)
                brackets[c]={'psi':[str(lo),str(hi)],'C_at_lo':vlo['C'].pairs(),'C_at_hi':vhi['C'].pairs(),'r_at_lo':vlo['r'].pairs(),'r_at_hi':vhi['r'].pairs(),'A_bounds':[str(al),str(ah)],'open_integer_interval':[floor,floor+1],'candidate_a':aa}
                break
    else: raise ArithmeticError('could not certify A')
assert len(brackets)==len(cands)
result={'gamma_intervals':{str(j):gamma(j).pairs() for j in range(1,6)},'pi_interval':pi.pairs(),'d_intervals':[x.pairs() for x in d],'global_A_lower_bound':'97/2','r_at_776_1000':left['r'].pairs(),'r_at_777_1000':right['r'].pairs(),'s_at_777_1000':right['s'].pairs(),'global_coordinate_norm_lower_bound':'3872/9','excluded_norm_at_most':1000,'brackets':brackets,'candidate_count':sum(len(v) for v in cands.values())}
Path(__file__).with_name('hodge_r15_intervallzertifikat.json').write_text(json.dumps(result,indent=2)+'\n')
print('Global A>97/2, coordinate norm >=3872/9; all norm <=1000 candidates excluded:',result['candidate_count'])
for c,z in sorted(brackets.items()):print('C=',c,'A in',z['open_integer_interval'],'candidate count',len(z['candidate_a']),'psi bracket',z['psi'])
