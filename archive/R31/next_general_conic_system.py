#!/usr/bin/env python3
"""Prepare, but DO NOT solve, an open chart of the general conic equations."""
import json
from pathlib import Path
import sympy as sp

X,Y,c,ell,eta=sp.symbols('X Y c ell eta')
A3,B3,C3,A4,B4,C4,A5,B5,C5=sp.symbols('A3 B3 C3 A4 B4 C4 A5 B5 C5')
forms=[X*Y,c*(X-Y)*(X-ell*Y),
       A3*X**2+B3*X*Y+C3*Y**2,
       A4*X**2+B4*X*Y+C4*Y**2,
       A5*X**2+B5*X*Y+C5*Y**2]
identity=sp.Poly(sp.expand(sum(f**5 for f in forms)-5*eta*sp.prod(forms)),X,Y)
coefficients=[identity.coeff_monomial(X**(10-i)*Y**i) for i in range(11)]
assert sp.expand(sum(coefficients[i]*X**(10-i)*Y**i for i in range(11))-identity.as_expr())==0
matrix=sp.Matrix([[0,1,0],[c,-c*(1+ell),c*ell],[A3,B3,C3]])
assert sp.expand(matrix.det()-c*(ell*A3-C3))==0
sylvester=sp.Matrix([[0,1,0,0],[0,0,1,0],[c,-c*(1+ell),c*ell,0],[0,c,-c*(1+ell),c*ell]])
assert sp.expand(sylvester.det()-c**2*ell)==0
assert sp.expand(sp.discriminant(forms[1].subs(Y,1),X)-c**2*(ell-1)**2)==0
data={
 'status':'initial equations prepared and identities checked; classification NOT performed',
 'variables':[str(t) for t in [c,ell,A3,B3,C3,A4,B4,C4,A5,B5,C5,eta]],
 'forms':[str(f) for f in forms],
 'coefficient_equations':[{'monomial':str(X**(10-i)*Y**i),'polynomial':str(coefficients[i])} for i in range(11)],
 'open_condition':'c*ell*(ell-1)*(ell*A3-C3) != 0',
 'base_parameter':'eta=(k*s^5-1)/(5*s^6), k!=0, to impose at the descent step',
 'scope':'Only the chart with two squarefree coordinate forms with disjoint zeros, and the indicated rank minor, is parameterized. Tangency/shared-root boundary charts are not solved. No permutation-symmetry exclusion or component classification has yet been computed.',
 'next_completed_test':'Determine a component dominating eta outside the union of H translates of all nontrivial S5 fixed loci, or prove that this saturated open ideal is empty. Any resulting Chow descent is a separate step.'
}
Path(__file__).with_name('next_general_conic_system.json').write_text(json.dumps(data,indent=2)+'\n')
print('11 exact coefficient equations generated; initial chart checks passed; classification remains open.')
