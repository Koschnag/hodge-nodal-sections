#!/usr/bin/env python3
"""R31: verify both boundary charts directly in the original quintic."""
import json
from pathlib import Path
import sympy as sp

S,T,Z,U,a,c,eta = sp.symbols('S T Z U a c eta')
z=[(S-c*Z)/2,(S+c*Z)/2,(T+Z)/2,(T-Z)/2,-a*T]
original=16*(sum(x**5 for x in z)-5*eta*sp.prod(z))
r,alpha,tau,u,v,w=sp.symbols('r alpha tau u v w')
F=S**5+10*r*S**3*Z**2+5*r**2*S*Z**4+(1-16*alpha)*T**5+10*T**3*Z**2+5*T*Z**4+5*tau*T*(S**2-r*Z**2)*(T**2-Z**2)
assert sp.expand(original-F.subs({r:c**2,alpha:a**5,tau:eta*a}))==0
Q=Z**2+u*S**2+v*S*T+w*T**2
quotient,remainder=sp.div(F,Q,Z)
assert sp.expand(F-Q*quotient-remainder)==0
assert sp.degree(remainder,Z)==0
coeffs=[sp.Poly(remainder,S,T).coeff_monomial(S**(5-i)*T**i) for i in range(6)]
assert sp.expand(coeffs[0]-(5*(r*u)**2-10*r*u+1))==0
assert sp.expand(coeffs[-1]-(1-16*alpha-10*w+5*w**2+5*tau*r*w*(1+w)))==0
assert sp.expand((eta*a)**5/a**5-eta**5)==0

# Missing projective chart: invariant plane equation S+aT=0, z5 free.
z2=[(-a*T-c*Z)/2,(-a*T+c*Z)/2,(T+Z)/2,(T-Z)/2,U]
original2=16*(sum(x**5 for x in z2)-5*eta*sp.prod(z2))
F2=(1-a**5)*T**5+10*(1-a**3*c**2)*T**3*Z**2+5*(1-a*c**4)*T*Z**4+16*U**5-5*eta*U*(a**2*T**2-c**2*Z**2)*(T**2-Z**2)
assert sp.expand(original2-F2)==0
Q2=Z**2+u*T**2+v*T*U+w*U**2
quotient2,remainder2=sp.div(F2,Q2,Z)
assert sp.expand(F2-Q2*quotient2-remainder2)==0
assert sp.expand(sp.Poly(remainder2,T,U).coeff_monomial(U**5)-(16-5*eta*c**2*w**2))==0
out={
 'status':'all exact assertions passed',
 'boundary_coefficients':[str(sp.factor(x)) for x in coeffs],
 'boundary_parameter_relation':'eta^5=tau^5/alpha',
 'projective_chart_U5':'16-5*eta*c^2*w^2',
 'scope':'Original-coordinate checks only; classification is certified separately.'
}
Path(__file__).with_name('original_coordinates_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
