import itertools,json
from pathlib import Path
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy.polys.domains import GF

P=7
X,Y=sp.symbols('X Y')
ell,b3,d3,b4,d4,b5,d5=vars=sp.symbols('ell b3 d3 b4 d4 b5 d5')
forms=[X*Y,(X-Y)*(X-ell*Y),X**2+b3*X*Y+d3*Y**2,X**2+b4*X*Y+d4*Y**2,X**2+b5*X*Y+d5*Y**2]
columns=[sp.Poly(f**5,X,Y) for f in forms[1:]]+[sp.Poly(-sp.prod(forms),X,Y)]
rows=[i for i in range(11) if i!=5]
B=sp.Matrix([[p.coeff_monomial(X**(10-i)*Y**i) for p in columns] for i in rows])
DB=[B.diff(v) for v in vars]

def rank(a,p=P):return DomainMatrix.from_Matrix(sp.Matrix(a)).convert_to(GF(p)).rank()
def red(A,p=P):return A.applyfunc(lambda x:int(x)%p)
data=json.loads(Path(__file__).with_name('r32_f7_rank3_reference.json').read_text())
results=[]
for rec in data:
 point=[rec['ell']]+[x for f in rec['tail'] for x in f[1:]]
 sub=dict(zip(vars,point));V=B.subs(sub)
 pr,pc=next((r,c) for r in itertools.combinations(range(10),3) for c in itertools.combinations(range(5),3) if V[list(r),list(c)].det()%P)
 rr=[i for i in range(10) if i not in pr];cc=[i for i in range(5) if i not in pc]
 A=V[list(pr),list(pc)];Ai=A.inv_mod(P);U=V[list(pr),cc];W=V[rr,list(pc)]
 deriv=[]
 for Db in DB:
  D=Db.subs(sub)
  S=red(D[rr,cc]-D[rr,list(pc)]*Ai*U-W*Ai*D[list(pr),cc]+W*Ai*D[list(pr),list(pc)]*Ai*U)
  deriv.append(list(S))
 J=sp.Matrix.hstack(*map(sp.Matrix,deriv))
 dets=[int(V[list(pr)+[i],list(pc)+[j]].det()) for i in rr for j in cc]
 assert all(d%P==0 for d in dets)
 a=int(A.det())%P
 J=red(a*J)
 rhs=sp.Matrix([-(d//P)%P for d in dets])
 rk=rank(J);aug=rank(J.row_join(rhs))
 assert rk==aug==7
 out={'point':point,'pivot_rows':pr,'pivot_columns':pc,'det_A_mod7':a,'Jacobian_rank':rk,'augmented_lift_rank':aug,'rhs_mod7':list(rhs),'Jacobian_mod7':J.tolist()}
 print(json.dumps(out,default=int),flush=True)
 results.append(out)
assert len(results)==6
Path(__file__).with_name('local_rank_lift_result.json').write_text(json.dumps(results,default=int,indent=2)+'\n')
