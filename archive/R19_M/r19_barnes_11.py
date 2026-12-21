#!/usr/bin/env python3
"""Exact marked Barnes bridge for the negative sextic parameter, row 11.

The contour argument is in r19_barnes_11.md. Symbolic coefficients are exact;
the two final series comparisons are numerical and prove no special zero.
"""
from __future__ import annotations

import json
from math import factorial
from pathlib import Path
import sympy as s
import mpmath as mp

Q=s.Rational
P=s.symbols('P', positive=True)
rt=s.sqrt(3); I=s.I; ze=(1+I*rt)/2
ratios=[Q(1,12),Q(9,4),Q(16,3),Q(9,4),Q(1,12)]
b=[5,7,-2,2]
# q_m*kappa_m/kappa_2; the alpha contribution is 23 and sum(b)=12.
weights=[s.simplify((35 if m==2 else 0)
          -2*(-1)**m*ratios[m]*sum(b[j]*ze**((2-m)*j) for j in range(4)))
         for m in range(5)]
t=s.symbols('t'); poly=t; cts=[rt,rt/3,0,-rt/3,-rt]; cs=[]
for k in range(5):
    cs.append(s.simplify(sum(weights[m]*(poly.subs(t,cts[m])
                  +(I if k==0 else 0)) for m in range(5))*P**k/factorial(k)))
    poly=s.expand((1+t*t)*s.diff(poly,t))
assert cs==[-9*I,-9*P,12*I*P**2,9*P**3,-36*I*P**4]
bf=[1,0,-5*P**2,0,Q(16,3)*P**4]
bc=[s.simplify(sum(bf[k]*cs[j-k] for k in range(j+1))) for j in range(5)]
# lambda=-t has argument -pi on the specified ray. G(-eps,-t)
# equals exp(i*pi*eps) H(-eps,t), H using (-1)^n*t^(n+x).
signed=[s.simplify(sum(bc[k]*(I*P)**(j-k)/factorial(j-k)
                       for k in range(j+1))) for j in range(5)]
assert signed==[-9*I,0,Q(105,2)*I*P**2,0,-Q(939,8)*I*P**4]
period_weights=[s.simplify((-1)**j*signed[4-j]/(18*P**2)) for j in range(5)]
assert period_weights==[-Q(313,48)*I*P**2,0,Q(35,12)*I,0,-I/(2*P**2)]
J=s.Matrix([[Q(16,3)*P**4,0,-5*P**2,0,1],
            [0,5*P**2,0,-1,0],[-5*P**2,0,1,0,0],
            [0,-1,0,0,0],[1,0,0,0,0]])
eta=s.Matrix([1/P**2,0,-Q(5,6),0,Q(85,24)*P**2])
assert list(J*eta)==[Q(313,24)*P**2,0,-Q(35,6),0,1/P**2]
norm=s.simplify((eta.T*J*eta)[0])
assert norm==Q(193,9)
assert Q(54,4)*norm==Q(579,2)

def h_series(tval, count):
    hs=[mp.mpf(0) for _ in range(5)]
    dhs=[mp.mpf(0) for _ in range(5)]
    term=mp.mpf(1)
    for n in range(count):
        if n:
            term *= -tval*mp.fprod(range(6*n-5,6*n+1))/mp.mpf(n)**6
        logs=[mp.mpf(0)]+[(mp.mpf(6)**k*mp.polygamma(k-1,6*n+1)
               -6*mp.polygamma(k-1,n+1)+(mp.log(tval) if k==1 else 0))
               /factorial(k) for k in range(1,5)]
        cs=[mp.mpf(1)]
        for j in range(1,5):
            cs.append(mp.fsum(k*logs[k]*cs[j-k] for k in range(1,j+1))/j)
        for j in range(5):
            hs[j]+=term*cs[j]
            dhs[j]+=term*(n*cs[j]+(cs[j-1] if j else 0))
    return hs,dhs

def r_value(hs):
    return 24*hs[4]-140*mp.pi**2*hs[2]+313*mp.pi**4*hs[0]

def marked_period(rho):
    psi=rho*mp.exp(mp.pi*mp.j/6)
    tau=3*mp.gamma(mp.mpf(1)/3)**6/(4*mp.pi**3)
    ds=[tau**2/18,tau,mp.mpf(16)/3,8/tau,4/(3*tau**2)]
    ze=mp.exp(mp.pi*mp.j/3)
    total=mp.mpc(0)
    for m in range(5):
        a=mp.mpf(m+1)/6
        bs=[a+mp.mpf(k)/6 for k in range(1,6) if m+k+1!=6]
        f=psi**m*mp.hyper([a]*5,bs,-rho**6)
        q=(35 if m==2 else 0)-2*(-1)**m*ds[m]*sum(b[j]*ze**((2-m)*j) for j in range(4))
        total+=q*f
    return total

with mp.workdps(70):
    rho=mp.mpf(2); psi=rho*mp.exp(mp.pi*mp.j/6)
    hs,_=h_series((6*rho)**(-6),150)
    barnes=-mp.j*r_value(hs)/(48*mp.pi**2*psi)
    original=marked_period(rho)
    difference=abs(barnes-original)
    assert abs(original)>mp.mpf('1e-6')
    assert difference<mp.mpf('1e-55')
    hs0,dhs0=h_series(mp.mpf(8)**(-6),250)
    numerical={
        'working_decimal_digits':70,
        'nonzero_comparison_rho_2':mp.nstr(original,25),
        'barnes_comparison_absolute_difference':mp.nstr(difference,12),
        'candidate_R11_absolute':mp.nstr(abs(r_value(hs0)),12),
        'candidate_theta_R11_absolute':mp.nstr(abs(r_value(dhs0)),12),
        'status':'Floating point cross-check, not an exact zero proof.'
    }

out={'exact_checks_passed':True,
     'scope':'Exact coefficient and polarization algebra supporting the written contour proof.',
     'weights':[str(x) for x in weights],
     'cotangent_coefficients':[str(x) for x in cs],
     'after_B_factor':[str(x) for x in bc],
     'after_phase_correction':[str(x) for x in signed],
     'period_coefficients_H0_to_H4':[str(x) for x in period_weights],
     'J_eta':[str(x) for x in J*eta],
     'eta_norm':str(norm), 'geometric_vector_norm':'579/2',
     'numerical_cross_check':numerical}
Path(__file__).with_name('r19_barnes_11_zertifikat.json').write_text(
    json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(out,indent=2,ensure_ascii=False))
