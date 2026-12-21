#!/usr/bin/env python3
"""Connect R38's two exclusion lemmas to the exact, unchanged R37 input.

This verifies the rank-pivot reconstruction and new factor implications.
It does NOT decide the remaining fourteen-equation saturation.  The two
lemma proofs and their independent exact verifiers are shipped separately.
"""
from pathlib import Path
import hashlib
import json
import platform
import sympy as s

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'inputs' / 'r37_next_even_fixed_system.json'
SOURCE_SHA = '43b1b3e8f80510754a728d826c3fb4e43ba24d0c71814632973a2a9e784b924c'
x,y,a,b,c,d,e,h = s.symbols('x y a b c d e h')
symbols = {str(v):v for v in (x,y,a,b,c,d,e,h)}
checks = []

def check(name, condition):
    assert bool(condition), name
    checks.append(name)

def equal(name, left, right=0):
    check(name, s.Poly(s.expand(left-right), x,y,a,b,c,d,e,h, domain=s.QQ).is_zero)

def parse(expression):
    return s.sympify(expression, locals=symbols)

def column(form):
    p = s.Poly(s.expand(form), x,y)
    return s.Matrix([p.coeff_monomial(x**(10-j)*y**j) for j in range(11)])

raw = SOURCE.read_bytes()
check('immutable_source_sha256', hashlib.sha256(raw).hexdigest() == SOURCE_SHA)
old = json.loads(raw)
forms = [x*x+a*y*y, x*x+b*x*y+y*y, x*x-b*x*y+y*y,
         x*x+c*x*y+d*y*y, x*x+e*x*y+h*y*y]
for i, form in enumerate(forms):
    equal('source_form_'+str(i), form, parse(old['forms'][i]))
check('pivot_rows', old['pivot_rows'] == [0,1,2,3])
check('pivot_columns', old['pivot_columns'] == [0,1,2,3])
check('remaining_rows', old['remaining_rows'] == list(range(4,11)))
check('old_factor_count', len(old['nonzero_factors']) == 21)
check('fourteen_equations', len(old['seven_power_equations']) == len(old['seven_product_equations']) == 7)
M = s.Matrix.hstack(*(column(g**5) for g in forms))
P = column(s.prod(forms))
J = M[:4,:4]
delta = 500*b*c*(a-2*b*b-1)*(b*b-c*c-2*d+2)
equal('determinant_reconstructed', J.det(method='domain-ge'), delta)
equal('stored_delta', parse(old['delta']), delta)
relation = s.Matrix(list(map(parse, old['power_relation_coefficients'])))
particular = s.Matrix(list(map(parse, old['particular_product_coefficients_numerators'])))
equal('relation_last_coefficient', relation[4], delta)
equal('product_last_numerator', particular[4], 0)
equal('particular_denominator', parse(old['particular_product_coefficients_denominator']), delta)
for row in range(11):
    pure_expected = 0 if row < 4 else parse(old['seven_power_equations'][row-4])
    product_expected = 0 if row < 4 else parse(old['seven_product_equations'][row-4])
    equal('power_residual_'+str(row), (M*relation)[row], pure_expected)
    equal('product_residual_'+str(row), (delta*P-M*particular)[row], product_expected)
equal('open_pivot', parse(old['nonzero_factors'][0]), delta)
for i in range(4):
    equal('open_cramer_'+str(i), parse(old['nonzero_factors'][i+1]), -relation[i])
equal('previous_c_plus_e_factor', parse(old['nonzero_factors'][20]), c+e)

# These are polynomial identities in the input, rather than extra hypotheses.
gamma = c*c+2*d-e*e-2*h
equal('last_relation_factorization', relation[3],
      -500*b*e*(a-2*b*b-1)*(b*b-e*e-2*h+2))
equal('pair_relation_difference', relation[1]-relation[2],
      500*c*e*(a-2*b*b-1)*gamma)
equal('last_relation_at_e_zero', relation[3].subs(e,0), 0)
odd_head = s.Matrix([[1,1],[4*d+2*c*c,4*h+2*e*e]])
equal('last_odd_head_minor', odd_head.det(), -2*gamma)

