"""Find smaller exact certificates by bounded-degree rational linear algebra."""
from pathlib import Path
import json,time
import sympy as z
from sympy.polys.matrices import DomainMatrix
C,p,s=z.symbols('C p s');variables=(C,p,s)
alpha=s*(s*s-2*p)/4
beta=alpha+2-C-z.Rational(3,2)*s
tau=(beta+2-C)/2
necessary=[2+2*alpha*(2-beta)-C*s-2*s*s+2*p,
           beta*beta+20*beta+30-C*C-20*C*tau-30*(s*tau-p),
           beta+2-C*(s*tau-p)-2*((s*s-p)*tau-s*p),
           1-(s**3-2*s*p)*tau+(s*s-p)*p]
scales=[8,16,8,8]
target_expr=[(p-s+1)*(p+s-3),(s-2)*(p-s+1),s*(s-2)**3*(s*s+2*s+4),
             8*C*s+32*p-s**4+2*s**3+4*s*s-40*s+32]
data={'generators':[str(z.expand(scale*f)) for scale,f in zip(scales,necessary)],
      'certificates':[{'target':str(z.expand(t))} for t in target_expr]}
gens=[z.Poly(z.sympify(g),*variables) for g in data['generators']]
targets=[z.Poly(z.sympify(g['target']),*variables) for g in data['certificates']]
def monomials(bound):
    return [(i,j,k) for i in range(bound+1) for j in range(bound+1-i) for k in range(bound+1-i-j)]
started=time.monotonic()
for degree in range(7,14):
    columns=[(j,m) for j,g in enumerate(gens) for m in monomials(degree-g.total_degree())]
    rows=monomials(degree);ri={m:i for i,m in enumerate(rows)}
    entries={}
    for k,(j,m) in enumerate(columns):
        for n,coef in gens[j].terms():entries[(ri[tuple(a+b for a,b in zip(m,n))],k)]=coef
    for k,t in enumerate(targets):
        for m,coef in t.terms():entries[(ri[m],len(columns)+k)]=coef
    mat=z.MutableSparseMatrix(len(rows),len(columns)+len(targets),entries)
    dm=DomainMatrix.from_Matrix(mat).to_field()
    print('degree',degree,'shape',mat.shape,'start',round(time.monotonic()-started,3),flush=True)
    rr,pivots=dm.rref(method='FF')
    print('rank',len(pivots),'done',round(time.monotonic()-started,3),flush=True)
    if any(p>=len(columns) for p in pivots):continue
    rr=rr.to_Matrix();cert=[]
    for ti,target in enumerate(targets):
        coef=[z.S.Zero for _ in gens]
        for row,col in enumerate(pivots):
            scalar=rr[row,len(columns)+ti]
            if scalar:
                gi,mon=columns[col]
                coef[gi]+=scalar*z.prod(v**e for v,e in zip(variables,mon))
        assert z.Poly(sum(q*g.as_expr() for q,g in zip(coef,gens))-target.as_expr(),*variables).is_zero
        polys=[z.Poly(q,*variables) for q in coef]
        cert.append({'target':str(target.as_expr()),'multipliers':[str(q.as_expr()) for q in polys],
                     'multiplier_sparse_terms':[[{'exponents':list(mon),'coefficient':str(value)} for mon,value in q.terms()] for q in polys],
                     'multiplier_term_counts':[len(q.terms()) for q in polys]})
    out={'status':'all four compact polynomial membership identities verified', 'generators':data['generators'],
         'scales_to_necessary_equations':scales,
         'substitutions':{'alpha':str(alpha),'beta':str(beta),'tau':str(tau)},
         'degree_bound':degree,'certificates':cert,'method':'bounded-degree rational linear algebra; exact expanded verification'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS: all four compact polynomial membership identities verified',round(time.monotonic()-started,3),flush=True)
    break
else:raise RuntimeError('No smaller certificate within the selected degree bound')
