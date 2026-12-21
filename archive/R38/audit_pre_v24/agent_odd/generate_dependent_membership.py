#!/usr/bin/env python3
"""Generate bounded exact ideal certificates for the odd-dependent subcase.

Two small ideals in two variables only; no six-variable saturation.
The final verifier checks the saved identities without a Groebner call.
"""
from pathlib import Path
import json
import time
import sympy as z
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

ROOT=Path(__file__).resolve().parent
a,B,k=z.symbols('a B k')
even0=z.Matrix([1,5*a,10*a*a,10*a**3,5*a**4,a**5])
even1=z.Matrix([1,5+10*B,10+30*B+5*B*B,10+30*B+5*B*B,5+10*B,1])
F=z.Matrix([1,15*k,30*k*k,-30*k**3,-15*k**4,-k**5])
M=z.Matrix.hstack(even0,even1,F)
rows=[(0,1,2),(0,1,3),(0,1,4),(0,2,3)]
minors=[z.factor(M.extract(list(row),[0,1,2]).det()) for row in rows]

def generate(name,variables,substitution,target):
    expressions=[];denominators=[];contents=[]
    for m in minors:
        numerator,denominator=z.together(m.subs(substitution)).as_numer_denom()
        content,primitive=z.Poly(numerator,*variables,domain=z.QQ).primitive()
        expressions.append(primitive.as_expr())
        denominators.append(str(denominator));contents.append(str(content))
    R,*ring_variables=ring(','.join(map(str,variables)),QQ,order='grevlex')
    generators=[R.from_expr(f) for f in expressions]
    tr=R.from_expr(target)
    basis=[];rep=[]
    for i,f in enumerate(generators):
        basis.append(f.monic())
        rep.append([R.one/f.LC if j==i else R.zero for j in range(len(generators))])
    pairs={(i,j) for i in range(len(basis)) for j in range(i)}
    def lcm(u,v):return tuple(max(x,y) for x,y in zip(u,v))
    def difference(u,v):return tuple(x-y for x,y in zip(u,v))
    def monomial(u):return R.from_dict({u:QQ.one})
    count=0;started=time.monotonic()
    while pairs and tr.div(basis)[1]:
        i,j=min(pairs,key=lambda ij:(sum(lcm(basis[ij[0]].LM,basis[ij[1]].LM)),lcm(basis[ij[0]].LM,basis[ij[1]].LM)))
        pairs.remove((i,j));count+=1
        lm=lcm(basis[i].LM,basis[j].LM)
        if sum(lm)==sum(basis[i].LM)+sum(basis[j].LM):
            continue
        u=monomial(difference(lm,basis[i].LM));v=monomial(difference(lm,basis[j].LM))
        S=u*basis[i]-v*basis[j]
        quot,rem=S.div(basis)
        if not rem:
            continue
        coeff=[u*rep[i][ell]-v*rep[j][ell] for ell in range(len(generators))]
        for q,rr in zip(quot,rep):
            if q:coeff=[x-q*y for x,y in zip(coeff,rr)]
        lead=rem.LC
        rem=rem.monic();coeff=[x/lead for x in coeff]
        assert sum((u*f for u,f in zip(coeff,generators)),R.zero)==rem
        jnew=len(basis)
        pairs.update((jnew,i) for i in range(jnew))
        basis.append(rem);rep.append(coeff)
        if len(basis)>120 or time.monotonic()-started>45:
            raise RuntimeError('Bounded small-ideal generation limit reached')
    quotient,remainder=tr.div(basis)
    assert not remainder, (name,remainder)
    coefficients=[sum((q*rr[j] for q,rr in zip(quotient,rep)),R.zero) for j in range(len(generators))]
    assert sum((q*f for q,f in zip(coefficients,generators)),R.zero)==tr
    print(name,': PASS;',len(basis),'tracked polynomials;',count,'pairs;',round(time.monotonic()-started,3),'seconds',flush=True)
    return {'case':name,'variables':list(map(str,variables)),
            'substitution':{str(x):str(y) for x,y in substitution.items()},
            'minor_rows':[list(r) for r in rows],
            'denominators_after_substitution':denominators,
            'rational_contents':contents,
            'generators':list(map(str,expressions)),
            'target':str(target),'multipliers':[str(q.as_expr()) for q in coefficients],
            'term_counts':[len(q) for q in coefficients],
            'basis_entries_used':len(basis),'processed_pairs':count,
            'verification':'Exact polynomial identity checked over QQ'}

out={'date':'2026-12-06','status':'both exact polynomial memberships verified',
     'meaning':'The B=2 branch forces k^2=0; the a*k=1 branch forces B=0.',
     'cases':[generate('B=2',(a,k),{B:2},k*k),
              generate('a*k=1',(B,k),{a:1/k},B)]}
(ROOT/'dependent_membership.json').write_text(json.dumps(out,indent=2)+'\n')
