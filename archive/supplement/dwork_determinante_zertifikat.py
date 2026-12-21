# Rigorous interval isolation for the zeta(3)-free determinant.
# Standalone, Python standard library only. Does not prove equality at z0.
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
a2=-57/(8*pi**2); a4=9/(8*pi**4)
z0=F(729,15625); eps=F(1,10**80)

def log_relative(z):
    x=(z-z0)/(z+z0)
    if x==0: return I(0)
    return log_ratio(x,10) if x>0 else -log_ratio(-x,10)

def evaluate(low, high):
    assert 0<low<=high<F(1,20)
    Llo=log_relative(low)-6*log10; Lhi=log_relative(high)-6*log10
    L=I(Llo.lo,Lhi.hi,True)
    z=enclosure(low,high)
    H=[I(0) for _ in range(5)]; HH=[I(0) for _ in range(5)]
    c=I(1); c_upper=F(1); N=95
    g=[I(0) for _ in range(3)]; f=[I(0) for _ in range(3)]
    for n in range(N+1):
        if n:
            for j in range(1,5):
                H[j]+=F(1,n**j)
                for m in range(6*n-5,6*n+1): HH[j]+=F(1,m**j)
            rat=F(1)
            for m in range(1,6): rat*=F(6*(n-1)+m,6*n)
            c=c*rat*z; c_upper*=rat*high
        l1=6*(HH[1]-H[1])+L
        l2=15*pi**2/6-18*HH[2]+3*H[2]
        l3=72*HH[3]-2*H[3] # zeta(3) omitted
        l4=F(645,2)*pi**4/90-324*HH[4]+F(3,2)*H[4]
        t=[I(1),l1,l2+l1**2/2,l3+l1*l2+l1**3/6,l4+l1*l3+l2**2/2+l1**2*l2/2+l1**4/24]
        for d in range(3):
            def deriv(j):
                return sum((comb(d,m)*n**(d-m)*t[j-m] for m in range(min(d,j)+1)),I(0))
            g[d]+=c*(21*deriv(0)+a2*deriv(2)+a4*deriv(4))
            f[d]+=c*deriv(1)
    # |l1|<15, |l2|<=36, |l3|<=144, |l4|<=648;
    # each t_j <=12000, |a2|,|a4|<1. Hence each derivative term
    # of order <=2 is <=30000*(n+1)^2*c_n. Ratio of the latter
    # majorant <=1/5, first omitted term bounded using z<1/20.
    tail=F(30000*(N+2)**2,10)*c_upper
    for arr in (g,f):
        for j in range(3): arr[j]+=enclosure(-tail,tail)
    D=g[0]*f[1]-f[0]*g[1]
    dD=g[0]*f[2]-f[0]*g[2] # theta D
    return D,dD,f[0]

def show(x): return (float(F(x.lo,SCALE)),float(F(x.hi,SCALE)))
if __name__=='__main__':
    for name,l,h in [('left',z0-eps,z0-eps),('center',z0,z0),('right',z0+eps,z0+eps),('interval',z0-eps,z0+eps)]:
        D,dD,f=evaluate(l,h)
        print(name, 'D=',show(D),'theta D=',show(dD),'phi1=',show(f))
        if name=='left': assert D.hi<0
        if name=='right': assert D.lo>0
        if name=='interval': assert dD.lo>9*SCALE and dD.hi<10*SCALE and f.hi<0
        if name=='center': assert D.absbound()<F(9,10**95)
    # Mean value theorem: D' = theta D / z > 180.
    assert F(9,10**95)/180 == F(5,10**97)
