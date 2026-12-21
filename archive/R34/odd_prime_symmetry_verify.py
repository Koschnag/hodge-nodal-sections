#!/usr/bin/env python3
"""Exact Fourier coefficient certificate for a five-cycle shape orbit."""
import json
from pathlib import Path
import sympy as s
x,y,a,b,c=s.symbols('x y a b c')
F=s.Poly((a*x*x+b*x*y+c*y*y)**5,x,y)
C=[s.factor(F.coeff_monomial(x**(10-j)*y**j)) for j in range(11)]
assert C[0]==a**5 and C[10]==c**5
assert C[1]==5*a**4*b and C[9]==5*b*c**4
assert C[2]==5*a**3*(a*c+2*b*b)
assert C[7]==10*b*c*c*(2*a*c+b*b)
assert C[3]==10*a*a*b*(2*a*c+b*b)
assert C[8]==5*c**3*(a*c+2*b*b)
assert s.expand(2*(a*c+2*b*b)-(2*a*c+b*b))==3*b*b
# If b=0, all five residue classes still contain a nonzero coefficient.
for residue in range(5):
 vals=[s.factor(C[j].subs(b,0)) for j in range(11) if j%5==residue]
 assert any(v!=0 for v in vals)
out={'status':'all exact Fourier coefficient assertions passed',
 'coefficients_by_y_degree':[str(v) for v in C],
 'conclusion':'If a*c is nonzero, the five forms obtained by a primitive fifth-root rotation of x have independent fifth powers. Thus a rank-four pure-power configuration with ten distinct roots admits no order-five shape automorphism.',
 'order_three_reason':'An order-three PGL2 element has three distinct eigenspaces on binary quadratics. Only the xy eigenform is squarefree; an order-three permutation of five forms fixes at least two of them, impossible for distinct squarefree form lines.',
 'scope':'Characteristic zero. This proves an obstruction for odd-prime shape symmetries, not absence of configurations with trivial stabilizer.'}
Path(__file__).with_name('odd_prime_symmetry_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: all five Fourier classes occur; order-five shape orbit has pure-power rank five.')
