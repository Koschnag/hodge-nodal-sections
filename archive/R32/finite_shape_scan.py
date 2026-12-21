#!/usr/bin/env python3
import itertools,json,time
from pathlib import Path
P=7
inv=lambda a:pow(a%P,-1,P)
def conv(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%P
 return c
def ppow(a,n):
 b=[1]
 for _ in range(n):b=conv(b,a)
 return b
def rref(a):
 a=[[v%P for v in row] for row in a];nr=len(a);nc=len(a[0]);piv=[];r=0
 for j in range(nc):
  k=next((k for k in range(r,nr) if a[k][j]),None)
  if k is None:continue
  a[r],a[k]=a[k],a[r];z=inv(a[r][j]);a[r]=[v*z%P for v in a[r]]
  for k in range(nr):
   if k!=r and a[k][j]:
    z=a[k][j];a[k]=[(a[k][i]-z*a[r][i])%P for i in range(nc)]
  piv.append(j);r+=1
  if r==nr:break
 return a,piv
def kernel(a):
 rr,pi=rref(a);n=len(a[0]);basis=[]
 for j in range(n):
  if j not in pi:
   v=[0]*n;v[j]=1
   for i,k in enumerate(pi):v[k]=-rr[i][j]%P
   basis.append(v)
 return basis
def matmul(a,b):return [[sum(x*y for x,y in zip(row,col))%P for col in zip(*b)] for row in a]
def matinv(a):
 n=len(a);aug=[row+[int(i==j) for j in range(n)] for i,row in enumerate(a)];rr,pi=rref(aug)
 assert pi[:n]==list(range(n));return [row[n:] for row in rr]
def preserve_veronese(T):
 a,b,c=T
 z=[a[0]*c[0]-b[0]**2,a[0]*c[1]+a[1]*c[0]-2*b[0]*b[1],a[0]*c[2]+a[2]*c[0]-2*b[0]*b[2],a[1]*c[1]-b[1]**2,a[1]*c[2]+a[2]*c[1]-2*b[1]*b[2],a[2]*c[2]-b[2]**2]
 z=[v%P for v in z]
 return z[0]==z[1]==z[4]==z[5]==0 and z[2]!=0 and (z[2]+z[3])%P==0
def stabilizer(forms):
 inds=next(inds for inds in itertools.combinations(range(5),3) if len(rref([forms[i] for i in inds])[1])==3)
 VI=matinv([forms[i] for i in inds]);out=[]
 for sig in itertools.permutations(range(5)):
  W=[forms[sig[i]] for i in range(5)];T=matmul(VI,[W[i] for i in inds])
  if matmul(forms,T)==W and preserve_veronese(T):out.append(sig)
 return out
def resultant(a,b):
 A=b[1]-a[1];B=b[2]-a[2]
 return (B*B-a[1]*A*B+a[2]*A*A)%P
def full_jacobian(forms,eta,c,ell):
 cols=[]
 for i in range(1,5):
  prod=[1]
  for j in range(5):
   if j!=i:prod=conv(prod,forms[j])
  q4=ppow(forms[i],4)
  h=[5*(q4[j]-eta*prod[j])%P for j in range(9)]
  variations=[[1,-1-ell,ell],[0,-c,c]] if i==1 else [[1,0,0],[0,1,0],[0,0,1]]
  cols.extend(conv(h,d) for d in variations)
 return [list(row) for row in zip(*cols)]
start=time.monotonic();counts={'ell_values':0,'raw_unordered_triples':0,'pairwise_disjoint_rank3_shapes':0,'rank_counts':{},'weights_with_all_nonzero':0,'smooth_eta_weight_points':0,'nonsymmetric_points':0,'invertible_fixed_eta_jacobian_points':0};points=[];lowrank=[]
f1=[0,1,0]
allquads=[[1,b,d] for b in range(P) for d in range(1,P) if (b*b-4*d)%P]
powers={tuple(f):ppow(f,5) for f in allquads}
for ell in range(2,P):
 counts['ell_values']+=1;f2=[1,-1-ell,ell];f2=[v%P for v in f2]
 pool=[f for f in allquads if resultant(f2,f)]
 for tail in itertools.combinations(pool,3):
  counts['raw_unordered_triples']+=1
  if any(not resultant(a,b) for a,b in itertools.combinations(tail,2)):continue
  if all(f[2]==ell for f in tail):continue
  counts['pairwise_disjoint_rank3_shapes']+=1
  forms=[f1,f2,*tail];ns=[ppow(f2,5),*(powers[tuple(f)] for f in tail)]
  prod=[1]
  for f in forms:prod=conv(prod,f)
  ns.append([-v%P for v in prod])
  B=[[column[i] for column in ns] for i in range(11) if i!=5]
  ks=kernel(B);rank=5-len(ks);counts['rank_counts'][rank]=counts['rank_counts'].get(rank,0)+1
  if not ks:continue
  if rank<=3:lowrank.append({'ell':ell,'tail':tail,'kernel':ks})
  # Enumerate projective kernel vectors exactly by first nonzero basis coefficient=1.
  for pivot in range(len(ks)):
   for rest in itertools.product(range(P),repeat=len(ks)-pivot-1):
    coefficients=[0]*pivot+[1]+list(rest)
    vec=[sum(a*k[j] for a,k in zip(coefficients,ks))%P for j in range(5)]
    lam1=-sum(ns[j][5]*vec[j] for j in range(5))%P
    lams=[lam1,*vec[:4]];mu=vec[4]
    if not mu or not all(lams):continue
    counts['weights_with_all_nonzero']+=1
    scale=inv(lam1);lams=[v*scale%P for v in lams];mu=mu*scale%P
    cs=[pow(v,5,P) for v in lams];actual=[[cs[i]*v%P for v in forms[i]] for i in range(5)]
    eta=mu*inv(5*__import__('math').prod(cs))%P
    assert all((sum(ppow(f,5)[i] for f in actual)-5*eta*__import__('functools').reduce(conv,actual,[1])[i])%P==0 for i in range(11))
    if pow(eta,5,P)==1:continue
    counts['smooth_eta_weight_points']+=1
    st=stabilizer(actual)
    Jr=len(rref(full_jacobian(actual,eta,cs[1],ell))[1])
    if Jr==11:counts['invertible_fixed_eta_jacobian_points']+=1
    if len(st)==1:counts['nonsymmetric_points']+=1
    rec={'matrix_rank':rank,'ell':ell,'shapes':forms,'lambdas':lams,'mu':mu,'scales':cs,'eta':eta,'forms':actual,'pure_S5_stabilizer':st,'fixed_eta_Jacobian_rank':Jr}
    points.append(rec)
    if len(st)==1:print('NONSYMMETRIC',rec,flush=True)
 print('ell done',ell,'elapsed',round(time.monotonic()-start,2),'counts',counts,flush=True)
# Independent exact checks of every retained point and the pair-resultant formula.
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy.polys.domains import GF
XX,YY=sp.symbols('XX YY')
for rec in points:
 fs=[a*XX*XX+b*XX*YY+c*YY*YY for a,b,c in rec['forms']]
 assert sp.Poly(sum(f**5 for f in fs)-5*rec['eta']*sp.prod(fs),XX,YY,modulus=P).is_zero
 assert all((b*b-4*a*c)%P for a,b,c in rec['forms'])
 for (a,b,c),(d,e,f) in itertools.combinations(rec['forms'],2):
  syl=sp.Matrix([[a,b,c,0],[0,a,b,c],[d,e,f,0],[0,d,e,f]])
  assert int(syl.det())%P
 assert DomainMatrix.from_Matrix(sp.Matrix(rec['forms'])).convert_to(GF(P)).rank()==3
 jac=full_jacobian(rec['forms'],rec['eta'],rec['scales'][1],rec['ell'])
 assert DomainMatrix.from_Matrix(sp.Matrix(jac)).convert_to(GF(P)).rank()==rec['fixed_eta_Jacobian_rank']==10
 # Exhibit an actual odd transposition fixing each curve; use SymPy linear algebra.
 sig=next(sig for sig in rec['pure_S5_stabilizer'] if sum(sig[i]!=i for i in range(5))==2)
 V=sp.Matrix(rec['forms'])
 inds=next(inds for inds in itertools.combinations(range(5),3) if int(V[list(inds),:].det())%P)
 TT=(V[list(inds),:].inv_mod(P)*V[[sig[i] for i in inds],:]).applyfunc(lambda x:int(x)%P)
 assert all(int(x)%P==0 for x in V*TT-V[list(sig),:])
 tt=TT*sp.Matrix([XX*XX,XX*YY,YY*YY])
 assert sp.Poly(sp.expand(tt[0]*tt[2]-tt[1]**2),XX,YY,modulus=P).is_zero
 rec['verified_transposition']=list(sig)
 rec['verified_conic_matrix']=[[int(z) for z in row] for row in TT.tolist()]
bb,cc,dd,ee=sp.symbols('bb cc dd ee')
Syl=sp.Matrix([[1,bb,cc,0],[0,1,bb,cc],[1,dd,ee,0],[0,1,dd,ee]])
assert sp.expand(Syl.det()-((ee-cc)**2-bb*(dd-bb)*(ee-cc)+cc*(dd-bb)**2))==0
assert counts['raw_unordered_triples']==14625
assert counts['pairwise_disjoint_rank3_shapes']==13197
assert counts['rank_counts']=={5:13099,4:92,3:6}
assert counts['weights_with_all_nonzero']==38
assert counts['smooth_eta_weight_points']==20
assert counts['nonsymmetric_points']==counts['invertible_fixed_eta_jacobian_points']==0
assert sum(rec['matrix_rank']==3 for rec in points)==18
result={'status':'all exhaustive finite-field and independent point checks passed','prime':P,'counts':counts,'points':points,'rank_at_most_3_shapes':lowrank,'seconds':time.monotonic()-start,'scope':'Exhaustive only in stated F7 rational monic-shape chart up to permutation of last3 coordinates. No characteristic-zero absence conclusion. Full monomial geometric stabilizers not tested here.'}
Path(__file__).with_name('finite_shape_scan_result.json').write_text(json.dumps(result,indent=2)+'\n')
print('DONE',counts,'seconds',time.monotonic()-start)
