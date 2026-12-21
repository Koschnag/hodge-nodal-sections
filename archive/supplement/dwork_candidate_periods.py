"""Numerical evidence for three candidate Hodge lines on the Dwork sextic.
Run: python dwork_candidate_periods.py [decimal_precision, default 100]
Requires mpmath. This is floating-point exploration, NOT interval certification.
Uses NIST DLMF 16.8.8 and the parameter z=psi**(-6).
"""
import sys
import mpmath as mp

mp.mp.dps = int(sys.argv[1]) if len(sys.argv)>1 else 100
A = [mp.mpf(j)/6 for j in range(1,6)]

def shifted(a,b,x,r):
    return (mp.fprod(mp.rf(q,r) for q in a)/mp.fprod(mp.rf(q,r) for q in b)
            *mp.hyper([q+r for q in a],[q+r for q in b],x))

def run(z,P,expected,rhs):
    a0,a1,a2=P
    comps=[]
    x=1/z
    for a in A:
        bb=[1+a-b for b in A if b!=a]
        cc=mp.fprod(mp.gamma(b-a)/mp.gamma(b) for b in A if b!=a)/mp.gamma(1-a)**4
        G,Gp,Gpp=[shifted([a]*5,bb,x,r) for r in range(3)]
        c=cc*(mp.power(z,-a)*mp.exp(1j*mp.pi*a) if mp.im(z)==0 and mp.re(z)>0 else mp.power(-z,-a))
        comps.append(c*((a0-a1*a+a2*a*a)*G+(-a1+a2*(2*a+1))*x*Gp+a2*x*x*Gpp))
    h=[sum(comp*mp.exp(-2j*mp.pi*a*k) for a,comp in zip(A,comps)) for k in range(6)]
    G,Gp,Gpp=[shifted(A,[1]*4,z,r) for r in range(3)]
    h0=a0*G+(a1+a2)*z*Gp+a2*z*z*Gpp
    ratios=[v/h0 for v in h]
    print('z:',mp.nstr(z,15),'P:',P,flush=True)
    print('D F0:',mp.nstr(h0,25),flush=True)
    print('candidate ratios:',[int(mp.nint(mp.re(r))) for r in ratios],flush=True)
    print('max absolute discrepancy:',mp.nstr(max(abs(r-v) for r,v in zip(ratios,expected)),10),flush=True)
    print('connection formula relative discrepancy:',mp.nstr(abs((h[0]-h0)/h0),10),flush=True)
    print('1/pi^2 identity absolute discrepancy:',mp.nstr(abs(h0-rhs),10),flush=True)
    print()

if __name__=='__main__':
    run(-mp.mpf(1)/80**3,(29,693,5418),[1,-59,221,-325,221,-59],128*mp.sqrt(5)/mp.pi**2)
    run(-mp.mpf(3)**6/4**6,(45,549,1930),[1,-5,15,-21,15,-5],384/mp.pi**2)
    # Positive z: take the limiting branch from the upper half-plane.
    run(mp.mpf(3)**6/5**6,(9,126,532),[1,-6,24,-39,31,-11],375/(4*mp.pi**2))
