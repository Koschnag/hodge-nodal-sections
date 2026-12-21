#!/usr/bin/env python3
"""Exact coefficient certificate for a one-transposition shape involution.

No numerical sampling. The normalization and exhaustive case split are proved
in transposition_exclusion.md. This script checks their algebraic identities.
"""
import json
from pathlib import Path
import sympy as s

X, Y, B, e1, e2, e3, m, d, e = s.symbols('X Y B e1 e2 e3 m d e')
E = (X+Y)**5 + 10*B*X*Y*(X+Y)**3 + 5*B**2*X**2*Y**2*(X+Y)
Q = (X+Y)**2-B*X*Y
R = X**3+e1*X**2*Y+e2*X*Y**2+e3*Y**3
def apolar(H):
    return s.expand(e3*s.diff(H,X,3)-e2*s.diff(H,X,2,Y)
                    +e1*s.diff(H,X,Y,2)-s.diff(H,Y,3))
def coefficients(H):
    return [s.expand(H).coeff(X,2-j).coeff(Y,j) for j in range(3)]
A = [s.factor(z/30) for z in coefficients(apolar(E))]
C = [s.factor(z/6) for z in coefficients(apolar(Q*R))]
expected_A = [
    B**2*e1-B**2+6*B*e1-4*B*e2-6*B+2*e1-2*e2+2*e3-2,
    2*(B**2*e1-B**2*e2+6*B*e1-6*B*e2+4*B*e3-4*B+2*e1-2*e2+2*e3-2),
    -B**2*e2+B**2*e3+4*B*e1-6*B*e2+6*B*e3+2*e1-2*e2+2*e3-2]
assert all(s.expand(a-b)==0 for a,b in zip(A,expected_A))
expected_C = [(2-B)*e1**2-e1*e2+(3*B-6)*e2+9*e3,
              2*(e1**2+3*e1*e3-e2**2-3*e2),
              (6-3*B)*e1*e3+(B-2)*e2**2+e1*e2-9*e3]
assert all(s.expand(a-b)==0 for a,b in zip(C,expected_C))

sub = {e1:m+d,e2:m-d,e3:1+e}
linear = [s.expand((A[0]+A[2]).subs(sub)),s.expand((A[1]/2).subs(sub))]
mat = s.Matrix([[s.diff(a,z) for z in (d,e)] for a in linear])
assert all(s.expand(a.subs({d:0,e:0}))==0 for a in linear)
det = s.factor(mat.det())
assert det == -2*B**3*(B+8)
remaining = s.factor(A[0].subs({e1:m,e2:m,e3:1}))
assert s.expand(remaining-B*((B+2)*m-B-6))==0
assert remaining.subs(B,-2)==8
generic_product = s.factor(C[0].subs({e1:(B+6)/(B+2),e2:(B+6)/(B+2),e3:1}))
assert generic_product == 2*B**2*(B+8)/(B+2)**2

exception = {B:-8,e1:s.Rational(1,3)+6*d/5,
             e2:s.Rational(1,3)-4*d/5,e3:1+6*d/5}
assert all(s.expand(a.subs(exception))==0 for a in A)
exc_C = [s.factor(c.subs(exception)) for c in C]
expected_exc = [128*d*(9*d+25)/75,256*d*(3*d+5)/75,128*d*(21*d+25)/75]
assert all(s.expand(a-b)==0 for a,b in zip(exc_C,expected_exc))
# The first minus 3/2 times the second is a nonzero constant times d.
assert s.expand(exc_C[0]-s.Rational(3,2)*exc_C[1]) == s.Rational(256,15)*d

k=s.sqrt(-2)
r=(-1+2*k)/3
rr=(-1-2*k)/3
beta=(1+11*k)/2
gamma=(1-11*k)/2
R0=s.expand(R.subs({e1:s.Rational(1,3),e2:s.Rational(1,3),e3:1}))
assert s.expand(R0-(X+Y)*(X+r*Y)*(X+rr*Y))==0
assert s.expand(E.subs(B,-8)-beta*(X+r*Y)**5-gamma*(X+rr*Y)**5)==0
assert s.expand(beta*gamma)==s.Rational(243,4)

# Independent exact ideal calculation, with B inverted explicitly.
z=s.symbols('z')
G=s.groebner(A+C+[B*z-1],z,e3,e2,e1,B,domain=s.QQ)
assert list(G)==[z+s.Rational(1,8),e3-1,e2-s.Rational(1,3),e1-s.Rational(1,3),B+8]
out={'status':'all exact assertions passed','field':'QQ and QQ(sqrt(-2))',
     'apolar_E_over_30':list(map(str,A)), 'apolar_product_over_6':list(map(str,C)),
     'generic_determinant':str(det),'generic_product_obstruction':str(generic_product),
     'exception_product_equations':list(map(str,exc_C)),
     'saturated_groebner_basis':list(map(str,G)),
     'exception_relation_has_zero_coefficient_at':'(X+Y)^5',
     'claim':'full five-support is impossible for this involution type'}
Path(__file__).with_name('transposition_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
