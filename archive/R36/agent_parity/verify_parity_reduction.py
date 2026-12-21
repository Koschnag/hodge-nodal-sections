#!/usr/bin/env python3
"""Exact polynomial checks for the R36 partial-reflection reductions.

This verifies identities over QQ.  Logical case splits and the endpoint
injectivity arguments are given in parity_reduction.md.  No finite-field
calculation or numerical evidence is used.
"""
from pathlib import Path
import json
import sympy as s

U,V,x,y,b,c,d,e,h,B,C,q=s.symbols('U V x y b c d e h B C q')

def E(t,a):
    S=U+t*V
    return s.expand(S**5+10*S**3*a**2*U*V+5*S*a**4*U**2*V**2)

def O(t,a):
    S=U+t*V
    return s.expand(5*a*S**4+10*a**3*S**2*U*V+a**5*U**2*V**2)

def coeffs(p,n):
    p=s.Poly(p,U,V)
    return [p.coeff_monomial(U**(n-i)*V**i) for i in range(n+1)]

def zero(p):
    assert s.expand(p)==0, s.factor(p)

for t,a in [(1,b),(d,c),(h,e)]:
    f=x*x+a*x*y+t*y*y
    zero(f**5-E(t,a).subs({U:x*x,V:y*y})-x*y*O(t,a).subs({U:x*x,V:y*y}))

Q=(U+V)**2-b*b*U*V
PE=s.expand(U*V*Q*((c+e)*U+(c*h+e*d)*V))
PO=s.expand(Q*((U+d*V)*(U+h*V)+c*e*U*V))
forms=[x*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,
       x*x+c*x*y+d*y*y,x*x+e*x*y+h*y*y]
zero(s.prod(forms)-PE.subs({U:x*x,V:y*y})-x*y*PO.subs({U:x*x,V:y*y}))
assert coeffs(PE,5)[0]==coeffs(PE,5)[5]==0
zero(coeffs(PE,5)[1]-(c+e))
zero(PE.subs(e,-c)-c*(h-d)*U*V**2*Q)

E1,Ed,Eh=E(1,b),E(d,c),E(h,e)
ee=[coeffs(F,5) for F in (E1,Ed,Eh)]
assert [z[0] for z in ee]==[1,1,1]
assert [z[-1] for z in ee]==[1,d**5,h**5]
even_delta=s.factor(s.det(s.Matrix([[ee[0][0],ee[1][0]],
                                    [ee[0][1],ee[1][1]]])))
zero(even_delta-5*(-2*b*b+2*c*c+d-1))

# Delta=0 and e=-c: subtract q1 times the leading even equation.
r1,r2,r3,r4=s.symbols('r1 r2 r3 r4')
q1=1+2*b*b
qd=d+2*c*c
qh=h+2*e*e
leading=r1+r2+r3+r4
next_even=q1*(r1+r2)+qd*r3+qh*r4
zero((next_even-q1*leading).subs(e,-c)
     -(qd-q1)*(r3+r4)-(h-d)*r4)

# Paired branch: compact coefficient lists after dividing odd parts by b,c.
def H(t,A):
    return s.expand(5*(U+t*V)**4+10*A*(U+t*V)**2*U*V+A*A*U*U*V*V)
H1,Hd=H(1,B),H(d,C)
hc1,hcd=coeffs(H1,4),coeffs(Hd,4)
assert hc1==[5,10*B+20,B**2+20*B+30,10*B+20,5]
assert hcd==[5,10*C+20*d,C**2+20*C*d+30*d**2,10*C*d**2+20*d**3,5*d**4]
paired_P=s.expand(((U+V)**2-B*U*V)*((U+d*V)**2-C*U*V))
pc=coeffs(paired_P,4)
assert pc[0]==1 and pc[4]==d*d
assert pc[1]==-B-C+2*d+2

pure_linear=C+2*d-B-2
product_linear=pc[1]-hc1[1]/5
shape_linear=B-d+1
zero(product_linear+pure_linear+4*shape_linear)
central=hc1[2]-hcd[2]
zero(central+16*(d-1)*shape_linear+10*(d*d-1)
     +pure_linear*(2*B+4+16*d+pure_linear))

