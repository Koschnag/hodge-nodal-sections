"""Frobenius-period identity and rigorous rational interval test (not proof of zeros).
Uses the connection formula at infinity on the branch specified in the text.
Only the Python standard library is needed.
"""
from fractions import Fraction as F
from math import comb
SCALE=10**100
class I:
    def __init__(self,x=0,hi=None,raw=False):
        if raw: self.lo,self.hi=x,hi; return
        x=F(x); a=x*SCALE; self.lo=a.numerator//a.denominator; self.hi=-((-a.numerator)//a.denominator)
    def __add__(a,b):
        if not isinstance(b,I):b=I(b)
        return I(a.lo+b.lo,a.hi+b.hi,True)
    __radd__=__add__
    def __neg__(a):return I(-a.hi,-a.lo,True)
    def __sub__(a,b):return a+-asI(b)
    def __rsub__(a,b):return asI(b)+-a
    def __mul__(a,b):
        b=asI(b); t=[a.lo*b.lo,a.lo*b.hi,a.hi*b.lo,a.hi*b.hi];return I(min(t)//SCALE,-((-max(t))//SCALE),True)
    __rmul__=__mul__
    def __truediv__(a,b):
        b=asI(b);assert b.lo*b.hi>0
        t=[F(x*SCALE,y) for x in (a.lo,a.hi) for y in (b.lo,b.hi)]; l,h=min(t),max(t);return I(l.numerator//l.denominator,-((-h.numerator)//h.denominator),True)
    def __rtruediv__(a,b):return asI(b)/a
    def __pow__(a,n):
        assert n>=0
        t=I(1)
        for _ in range(n):t=t*a
        return t
    def absbound(a):return F(max(abs(a.lo),abs(a.hi)),SCALE)
def asI(x):return x if isinstance(x,I) else I(x)
def enclosure(lo,hi):return I(I(lo).lo,I(hi).hi,True)
def atan(x,N):
    s=sum(((-1)**j*x**(2*j+1)/(2*j+1) for j in range(N)),F(0)); t=s+(-1)**N*x**(2*N+1)/(2*N+1);return enclosure(min(s,t),max(s,t))
def log_ratio(x,N): # log((1+x)/(1-x)), 0<x<1
    s=2*sum((x**(2*j+1)/(2*j+1) for j in range(N)),F(0));t=2*x**(2*N+1)/((2*N+1)*(1-x*x));return enclosure(s,s+t)
def zeta3(N):
    s=F(5,2)*sum((F((-1)**(n-1),n**3*comb(2*n,n)) for n in range(1,N+1)),F(0));t=s+F(5*(-1)**N,2*(N+1)**3*comb(2*N+2,N+1));return enclosure(min(s,t),max(s,t))
pi=16*atan(F(1,5),100)-4*atan(F(1,239),100)
log10=3*log_ratio(F(1,3),120)+log_ratio(F(1,9),120)
Z=[None,None,pi**2/6,zeta3(180),pi**4/90]
a2=-57/(8*pi**2);a4=9/(8*pi**4)
# For n>=0: |L1|<= 6 log 10 <14, and |Lj| <= 6**j * zeta(j)/j for j=2..4
# from the formula in terms of positive tails zeta(j)-H_n^(j), each <=2.
# Thus |L2|<=36, |L3|<=144, |L4|<=648 (loose bounds).
# |coeff t^j| <= [1,14,134,1106,8833] bounded more loosely by 10000 for all j<=4.
# |a2|,|a4|<1; g term <=30000*c_n; theta g term <=30000*(n+1)*c_n.
# c_{n+1}/c_n < z0 <1/20. So tails <=30000*(N+2)*c_N/ (20*(1-1/10)) for both,
# using ratio of (n+1)c_n <=1/10; use simpler 30000*(N+2)*c_N/ 10.
N=90
H=[I(0) for _ in range(5)]; HH=[I(0) for _ in range(5)]
c=F(1); g=I(0); dg=I(0)
for n in range(N+1):
    if n:
        for j in range(1,5):
            H[j]+=F(1,n**j)
            for k in range(6*n-5,6*n+1):HH[j]+=F(1,k**j)
        for k in range(1,6):c*=F(6*(n-1)+k,6*n)
        c*=F(3,5)**6
    l1=6*(HH[1]-H[1]-log10)
    l2=15*Z[2]-18*HH[2]+3*H[2]
    l3=-70*Z[3]+72*HH[3]-2*H[3]
    l4=F(645,2)*Z[4]-324*HH[4]+F(3,2)*H[4]
    t2=l2+l1**2/2
    t3=l3+l1*l2+l1**3/6
    t4=l4+l1*l3+l2**2/2+l1**2*l2/2+l1**4/24
    g+=c*(21+a2*t2+a4*t4)
    dg+=c*(21*n+a2*(n*t2+l1)+a4*(n*t4+t3))
tail=F(30000*(N+2),10)*c
for name,x in [('g',g),('theta g',dg)]:
    b=x.absbound()+tail
    print(name,'certified abs bound',float(b))
    assert b<F(1,10**(96 if name=='g' else 95))
