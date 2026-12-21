#!/usr/bin/env python3
"""Verify all five low-degree p exclusions by direct rational identities.

No Groebner basis, resultant, or extended Euclidean algorithm is called.
The upstream necessity of G, R21, Qa and the even equations is documented
by their respective source derivations and independent verifiers.
"""
from pathlib import Path
import json, hashlib
import sympy as s
ROOT=Path(__file__).parent
BASE=ROOT.parent
S,p,a,t=s.symbols('S p a t')
LOC={'S':S,'p':p,'a':a,'t':t}
parse=lambda q:s.sympify(q,locals=LOC)

def primitive(expr,*vars):
    return s.Poly(expr,*vars,domain=s.QQ).primitive()[1].as_expr()

def rem(expr,modulus,theta):
    return s.rem(s.expand(expr),modulus,theta)

def equal(x,y,*vars):
    assert s.Poly(x-y,*vars,domain=s.QQ).is_zero

pc=json.loads((ROOT/'lowdegree_plane_certificates.json').read_text())
source=BASE/pc['source']
assert hashlib.sha256(source.read_bytes()).hexdigest()==pc['source_sha256']
data=json.loads(source.read_text())
G,R=parse(data['G']),parse(data['R21'])
assert len(pc['cases'])==5
H4=61*S**4+52*S**3-128*S*S-80*S+48
expected=[(p,S),(p-1,S*(S-2)*H4/61),
          (35*p*p+66*p+35,S-5*p-5),(p*p-6*p+1,S),
          (p*p+1,S**5+S**4*p+S**4-4*S**3*p-4*S*S*p+4*S*S-4*S-4*p-4)]
summary=[]
for case,(q,target) in zip(pc['cases'],expected):
    equal(parse(case['modulus']),q,p)
    equal(parse(case['target']),target,S,p)
    gens=[primitive(rem(F,q,p),S,p) for F in (G,R)]
    assert len(case['generators'])==2 and len(case['multipliers'])==2
    for lhs,rhs in zip(gens,map(parse,case['generators'])):equal(lhs,rhs,S,p)
    identity=sum(g*parse(mult) for g,mult in zip(gens,case['multipliers']))-target
    equal(rem(identity,q,p),0,S,p)
    print('PASS plane Bezout identity modulo',q,flush=True)
    summary.append({'branch':str(q),'target':str(target),'verified':True})

# The p^2+1 case forces A^3=0, hence A=0 at every geometric point.
F5=expected[4][1]
A=S*S-2*p
equal(rem(A**3-(S-p-1)*F5,p*p+1,p),0,S,p)
print('PASS: p^2+1 forces the forbidden A=S^2-2p to vanish.',flush=True)

uc=json.loads((ROOT/'lowdegree_even_certificates.json').read_text())
for name,digest in uc['sources'].items():
    assert hashlib.sha256((BASE/name).read_bytes()).hexdigest()==digest
edata=json.loads((BASE/'agent_audit/generic_even_system.json').read_text())
qdata=json.loads((BASE/'root_analysis/generic_symmetric_system.json').read_text())
evens=list(map(parse,edata['four_reduced_even_equations']))
Qa=s.together(parse(qdata['quotient_quad']).subs(t,-a)).as_numer_denom()[0]
assert len(uc['cases'])==2
for case in uc['cases']:
    theta=LOC[case['field_variable']]
    q=parse(case['modulus'])
    sub={LOC[key]:parse(value) for key,value in case['substitution'].items()}
    if case['name']=='q35':
        equal(q,35*p*p+66*p+35,p)
        assert sub=={S:5*p+5}
    elif case['name']=='p1_quartic':
        equal(q,H4,S)
        assert sub=={p:1}
    else:raise AssertionError('unexpected case')
    gens=[primitive(rem(F.subs(sub),q,theta),a,theta) for F in [Qa]+evens]
    assert len(case['generators'])==len(case['multipliers'])==5
    for lhs,rhs in zip(gens,map(parse,case['generators'])):equal(lhs,rhs,a,theta)
    identity=sum(g*parse(mult) for g,mult in zip(gens,case['multipliers']))-1
    equal(rem(identity,q,theta),0,a,theta)
    print('PASS direct unit identity:',case['name'],flush=True)
    summary.append({'branch':case['name'],'target':'1','verified':True,
                    'generators_used':case['generators_used']})

out={'status':'all five low-degree p branches excluded by direct rational identities',
     'plane_identities':summary[:5],
     'unit_identities':summary[5:],
     'exclusion_reasons':{
       'p=0':'forces S=0, excluded by h!=-d; no assumption p!=0 was used',
       'p^2-6p+1=0':'forces S=0 (also K=0), outside the generic open set',
       'p^2+1=0':'forces (S^2-2p)^3=0, hence A=0, outside the generic open set',
       '35p^2+66p+35=0':'forces S=5(p+1); Qa and necessary even equations have unit ideal',
       'p=1':'S=0 or S=2 are outside the generic open set; the remaining quartic branch has a unit identity'},
     'limits':'Only the five specified factors of the parent resultant. The two octic factors are handled separately.'}
(ROOT/'lowdegree_verification_summary.json').write_text(json.dumps(out,indent=2)+'\n')
print('All five low-degree resultant factors have been closed.',flush=True)
