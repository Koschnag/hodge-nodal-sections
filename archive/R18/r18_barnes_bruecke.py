"""Exact coefficient audit and one numerical check of the R18 Barnes bridge.

The exact part checks gamma reductions and the coefficient identity in the
accompanying proof.  The analytic Barnes-contour argument is written in the
note, not machine-formalized.  The final numerical check is not a zero proof.
"""
import json
from math import factorial
from pathlib import Path
import sympy as s
import mpmath as mp

Q=s.Rational
P,G=s.symbols('P G', positive=True)  # pi, Gamma(1/3)
rt=s.sqrt(3); I=s.I; ze=Q(1,2)+I*rt/2
gammas={
    Q(1,6):2**(-Q(1,3))*rt*G**2/s.sqrt(P), Q(1,3):G,
    Q(1,2):s.sqrt(P), Q(2,3):2*P/(rt*G),
    Q(5,6):2**Q(4,3)*P**Q(3,2)/(rt*G**2), s.Integer(1):s.Integer(1)
}
def gam(r):
    return gammas[r] if r<=1 else (r-1)*gam(r-1)

tau=3*G**6/(4*P**3)
ds=[tau**2/18,tau,Q(16,3),8/tau,4/(3*tau**2)]
kappas=[]
for m in range(5):
    a=Q(m+1,6)
    bs=[a+Q(k,6) for k in range(1,6) if a+Q(k,6)!=1]
    kappas.append(s.simplify(s.prod(gam(b) for b in bs)/gam(a)**5))
assert s.simplify(kappas[2]-2/(9*s.sqrt(3*P)))==0
ratios=[s.simplify(ds[m]*kappas[m]/kappas[2]) for m in range(5)]
assert ratios==[Q(1,12),Q(9,4),Q(16,3),Q(9,4),Q(1,12)]
b=[28,20,-7,10]
qm=[(208 if m==2 else 0)-2*(-1)**m*ds[m]
    *sum(b[j]*ze**((2-m)*j) for j in range(4)) for m in range(5)]
weights=[s.simplify(qm[m]*kappas[m]/kappas[2]) for m in range(5)]
cts=[rt,rt/3,0,-rt/3,-rt]
t=s.symbols('t'); poly=t; coeffs=[]
for k in range(5):
    coeffs.append(s.simplify(sum(weights[m]*(poly.subs(t,cts[m])
                    +(I if k==0 else 0)) for m in range(5))*P**k/factorial(k)))
    poly=s.expand((1+t*t)*s.diff(poly,t))
assert coeffs==[-18*I,0,24*I*P**2,0,-120*I*P**4]
bf=[1,0,-5*P**2,0,Q(16,3)*P**4]
bc=[s.simplify(sum(bf[k]*coeffs[j-k] for k in range(j+1))) for j in range(5)]
assert bc==[-18*I,0,114*I*P**2,0,-336*I*P**4]

# The constant normalization and the claimed AG implication are exact algebra.
common=s.simplify(rt/(4*P**Q(3,2))*kappas[2])
assert common==1/(18*P**2)
J=s.zeros(5)
J[0,0]=Q(16,3)*P**4
J[0,2]=J[2,0]=-5*P**2
J[0,4]=J[4,0]=1
J[1,1]=5*P**2
J[1,3]=J[3,1]=-1
J[2,2]=1
Z3=s.symbols('Z3')
invA=[1,0,-Q(5,2)*P**2,70*Z3,-Q(11,24)*P**4]
change=s.Matrix(5,5,lambda i,j:invA[i-j] if i>=j else 0)
J0=s.zeros(5)
for j in range(5):
    J0[j,4-j]=(-1)**j
assert (change.T*J0*change-J).applyfunc(s.expand)==s.zeros(5)
eta=s.Matrix([1/P**2,0,-Q(4,3),0,Q(20,3)*P**2])
assert list(J*eta)==[Q(56,3)*P**2,0,-Q(19,3),0,1/P**2]

def series_g_and_theta(lam, count):
    """Ordinary Taylor coefficients in x of G(x,lambda); numerical only."""
    gs=[mp.mpf(0) for _ in range(5)]
    ts=[mp.mpf(0) for _ in range(5)]
    term=mp.mpf(1)
    for n in range(count):
        if n:
            term*=lam*mp.fprod(range(6*n-5,6*n+1))/mp.mpf(n)**6
        logs=[mp.mpf(0)]+[(mp.mpf(6)**k*mp.polygamma(k-1,6*n+1)
                -6*mp.polygamma(k-1,n+1)+(mp.log(lam) if k==1 else 0))
                /factorial(k) for k in range(1,5)]
        cs=[mp.mpf(1)]
        for j in range(1,5):
            cs.append(mp.fsum(k*logs[k]*cs[j-k] for k in range(1,j+1))/j)
        for j in range(5):
            gs[j]+=term*cs[j]
            ts[j]+=term*(n*cs[j]+(cs[j-1] if j else 0))
    return gs,ts

def r_value(gs):
    return 3*gs[4]-19*mp.pi**2*gs[2]+56*mp.pi**4*gs[0]

def old_period_at(psi):
    tau=3*mp.gamma(mp.mpf(1)/3)**6/(4*mp.pi**3)
    ds=[tau**2/18,tau,mp.mpf(16)/3,8/tau,4/(3*tau**2)]
    ze=mp.exp(mp.pi*mp.j/3)
    total=mp.mpc(0)
    for m in range(5):
        a=mp.mpf(m+1)/6
        bs=[a+mp.mpf(k)/6 for k in range(1,6) if m+k+1!=6]
        f=psi**m*mp.conj(mp.hyper([a]*5,bs,psi**6))
        q=(208 if m==2 else 0)-2*(-1)**m*ds[m]*sum(b[j]*ze**((2-m)*j) for j in range(4))
        total+=q*f
    return total

with mp.workdps(65):
    psi=mp.mpf(2)
    gs,ts=series_g_and_theta(1/(6*psi)**6,90)
    barnes=-mp.j*r_value(gs)/(3*mp.pi**2*psi)
    original=old_period_at(psi)
    mismatch=abs(barnes-original)
    assert mismatch<mp.mpf('1e-55')
    gs0,ts0=series_g_and_theta(mp.mpf('0.000001'),100)
    r0=r_value(gs0);tr0=r_value(ts0)
    independent={
        'working_decimal_digits':65, 'series_terms_at_lambda_1e_6':100,
        'nonzero_comparison_psi_2_original':mp.nstr(original,25),
        'nonzero_comparison_psi_2_barnes':mp.nstr(barnes,25),
        'comparison_absolute_difference':mp.nstr(mismatch,12),
        'candidate_R_absolute':mp.nstr(abs(r0),12),
        'candidate_theta_R_absolute':mp.nstr(abs(tr0),12),
        'status':'Floating point cross-check only; no interval enclosure or exact zero proof.'
    }

out={'exact_checks_passed':True,
     'gamma_ratios_d_kappa_over_kappa2':[str(x) for x in ratios],
     'trigonometric_weights':[str(x) for x in weights],
     'trigonometric_coefficients':[str(x) for x in coeffs],
     'after_B_factor_coefficients':[str(x) for x in bc],
     'normalization_common':str(common),
     'AG_polarization_product':[str(x) for x in J*eta],
     'numerical_cross_check':independent}
Path(__file__).with_name('r18_barnes_bruecke_zertifikat.json').write_text(
    json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(out,indent=2,ensure_ascii=False))
