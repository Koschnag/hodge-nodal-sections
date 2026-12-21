#!/usr/bin/env python3
import json,sympy as s,time,hashlib
from pathlib import Path
ROOT=Path(__file__).parent
SRC=ROOT.parent/'root_analysis'/'generic_symmetric_system.json'
S,p=s.symbols('S p');loc={'S':S,'p':p}
data=json.loads(SRC.read_text())
N=s.sympify(data['pure_numerator'],locals=loc)
G=s.cancel(N/(2*(-S+p+1)))
assert s.Poly(G,S,p).total_degree()==6
R=max((s.sympify(z['poly'],locals=loc) for z in data['resultant_factors']),key=lambda z:s.Poly(z,S,p).total_degree())
assert s.Poly(R,S,p).total_degree()==21
print('degrees',s.Poly(G,S,p).total_degree(),s.Poly(R,S,p).total_degree(),flush=True)
t=time.time();gcd=s.gcd(s.Poly(G,S,p),s.Poly(R,S,p)).as_expr()
print('GCD',gcd,'seconds',time.time()-t,flush=True)
out={'source_sha256':hashlib.sha256(SRC.read_bytes()).hexdigest(),'variables':['S','p'],'G':str(G),'R21':str(R),'gcd':str(gcd),'degrees':[6,21],'bezout_upper_bound_affine_distinct_pairs':126,'scope':'Assuming the parent derivation of necessary G=R21=0 on the stated generic open chart, gcd1 gives at most126 geometric (S,p) pairs. No existence or saturation claim.'}
(ROOT/'generic_plane_elimination.json').write_text(json.dumps(out,indent=2)+'\n')
t=time.time();res=s.resultant(G,R,S)
print('RESULTANT degree',s.degree(res,p),'seconds',time.time()-t,flush=True)
t=time.time();fac=s.factor_list(res,p)
print('FACTORS',[(s.degree(f,p),n) for f,n in fac[1]],'seconds',time.time()-t,flush=True)
out.update({'resultant_eliminate_S':str(res),'resultant_degree_p':int(s.degree(res,p)), 'resultant_constant':str(fac[0]), 'resultant_factors':[{'poly':str(f),'power':int(n),'degree':int(s.degree(f,p))} for f,n in fac[1]]})
(ROOT/'generic_plane_elimination.json').write_text(json.dumps(out,indent=2)+'\n')
print('saved',flush=True)
