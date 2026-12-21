#!/usr/bin/env python3
"""Verify the exact moment quotient against the established original 17^4 marking, both directions."""
import sympy as S,json,time,hashlib
from pathlib import Path
started=time.time();p=17
data=json.loads(Path("saturation-equations.json").read_text())
w,E,c,T,P,u,v=S.symbols("w E c T P u v");vs=[E,c,T,P,u,v];allvs=[w]+vs
eq=[S.sympify(q,locals={str(t):t for t in allvs}) for q in data["equations"]]
mom=[S.sympify(q,locals={str(t):t for t in allvs}) for q in data["moment_coefficients"]]
def compile(q):return S.Poly(q,*allvs).terms()
def ev(terms,values,m):
 total=0
 for exps,coef in terms:
  n,d=coef.as_numer_denom();term=int(n)%m*pow(int(d)%m,-1,m)%m
  for x,k in zip(values,exps):term=term*pow(x,k,m)%m
  total=(total+term)%m
 return total
terms=list(map(compile,eq));mt=list(map(compile,mom))
jt=[[compile(S.diff(q,x)) for x in vs] for q in eq]
mark=[4,1,8,6,5,3]
values=[pow(9,-1,p)]+mark
J=[[ev(q,values,p) for q in row] for row in jt]
def solve(A,y):
 n=len(y);A=[row[:]+[x] for row,x in zip(A,y)];det=1
 for j in range(n):
  k=next(k for k in range(j,n) if A[k][j]%p)
  if k!=j:A[k],A[j]=A[j],A[k];det=-det%p
  x=A[j][j]%p;det=det*x%p;iv=pow(x,-1,p);A[j]=[x*iv%p for x in A[j]]
  for k in range(n):
   if k==j:continue
   x=A[k][j];A[k]=[(a-x*b)%p for a,b in zip(A[k],A[j])]
 return [row[-1] for row in A],det
_,det=solve(J,[0]*6);assert det==5
qpoint=mark[:];lifts=[]
for n in range(1,4):
 m=p**n;M=m*p;vals=[pow(9,-1,M)]+qpoint
 residual=[ev(q,vals,M) for q in terms];assert all(x%m==0 for x in residual)
 diff,_=solve(J,[-(x//m)%p for x in residual])
 qpoint=[a+m*b for a,b in zip(qpoint,diff)]
 assert all(ev(q,[pow(9,-1,M)]+qpoint,M)==0 for q in terms)
 lifts.append({"modulus":M,"quotient_point":qpoint[:]})
M=p**4
a0,e0,d0,c0,g0,f0,i0,h0=[9,28698,11273,31910,66227,20522,18188,23823]
direct=[e0*pow(9,-1,M)%M,c0,d0*d0*pow(9,-1,M)%M,
        g0*i0*pow(81,-1,M)%M,(9*f0*pow(g0,-1,M)+9*h0*pow(i0,-1,M))%M,
        81*f0*h0*pow(g0*i0%M,-1,M)%M]
assert direct==qpoint,(direct,qpoint)
EE,cc,TT,PP,uu,vv=qpoint
def liftroot(initial,fun,deriv):
 root=initial
 for n in range(1,4):
  m=p**n;mm=m*p;err=fun(root)%mm;assert err%m==0
  correction=-(err//m)*pow(deriv(root)%p,-1,p)%p
  root+=m*correction
 assert fun(root)%M==0
 return root
rr=liftroot(15,lambda r:r*r-uu*r+vv,lambda r:2*r-uu)
ss=(uu-rr)%M
assert (ss*ss-uu*ss+vv)%M==0
SS=[ev(t,[pow(9,-1,M)]+qpoint,M) for t in mt]
XX=(SS[1]-ss*SS[0])*pow((rr-ss)%M,-1,M)%M
GG=liftroot(7,lambda G:pow(G,6)-XX,lambda G:6*pow(G,5))
II=PP*pow(GG,-1,M)%M
DD=liftroot(12,lambda D:D*D-TT,lambda D:2*D)
reconstructed=[9,9*EE%M,3*DD%M,cc,9*GG%M,rr*GG%M,9*II%M,ss*II%M]
expected=[a0,e0,d0,c0,g0,f0,i0,h0]
assert reconstructed==expected,(reconstructed,expected)
# Exact recurrence reconstruction of seven moments.
YY=pow(II,6,M)
assert all((XX*pow(rr,j,M)+YY*pow(ss,j,M)-SS[j])%M==0 for j in range(7))
result={"schema":"hodge.marked-quotient-roundtrip.v1","stage":"complete","elapsed_seconds":round(time.time()-started,3),
"p":p,"modulus":M,"fixed_w":"1/9","fixed_b":"1/3","quotient_order":["E","c","T","P","u","v"],
"jacobian_determinant_mod17":det,"quotient_lifts":lifts,
"original_marking":expected,"reconstructed_original":reconstructed,
"inverse_branches":{"r_mod17":15,"s_mod17":7,"G_mod17":7,"D_mod17":12},
"roundtrip_exact":True,"all_seven_moment_residuals_zero":True,
"claim_scope":"The open exact quotient contains the same marked component germ; no completed global primary decomposition or infinity membership asserted.",
"input_equations_sha256":hashlib.sha256(Path("saturation-equations.json").read_bytes()).hexdigest(),
"source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
Path("marked-quotient-roundtrip.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
print(json.dumps(result,sort_keys=True),flush=True)
