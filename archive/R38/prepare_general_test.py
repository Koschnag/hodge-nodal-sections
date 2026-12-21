#!/usr/bin/env python3
"""Verify the unchanged general equations and attach the proved R38 coverage.

Exact rational polynomial arithmetic, no point search or ideal saturation.
The Wronskian coverage proof is separately written and independently checked.
"""
from pathlib import Path
from itertools import combinations, permutations
import ast
import hashlib
import json
import platform
import sympy as s
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

ROOT=Path(__file__).resolve().parent
source=ROOT/'inputs/r37_general_system.json'
source_sha='14f82bde2b2654ae2dbe810f113645c72d4d9e3b442aff2a11a8c27ba9a7ee3e'
raw=source.read_bytes()
data=json.loads(raw)
R,ell,b2,d2,b3,d3,b4,d4=ring('ell,b2,d2,b3,d3,b4,d4',QQ)
symbols=dict(zip(['ell','b2','d2','b3','d3','b4','d4'],R.gens))
checks=[]

def check(name,value):
    assert bool(value),name
    checks.append(name)

def parse(expression):
    def walk(node):
        if isinstance(node,ast.Constant) and isinstance(node.value,int):
            return R.ground_new(QQ(node.value))
        if isinstance(node,ast.Name):
            return symbols[node.id]
        if isinstance(node,ast.UnaryOp):
            value=walk(node.operand)
            if isinstance(node.op,ast.USub): return -value
            if isinstance(node.op,ast.UAdd): return value
        if isinstance(node,ast.BinOp):
            left=walk(node.left)
            if isinstance(node.op,ast.Pow):
                assert isinstance(node.right,ast.Constant)
                assert isinstance(node.right.value,int) and node.right.value>=0
                return left**node.right.value
            right=walk(node.right)
            if isinstance(node.op,ast.Add): return left+right
            if isinstance(node.op,ast.Sub): return left-right
            if isinstance(node.op,ast.Mult): return left*right
            if isinstance(node.op,ast.Div):
                assert len(right)==1 and (0,)*7 in right
                return left/right[(0,)*7]
        raise ValueError('unsupported polynomial syntax')
    return walk(ast.parse(expression,mode='eval').body)

def convolution(left,right):
    out=[R.zero for _ in range(len(left)+len(right)-1)]
    for i,u in enumerate(left):
        for j,v in enumerate(right): out[i+j]+=u*v
    return out

def power(f,n):
    out=[R.one]
    for _ in range(n): out=convolution(out,f)
    return out

def determinant(A):
    n=len(A)
    out=R.zero
    for perm in permutations(range(n)):
        value=R.one if sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n))%2==0 else -R.one
        for i in range(n): value*=A[i][perm[i]]
        out+=value
    return out

check('immutable_source_sha256',hashlib.sha256(raw).hexdigest()==source_sha)
check('seven_variables',data['variables']==list(symbols))
check('standard_rows',data['pivot_rows']==[0,1,2])
check('standard_columns',data['pivot_columns']==[1,2,3])
remaining=[3,4,6,7,8,9,10]
check('seven_remaining_rows',data['remaining_rows']==remaining)
check('fourteen_equations',len(data['seven_power_equations'])==len(data['seven_product_equations'])==7)
check('fifty_open_entries',len(data['nonzero_factors'])==50)
abc=[(R.zero,R.one,R.zero),(R.one,-ell-R.one,ell),
     (R.one,b2,d2),(R.one,b3,d3),(R.one,b4,d4)]
columns=[power(list(f),5) for f in abc]
M=[[columns[i][j] for i in range(5)] for j in range(11)]
P=[R.one]
for f in abc: P=convolution(P,list(f))
delta=determinant([[M[row][col] for col in [1,2,3]] for row in [0,1,2]])
check('standard_minor_reconstructed',delta==parse(data['delta']))
beta=[-ell-R.one,b2,b3]
ends=[ell,d2,d3]
jet_formula=25*determinant([[R.one]*3,beta,[2*u*u+v for u,v in zip(beta,ends)]])
check('jet_minor_closed_formula',delta==jet_formula)
relation=list(map(parse,data['pure_relation_coefficients']))
particular=list(map(parse,data['particular_product_coefficients_numerators']))
check('relation_pivot_coefficient',relation[4]==delta)
check('particular_last_numerator',particular[4]==0)
check('particular_denominator',parse(data['particular_product_coefficients_denominator'])==delta)
for row in range(11):
    pure=sum((M[row][col]*relation[col] for col in range(5)),R.zero)
    prod=delta*P[row]-sum((M[row][col]*particular[col] for col in range(5)),R.zero)
    if row in remaining:
        j=remaining.index(row)
        pure_expected=parse(data['seven_power_equations'][j])
        product_expected=parse(data['seven_product_equations'][j])
    else:
        pure_expected=product_expected=R.zero
    check('pure_reconstruction_row_'+str(row),pure==pure_expected)
    check('product_reconstruction_row_'+str(row),prod==product_expected)
