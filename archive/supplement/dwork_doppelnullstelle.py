"""Exact rational candidate relation; high-precision exploratory evaluation.
No proof of exact zeros; uses same hypergeometric connection as earlier work.
"""
import sympy as s
import mpmath as mp
A=s.Matrix([[0,0,0,0,-1],[1,0,0,0,-1],[0,1,0,0,-1],[0,0,1,0,-1],[0,0,0,1,-1]])
B=s.Matrix([[0,0,0,0,1],[1,0,0,0,-5],[0,1,0,0,10],[0,0,1,0,-10],[0,0,0,1,5]])
Q=s.Matrix([[265,151,-119,-329,-119],[151,265,151,-119,-329],[-119,151,265,151,-119],[-329,-119,151,265,151],[-119,-329,-119,151,265]])
c=(B-s.eye(5)).nullspace()[0]
C=s.Matrix.hstack(*[A**k*c for k in range(6)])
v=s.Matrix([7,-23,40,-30,12])
b=s.Matrix([16,-5,0,1,1,0]); assert C*b==3*v
assert (v.T*Q*v)[0]==10944
R=s.Matrix.hstack(*[A**(-k)*c for k in range(5)])*C[:,:5].inv()
M=B*R
assert R*B*R==B.inv() and M*M==s.eye(5) and M.T*Q*M==Q and M*v==v
print('Exact: 3v = 16c0 - 5c1 + c3 + c4; Q(v,v)=10944; conjugation-model involution fixes v.')

def calc(dps):
    with mp.workdps(dps):
        z=mp.mpf(3)**6/5**6; x=1/z; aa=[mp.mpf(j)/6 for j in range(1,6)]
        F=[[] for _ in range(3)]
        for a in aa:
            bb=[1+a-beta for beta in aa if beta!=a]
            coeff=mp.fprod(mp.gamma(beta-a)/mp.gamma(beta) for beta in aa if beta!=a)/mp.gamma(1-a)**4
            coeff*=mp.power(z,-a)*mp.exp(1j*mp.pi*a)
            G=[]
            for j in range(3):
                G.append(mp.fprod(mp.rf(a,j) for _ in aa)/mp.fprod(mp.rf(beta,j) for beta in bb)*mp.hyper([a+j]*5,[beta+j for beta in bb],x))
            F[0].append(coeff*G[0]); F[1].append(-coeff*(a*G[0]+x*G[1])); F[2].append(coeff*(a*a*G[0]+(2*a+1)*x*G[1]+x*x*G[2]))
        vals=[]
        for j in range(3):
            h=[sum(comp*mp.exp(-2j*mp.pi*a*k) for a,comp in zip(aa,F[j])) for k in range(6)]
            vals.append(sum(int(b[k])*h[k] for k in range(6)))
        print('dps',dps,'abs(g), abs(theta g), theta^2 g:',*[mp.nstr(abs(t),18) for t in vals])
        print('theta^2 g (complex):',mp.nstr(vals[2],25))
        print('theta^2 g - expected:',mp.nstr(abs(vals[2]-mp.mpf(375)/(56*mp.pi**2)),10))
if __name__=='__main__':
    calc(60);calc(100)

# Separate rigorous enclosure of the scalar Guillera identity (not of g or theta g).
from fractions import Fraction as Fr

def atan_bounds(x, n):
    p=sum(((-1)**j*x**(2*j+1)/ (2*j+1) for j in range(n)),Fr(0))
    pn=p+(-1)**n*x**(2*n+1)/(2*n+1)
    return min(p,pn),max(p,pn)

def certified_scalar(n=100):
    z=Fr(3,5)**6
    P=lambda j: 532*j*j+126*j+9
    a=Fr(1); S=Fr(P(0))
    for j in range(n):
        for k in range(1,6): a*=Fr(6*j+k,6*(j+1))
        a*=z; S+=a*P(j+1)
    R=z*Fr((n+1)**2,n**2)
    assert R<1
    tail=a*P(n)*R/(1-R)
    l5,u5=atan_bounds(Fr(1,5),n)
    l239,u239=atan_bounds(Fr(1,239),n)
    lp,up=16*l5-4*u239,16*u5-4*l239
    assert lp>0
    rhs_l,rhs_u=Fr(375,4)/up**2,Fr(375,4)/lp**2
    lo,hi=S-rhs_u,S+tail-rhs_l
    assert max(abs(lo),abs(hi))<Fr(1,10**120)
    print('Rigorous scalar residual absolute bound < 1e-120 (rational series tail and Machin pi enclosure).')
if __name__=='__main__': certified_scalar()
