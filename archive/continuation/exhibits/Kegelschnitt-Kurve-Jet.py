"""Formal parametrization of the marked X10 conic curve by d=2+T over F17."""
import json
from hashlib import sha256
P=17
SEED=[9,2,2,1,12,3,15,6]
MISSING=[0,1,3,4,5,6,7]
def values(x,s,ordinary):
 a,e,d,c,g,f,i,h=x; L=s*s
 return [(a+(L+s if ordinary else 0))%P,(a+(L-s if ordinary else 0))%P,
         (e+d*s+c*L)%P,(e-d*s+c*L)%P,(g+f*L)%P,(i+h*L)%P]
def inverse(A):
 n=len(A)
 B=[[v%P for v in row]+[int(i==j) for j in range(n)] for i,row in enumerate(A)]
 for i in range(n):
  j=next(j for j in range(i,n) if B[j][i]);B[i],B[j]=B[j],B[i]
  v=pow(B[i][i],-1,P);B[i]=[x*v%P for x in B[i]]
  for j in range(n):
   if j!=i:
    c=B[j][i]; B[j]=[(v-c*w)%P for v,w in zip(B[j],B[i])]
 return [r[n:] for r in B]
class ValuesAt:
 def __init__(self,s,n):
  self.s=s; self.series=[[0]*n for _ in range(6)];self.gates=[]
  def gate(i,j):
   k=len(self.series);self.series.append([0]*n);self.gates.append((i,j,k));return k
  self.power=[]
  for i in range(6):
   square=gate(i,i);cube=gate(square,i);self.power.append(gate(cube,cube))
  self.prod=0
  for i in range(1,6):self.prod=gate(self.prod,i)
 def compute(self,n,coef):
  for i,v in enumerate(values(coef,self.s,n==0)):self.series[i][n]=v
  for i,j,k in self.gates:
   a,b=self.series[i],self.series[j]
   self.series[k][n]=sum(a[t]*b[n-t] for t in range(n+1))%P
  return (sum(self.series[i][n] for i in self.power)-10*self.series[self.prod][n])%P
def solve_series(N):
 samples=[ValuesAt(s,N) for s in range(7)]
 assert len({s.s**2%P for s in samples})==7
 rows=[]
 from math import prod
 for z in samples:
  qs=values(SEED,z.s,True)
  der=[(6*v**5-10*prod(qs[:j]+qs[j+1:]))%P for j,v in enumerate(qs)]
  rows.append([sum(x*y for x,y in zip(der,values([int(i==j) for i in range(8)],z.s,False)))%P for j in MISSING])
 I=inverse(rows);coefs=[SEED]
 assert all(z.compute(0,SEED)==0 for z in samples)
 for n in range(1,N):
  free=[0]*8;free[2]=int(n==1);err=[z.compute(n,free) for z in samples]
  for j,row in zip(MISSING,I):free[j]=-sum(x*y for x,y in zip(row,err))%P
  assert all(z.compute(n,free)==0 for z in samples)
  coefs.append(free)
 return coefs
def mul(x,y,N):return [sum(x[t]*y[i-t] for t in range(i+1))%P for i in range(N)]
def kernel(a,degT,dega):
 N=len(a); powers=[[1]+[0]*(N-1)]
 for _ in range(dega): powers.append(mul(powers[-1],a,N))
 cols=[([0]*i+v)[:N] for v in powers for i in range(degT+1)]
 basis={};ncols=len(cols); maxorder=0
 for n,col in enumerate(cols):
  v=col[:];w=[int(j==n) for j in range(ncols)]
  for pivot,(b,c) in sorted(basis.items()):
   h=v[pivot]
   if h:
    v=[(u-h*z)%P for u,z in zip(v,b)]
    w=[(u-h*z)%P for u,z in zip(w,c)]
  leading=next((i for i,x in enumerate(v) if x),None)
  if leading is None:
   return {'box':[degT,dega],'columns':ncols,'dependence_through_order':N-1,
           'terms':[[(i%(degT+1)),(i//(degT+1)),t] for i,t in enumerate(w) if t]}
  h=pow(v[leading],-1,P);basis[leading]=([x*h%P for x in v],[x*h%P for x in w]);maxorder=max(maxorder,leading)
 return {'box':[degT,dega],'rank':ncols,'last_pivot_order':maxorder}
if __name__=='__main__':
 N=210
 series=solve_series(N);a=[x[0] for x in series]
 print(json.dumps({'p':P,'parameter':'d=2+T','precision':N,'first':series[:4],
   'a_series':a,'canonical_all_coefficients_sha256':sha256(json.dumps(series,separators=(',',':')).encode()).hexdigest(),
   'linear_tests':[kernel(a,i,j) for i,j in [(4,4),(8,6),(8,8),(12,8),(12,12)]]},separators=(',',':')))