new = json.loads(raw)
new['status'] = 'OPEN, PREPARED ONLY: complement c+e!=0, h-d!=0 and gamma!=0; the full remaining saturation has NOT been solved'
new['nonzero_factors'] = old['nonzero_factors'] + [str(h-d), str(gamma)]
new['additional_nonzero_factors'] = ['c + e', str(h-d), str(gamma)]
new['additional_factor_justification'] = [
    'c+e: prior R37 exclusion, with its explicitly stated R34 dependencies.',
    'h-d: R38 equal-outer lemma excludes h=d and c+e!=0 under pairwise distinct form lines, r3*r4!=0 in a power relation and product-span. No pivot is used in this lemma.',
    'gamma=c^2+2*d-e^2-2*h: on the original pivot, full support forces e!=0. The stored relation satisfies r1-r2=500*c*e*(a-2*b^2-1)*gamma. Thus gamma=0 would make the last two nonzero odd vectors dependent; R38 excludes this when h!=d. The h=d case was excluded separately. This factor implication is stated only on the current pivot.'
]
new['next_test'] = ('Determine over QQ the saturation of the unchanged fourteen-equation ideal '
    'by all twenty-three listed nonzero factors. Supply a complete exact emptiness certificate '
    'or an exactly verified admissible characteristic-zero point/component. The full remaining '
    'six-parameter complement remains OPEN; R38 excludes only two additional branches.')
new['coverage_limit'] = ('Only the monic six-parameter even-fixed family on delta*(c+e)*(h-d)*gamma!=0. '
    'Other pivot charts, coefficient-boundary charts and the general seven-parameter configuration '
    'remain open. The equal-outer and dependent-odd-vector lemmas themselves need no pivot; '
    'the inference gamma!=0 here uses the specified original pivot.')
new['previous_source_input'] = old.get('source_input')
new['source_input'] = {
    'relative_path':'inputs/r37_next_even_fixed_system.json', 'sha256':SOURCE_SHA,
    'equations_unchanged':True, 'previous_open_factor_count':21, 'new_open_factor_count':23,
    'date':'2026-12-06'
}
new['new_exclusions'] = {
    'equal_outer':'(I6 + <h-d>) : S21^infinity = (1)',
    'zero_gamma':'(I6 + <c^2+2*d-e^2-2*h>) : S21^infinity = (1)',
    'qualification':'These are consequences of the complete branch proofs and the Nullstellensatz. No full I6 saturation Groebner basis or global I6 Bezout certificate is claimed.'
}
for key in ['seven_power_equations','seven_product_equations','forms','power_relation_coefficients',
            'particular_product_coefficients_numerators','delta','pivot_rows','pivot_columns']:
    check('unchanged_'+key, new[key] == old[key])
check('all_twenty_one_previous_factors_preserved', new['nonzero_factors'][:21] == old['nonzero_factors'])
check('new_factor_count', len(new['nonzero_factors']) == 23)
equal('new_equal_outer_factor', parse(new['nonzero_factors'][21]), h-d)
equal('new_gamma_factor', parse(new['nonzero_factors'][22]), gamma)
output = ROOT / 'next_even_fixed_system.json'
output.write_text(json.dumps(new, indent=2, ensure_ascii=False)+'\n')
certificate = {
    'date':'2026-12-06', 'status':'all exact assertions passed',
    'python_version':platform.python_version(), 'sympy_version':s.__version__,
    'source_sha256':SOURCE_SHA, 'output_sha256':hashlib.sha256(output.read_bytes()).hexdigest(),
    'checks_passed':len(checks), 'checks':checks,
    'equation_count':14, 'old_factor_count':21, 'new_factor_count':23,
    'relation_factorization':str(s.factor(relation[3])),
    'relation_difference_factorization':str(s.factor(relation[1]-relation[2])),
    'logical_dependencies':['R38 equal-outer proof', 'R38 dependent-odd-vector proof', 'Nullstellensatz for the saturation conclusions'],
    'limits':'The 14-equation system is preserved, not solved. Assertion counts are reproducibility details, not a proof of the general Hodge conjecture.'
}
(ROOT/'preparation_certificate.json').write_text(json.dumps(certificate, indent=2, ensure_ascii=False)+'\n')
print(f'PASS: {len(checks)} exact assertions; input preserved, two new factors attached.')
print('Fourteen equations, twenty-three nonzero factors. Remaining saturation OPEN.')