# E1=Ed would imply identical paired shapes.  Formula for all even entries
# in terms of t and q=t+2*a²; its two cases are proved in the note.
t,A=s.symbols('t A')
Et=coeffs((U+t*V)**5+10*(U+t*V)**3*A*U*V+5*(U+t*V)*A*A*U*U*V*V,5)
Etq=[s.factor(z.subs(A,(q-t)/2)) for z in Et]
Etq_expected=[1,5*q,5*(q*q+10*q*t-3*t*t)/4,
              5*t*(q*q+10*q*t-3*t*t)/4,5*q*t**3,t**5]
for lhs,rhs in zip(Etq,Etq_expected):
    zero(lhs-rhs)
assert Etq[2].subs({t:1,q:0})==-s.Rational(15,4)
bezout=s.gcdex(d**3-1,d**5-1,d)
assert s.expand(bezout[0]*(d**3-1)+bezout[1]*(d**5-1)-(d-1))==0

# In the branch c=e=0 every odd coefficient except f0 comes from the
# difference f1^5-f2^5.  Row x9*y forces r1=r2; row x5*y5 then forces r0=0.
r0=s.symbols('r0')
pure=s.expand(sum(rr*f**5 for rr,f in zip([r0,r1,r2,r3,r4],forms)))
pure_c0=s.Poly(pure.subs({c:0,e:0}),x,y)
zero(pure_c0.coeff_monomial(x**9*y)-5*b*(r1-r2))
zero(pure_c0.coeff_monomial(x**5*y**5).subs(r2,r1)-r0)

# The remaining endpoint case d=h=1 has an explicit nonzero 5x5 minor
# whenever all five forms are pairwise nonproportional.
rows=[0,1,2,3,5]
unit_cols=[]
for f in forms:
    p=s.Poly((f.subs({d:1,h:1}))**5,x,y)
    unit_cols.append([p.coeff_monomial(x**(10-j)*y**j) for j in rows])
unit_minor=s.factor(s.Matrix.hstack(*(s.Matrix(z) for z in unit_cols)).det())
unit_minor_formula=-1000*b*(c*c-b*b)*(e*e-b*b)*(e-c)
zero(unit_minor-unit_minor_formula)

certificate={
  'status':'all exact identities verified over QQ',
  'conclusions':[
    'For a full-support fifth-power relation, the even span has dimension at most two.',
    'With product membership, if d^5 or h^5 differs from 1 then P_even=0, hence e=-c and c(h-d)=0.',
    'The entire e=-c branch is impossible under full support and pairwise nonproportional forms, including Delta=0.',
    'Consequently every admissible member of the partial-reflection family must satisfy d^5=h^5=1 and c+e!=0.'
  ],
  'even_coefficients_t_q':list(map(str,Etq)),
  'even_product':str(s.factor(PE)),
  'odd_product':str(s.factor(PO)),
  'paired_central_difference':str(central),
  'paired_identity':'K=-16*(d-1)*(B-d+1)-10*(d^2-1)-(C+2*d-B-2)*(2*B+4+16*d+C+2*d-B-2)',
  'gcd_certificate_d3_d5':list(map(str,bezout)),
  'd_h_equal_one_minor_rows':rows,
  'd_h_equal_one_minor':str(unit_minor),
  'limitations':'The remaining d^5=h^5=1, c+e!=0 branch is not decided by this script.'
}
Path(__file__).with_name('parity_certificate.json').write_text(json.dumps(certificate,indent=2)+'\n')
print('PASS: fifth-power parity decomposition and product decomposition.')
print('PASS: endpoint and Delta=0 elimination identities.')
print('PASS: paired central-coefficient Bezout identity; c=e=0 coefficient obstruction.')
print('PASS: equality of even paired powers reduces to identical shapes.')
print('PASS: d=h=1 has explicit nonzero pure-power minor under nonproportionality.')
print('Proved scope: full e=-c branch excluded; any remaining solution has d^5=h^5=1.')
