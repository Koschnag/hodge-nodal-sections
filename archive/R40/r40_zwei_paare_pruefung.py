#!/usr/bin/env python3
"""R40 exact checks: two distinct fibres of mixed coefficient, no claim of Hodge solution."""
from pathlib import Path
import json, random
import sympy as sp

r=sp.symbols('r', integer=True, positive=True)
b,c,u,v,s,t=sp.symbols('b c u v s t')
# Quadrics q_{b,u},q_{b,v},q_{c,s},q_{c,t}; coefficient row k of degree 2r
# at x^(2r-k)y^k, for k=0,1,2,3.
col=lambda B,D: sp.Matrix([1,r*B,sp.binomial(r,2)*B**2+r*D,
                             sp.binomial(r,3)*B**3+r*(r-1)*B*D])
T=sp.Matrix.hstack(col(b,u),col(b,v),col(c,s),col(c,t))
# Symbolic r det; substitute binomials with polynomials first.
T=T.subs({sp.binomial(r,2):r*(r-1)/2,
          sp.binomial(r,3):r*(r-1)*(r-2)/6})
D=sp.factor(T.det())
expected=-r**3*(r-1)*(b-c)**2*(u-v)*(s-t)
assert sp.expand(D-expected)==0,(D,expected)

# Independent arithmetic by exact coefficients of actual binary forms.
x,y=sp.symbols('x y')
q=lambda B,D:x**2+B*x*y+D*y**2
subvals={b:-3,c:1,u:2,v:7,s:2,t:4}

def bareiss_det4(M):
    # exact integer permutation formula, independent of SymPy's determinant
    from itertools import permutations
    result=0
    for p in permutations(range(4)):
        inversions=sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
        term=1
        for i,j in enumerate(p):term*=int(M[i][j])
        result+=(-1 if inversions%2 else 1)*term
    return result

checks={}
for R in (4,5,6,7,8,11):
    F=[q(-3,2),q(-3,7),q(1,2),q(1,4)]
    mat=[[sp.expand(f**R).coeff(x,2*R-k).coeff(y,k) for f in F] for k in range(4)]
    computed=bareiss_det4(mat)
    predicted=int(expected.subs({r:R,**subvals}))
    assert computed==predicted and computed!=0,(R,computed,predicted)
    checks[str(R)]={'four_by_four_minor':computed,'formula':predicted}

# R38 original open checks. This is NOT a valid power-relation solution.
source=Path(__file__).parent/'next_general_system.json'
data=json.loads(source.read_text())
vals=dict(zip((sp.Symbol(v) for v in data['variables']),(2,-3,7,1,2,1,4)))
open_checks=[('delta',data['delta'])]
open_checks += [(f'discriminant_{j}',e) for j,e in enumerate(data['discriminants'])]
open_checks += [(f'resultant_{k}',e) for k,e in data['homogeneous_resultants'].items()]
open_checks += [(f'R37_{k}',e) for k,e in data['r37_involution_invariants'].items()]
assert len(open_checks)==46
verified={}
for k,form in open_checks:
    value=sp.sympify(form).subs(vals)
    assert value.is_Rational and value!=0,(k,value)
    verified[k]=str(value)

F=[x*y,(x-y)*(x-2*y),q(-3,7),q(1,2),q(1,4)]
M=sp.Matrix([[sp.expand(f**5).coeff(x,10-i).coeff(y,i) for f in F] for i in range(11)])
minor=M.extract([0,1,2,3],[1,2,3,4]).det()
assert M.rank()==5 and minor==-80000
out={'theorem':'two pairs mixed coefficients => independence for exponent >= 4',
     'symbolic_determinant':str(D),'six_exact_power_checks':checks,
     'r38_example':{'parameters':{str(k):str(v) for k,v in vals.items()},
                    'all_46_geometric_open_factors_nonzero':True,
                    'delta':verified['delta'],'original_fifth_power_rank':5,
                    'four_by_four_minor':str(minor)},
     'number_of_symbolic_determinant_assertions':1,
     'limitations':'No certificate for the generic saturated ideal I7:S50^infinity.'}
(Path(__file__).parent/'r40_pruefergebnisse.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('R40 PASS; symbolic determinant, 6 exact independent integer determinants, 46 nonzero R38 geometric factors, rank=5, minor=-80000')
