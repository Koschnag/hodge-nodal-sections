"""Intrinsic even conics at the X_10 mark. Polynomial coefficient data only."""
import sympy as sp
from itertools import combinations
u,v,z=sp.symbols("u v z")
d,A,B,C,D,g20,g11,g02=sp.symbols("d A B C D g20 g11 g02")
G=A*u+B*v
I=C*u+D*v
Q=g20*u**2+g11*u*v+g02*v**2
even=(2*(1+d**6)*Q**3 + (30*(u**2+d**4*v**2)-10*d**2*G*I)*Q**2
      + (30*(u**4+d**2*v**4)+10*(d**2*u**2+v**2)*G*I)*Q
      + 2*u**6+2*v**6+G**6+I**6-10*u**2*v**2*G*I)
coords=[u+z,u-z,v+d*z,v-d*z,G,I]
F=sum(w**6 for w in coords)-10*sp.prod(coords)
# Both the universal identity and the rank check are independent of lifting software.
coeffs=sp.Poly(F,z)
assert all(coeffs.nth(k)==0 for k in [1,3,5])
assert sp.expand(sum(coeffs.nth(2*i)*Q**i for i in range(4))-even)==0
variables=[d,A,B,C,D,g20,g11,g02]
seed=[2,13,7,15,8,1,3,13]
point=dict(zip(variables,seed))
assert sp.Poly(even.subs(point),u,v,modulus=17).is_zero
def binary_coeffs(f):
    b=sp.Poly(f,u,v,modulus=17)
    return [int(b.coeff_monomial(u**(6-i)*v**i))%17 for i in range(7)]
J=sp.Matrix([binary_coeffs(sp.diff(even,x).subs(point)) for x in variables[1:]]).T
det=int(J.det())%17
assert det!=0
print("fixed d mark",seed,"Jacobian determinant mod17",det)
