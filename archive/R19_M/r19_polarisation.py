#!/usr/bin/env python3
"""Exact rational jet Gram identity and the missing AG coefficient.

Analytic input: the two isotropy identities proved in R18 by the YY/Pluecker
construction. The accompanying R19 note derives the norm ODE and fixes its
constant at the logarithmic Frobenius point. No fitted periods are used.
"""
import json
from pathlib import Path
import sympy as s

z,T,P,u3,u4=s.symbols('z T P u3 u4')
Q=s.Rational
op=s.expand(T**5-z*s.prod(T+Q(j,6) for j in range(1,6)))
a=[s.cancel(-op.coeff(T,j)/op.coeff(T,5)) for j in range(5)]
D=lambda f:s.cancel(z*s.diff(f,z))
K=1/(1-z)
assert s.cancel(Q(5,2)*D(K)-a[4]*K)==0
B=s.zeros(5)
B[0,4]=B[4,0]=K
B[1,3]=B[3,1]=-K
B[2,2]=K
B[1,4]=B[4,1]=-Q(3,2)*D(K)
B[2,3]=B[3,2]=D(K)/2
B[2,4]=B[4,2]=s.cancel(-Q(3,2)*D(D(K))+Q(3,2)*a[4]*D(K)+a[3]*K)
B[3,3]=s.cancel(D(D(K))/2-B[2,4])
B[3,4]=B[4,3]=D(B[3,3])/2
B[4,4]=s.cancel(D(B[3,4])-sum(a[j]*B[3,j] for j in range(5)))
A=s.zeros(5)
for j in range(4):A[j+1,j]=1
for j in range(5):A[j,4]=a[j]
res=(z*B.diff(z)-A.T*B-B*A).applyfunc(s.cancel)
assert res==s.zeros(5)
J0=s.zeros(5)
for j in range(5):J0[j,4-j]=(-1)**j
assert B.subs(z,0)==J0
J=s.Matrix([[Q(16,3)*P**4,0,-5*P**2,0,1],
 [0,5*P**2,0,-1,0],[-5*P**2,0,1,0,0],
 [0,-1,0,0,0],[1,0,0,0,0]])
N=s.zeros(5)
for j in range(4):N[j+1,j]=1
assert N.T*J+J*N==s.zeros(5)
phase=sum((((s.I*P)**j/s.factorial(j))*N**j for j in range(1,5)),s.eye(5))
assert (phase.T*J*phase-J).applyfunc(s.expand)==s.zeros(5)
z11=-Q(3,4)**6
c=Q(1930,384)
known_norm=s.factor(c*c*K.subs(z,z11))
assert known_norm==Q(193,9)
u=s.Matrix([1/P**2,0,-Q(5,6),u3,u4])
expression=s.expand((u.T*J*u)[0])
assert not expression.has(u3)
last=s.solve(expression-known_norm,u4)
assert last==[Q(85,24)*P**2]
out={'status':'all_exact_checks_passed',
 'norm_function':'1/(1-z)',
 'jet_Gram_differential_residual':[[str(res[i,j]) for j in range(5)] for i in range(5)],
 'jet_Gram_at_zero_is_antidiagonal':True,
 'phase_change_exp_i_pi_N_preserves_J':True,
 'z11':str(z11),'P_leading_coefficient':str(c),'norm_at_candidate':str(known_norm),
 'general_norm_after_first_three_coefficients':str(expression),
 'forced_fourth_coefficient':str(last[0]),
 'scope':'Exact algebra following the written norm derivation; it does not by itself establish the first four shifted coefficients.'}
Path(__file__).with_name('r19_polarisation_zertifikat.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
