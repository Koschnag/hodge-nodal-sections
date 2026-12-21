"""Independent exact checks of every retained pure-power dependency."""
import json,itertools,sys
from pathlib import Path
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy.polys.domains import GF
root=Path(__file__).parent
x,y=sp.symbols('x y')
cert=[]
for p in (list(map(int,sys.argv[1:])) or [7,11,13,17]):
 d=json.loads((root/f'lowrank_scan_{p}.json').read_text())
 assert d['prime']==p
 seen=set();count_product=0;count4=0;count5=0
 for rec in d['points']:
  ell=rec['ell'];tail=rec['tail'];rel=rec['pure_relation']
  key=(ell,*[tuple(f) for f in tail]);assert key not in seen;seen.add(key)
  fs=[x*y,(x-y)*(x-ell*y)]+[a*x*x+b*x*y+c*y*y for a,b,c in tail]
  coeffs=[[int(sp.Poly(f,x,y).coeff_monomial(z)) for z in [x*x,x*y,y*y]] for f in fs]
  assert all((b*b-4*a*c)%p for a,b,c in coeffs)
  for (a,b,c),(dd,e,f) in itertools.combinations(coeffs,2):
   syl=sp.Matrix([[a,b,c,0],[0,a,b,c],[dd,e,f,0],[0,dd,e,f]])
   assert int(syl.det())%p
  rank=lambda m:DomainMatrix.from_Matrix(sp.Matrix(m)).convert_to(GF(p)).rank()
  assert rank(coeffs)==3
  powers=[sp.Poly(f**5,x,y,modulus=p) for f in fs]
  mon=[x**(10-i)*y**i for i in range(11)]
  A=sp.Matrix([[power.coeff_monomial(m) for power in powers] for m in mon])
  assert rank(A)==4
  assert all(int(z)%p==0 for z in A*sp.Matrix(rel))
  assert sum(v!=0 for v in rel)==rec['support']
  count4+=rec['support']==4;count5+=rec['support']==5
  prod=sp.Poly(sp.prod(fs),x,y,modulus=p)
  M=A.row_join(sp.Matrix([prod.coeff_monomial(m) for m in mon]))
  assert (rank(M)==4)==rec['product_in_span']
  count_product+=rec['product_in_span']
 assert len(seen)==d['counts']['pure_power_dependent']
 assert count4==d['counts']['pure_support4']
 assert count5==d['counts']['pure_fullsupport5']
 assert count_product==d['counts']['rank3_product_shapes']
 assert d['counts']['support5']==0
 cert.append({'prime':p,'verified_dependencies':len(seen),'counts':d['counts']})
 print('PASS',p,d['counts'],flush=True)
out={'status':'all independent exact retained-point checks passed','primes':cert,
 'scope':'C++ enumeration exhausts only stated rational Fp shape charts. Python independently verifies every retained pure-power dependency, its support, open conditions, and product-span membership. No characteristic-zero absence conclusion.'}
if len(cert)==4:
 old=json.loads((root/'r32_f7_rank3_reference.json').read_text())
 new=json.loads((root/'lowrank_scan_7.json').read_text())
 assert {(p['ell'],str(p['tail']))for p in new['points'] if p['product_in_span']}=={(p['ell'],str(p['tail']))for p in old}
 out['F7_agrees_with_R32']=True
 (root/'lowrank_scan_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
