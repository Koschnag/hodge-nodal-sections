#!/usr/bin/env python3
"""Scope checks only for the next six-variable chart; no elimination."""
import sympy as s
x,y,a,b,c,d,e,h=s.symbols('x y a b c d e h')
forms=[x*y,x*x+b*x*y+y*y,x*x+a*x*y+y*y,
       x*x+c*x*y+d*y*y,x*x+e*x*y+h*y*y]
coeff=lambda f,j:s.Poly(s.expand(f),x,y).coeff_monomial(x**(10-j)*y**j)
M=s.Matrix([[coeff(f**5,j) for f in forms] for j in range(3)])
D=d-1+2*c*c-2*c*(a+b)+2*a*b
H=h-1+2*e*e-2*e*(a+b)+2*a*b
assert s.expand(M[:,1:4].det()-25*(a-b)*D)==0
reduced=M[2,:]-2*(a+b)*M[1,:]-(5-10*a*b)*M[0,:]
assert all(s.expand(z)==0 for z in reduced-s.Matrix([[0,0,0,5*D,5*H]]))
P=s.prod(forms)
assert coeff(P,0)==0
assert coeff(P,1)==1
assert s.expand(coeff(P,2)-a-b-c-e)==0
assert s.expand(H-D-(h-d+2*(e-c)*(e+c-a-b)))==0
print('PASS: next-chart determinant, three-row identity, product coefficients, and boundary reduction are exact.')
print('No saturation or emptiness result for this six-variable chart is asserted.')