for i in range(5):
    check('full_relation_open_factor_'+str(i),parse(data['nonzero_factors'][i])==relation[i])
disc=[B*B-4*A*C for A,B,C in abc]
polar=lambda f,g:f[1]*g[1]-2*(f[0]*g[2]+f[2]*g[0])
resultants={}
for i,j in combinations(range(5),2):
    A,B,C=abc[i];D,E,F=abc[j]
    resultants[str(i)+str(j)]=(A*F-C*D)**2-(A*E-B*D)*(B*F-C*E)
for i in range(5):
    check('discriminant_'+str(i),disc[i]==parse(data['discriminants'][i]))
for key,val in resultants.items():
    check('resultant_'+key,val==parse(data['homogeneous_resultants'][key]))
invariants={}
for i in range(5):
    for j,k in combinations([v for v in range(5) if v!=i],2):
        label=f'{i};{j}{k}'
        invariants[label]=polar(abc[i],abc[j])**2*disc[k]-polar(abc[i],abc[k])**2*disc[j]
        check('prior_invariant_'+label,invariants[label]==parse(data['r37_involution_invariants'][label]))
expected_open=relation+disc+list(resultants.values())+list(invariants.values())
for i,value in enumerate(expected_open):
    check('preserved_open_entry_'+str(i),value==parse(data['nonzero_factors'][i]))

new=json.loads(raw)
new['status']='OPEN EXISTENCE PROBLEM; R38 proves that this one standard chart covers every admissible configuration up to relabeling, projective coordinate change and individual scaling'
new['coverage']=('R38: among the ten distinct roots at least two have rank-three order-two jet evaluation on the four-dimensional fifth-power span. Choose one as a root of f0, orient it at y=0, normalize f0=xy and a root of f1 to x/y=1. The full-support relation makes every three-column minor in rows 0,1,2 nonzero. Consequently the displayed standard chart is sufficient for the entire target existence problem up to the stated equivalences; a preassigned labeling and coordinate system need not lie in this chart.')
new['next_test']=('Determine over QQ whether the saturation I7:S50^infinity of the SAME fourteen equations by ALL fifty stored nonzero entries is the unit ideal. Provide a complete exact unit certificate (possibly by a rigorously exhaustive case decomposition), or an exactly verified admissible characteristic-zero point/component. The R38 Wronskian theorem removes the previous obligation to solve another 119 row charts after exclusion of this chart. It does not decide the remaining ideal or the general Hodge conjecture.')
new['limits']=('This is a proved chart-coverage reduction, not a solution of the fourteen-equation ideal. The thirty R37 invariants retain their prior theorem as a dependency. A point or emptiness result here concerns the full-support rank-four quadratic-form ansatz only; the general Hodge conjecture and the downstream Chow and descent questions remain unproved.')
new['r38_coverage_certificate']={
    'date':'2026-12-06', 'field':'algebraically closed characteristic zero (or after scalar extension)',
    'wronskian_degree':28,'distinct_root_count':10,'minimum_weight_each_root':2,
    'minimum_weight_at_defective_second_jet':3,'maximum_defective_roots':8,
    'minimum_good_roots':2,'selected_rows':[0,1,2],'selected_columns':[1,2,3],
    'product_span_needed_for_coverage':False,'r37_invariants_needed_for_coverage':False,
    'source_input_sha256':source_sha,
    'historical_120_choices_retained_for_provenance':True
}
for key in ['variables','forms','seven_power_equations','seven_product_equations',
            'pure_relation_coefficients','particular_product_coefficients_numerators',
            'particular_product_coefficients_denominator','delta','nonzero_factors',
            'discriminants','homogeneous_resultants','r37_involution_invariants',
            'all_120_pivot_row_choices','pivot_rows','pivot_columns','remaining_rows']:
    check('unchanged_'+key,new[key]==data[key])
target=ROOT/'next_general_system.json'
target.write_text(json.dumps(new,indent=2,ensure_ascii=False)+'\n')
out={'research_date':'2026-12-06','status':'PASS','checks_passed':len(checks),
    'checks':checks,'input_sha256':source_sha,'output_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),
    'python_version':platform.python_version(),'sympy_version':s.__version__,
    'method':'Exact reconstruction over QQ by polynomial convolution, determinants and stored residual comparison; no saturation or solution search',
    'logical_coverage_proof':'hodge_r38_forschungsbericht.md and the three independent general_* proof notes',
    'limits':'Input verification and metadata preparation do not decide existence.'}
(ROOT/'general_preparation_certificate.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print(f'PASS: {len(checks)} exact checks; all fourteen equations and fifty open entries unchanged.')
print('One standard chart suffices up to the proved normalizations. Saturation remains OPEN.')
