#!/usr/bin/env python3
"""Balanced infinity chart of the Notiz 8262 conic coefficient curve; finite-field exhaustive fibres."""
import json,hashlib,time,math
from pathlib import Path
start=time.time()
def conv(a,b,p):
 o=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):o[i+j]=(o[i+j]+x*y)%p
 return o
def power(a,n,p):
 o=[1]
 for _ in range(n):o=conv(o,a,p)
 return o
def rank(a,p):
 a=[[x%p for x in row] for row in a];r=0
 for c in range(len(a[0])):
  k=next((k for k in range(r,len(a)) if a[k][c]),None)
  if k is None:continue
  a[r],a[k]=a[k],a[r];iv=pow(a[r][c],-1,p);a[r]=[x*iv%p for x in a[r]]
  for k in range(len(a)):
   if k!=r:
    t=a[k][c];a[k]=[(x-t*y)%p for x,y in zip(a[k],a[r])]
  r+=1
  if r==len(a):break
 return r
def full_check(v,p):
 E,D,c,G,f,I,h=v
 qs=[[1,0,1],[1,0,1],[E,D,c],[E,-D%p,c],[G,0,f],[I,0,h]]
 vals=[0]*13
 for q in qs:
  v6=power(q,6,p);vals=[(x+y)%p for x,y in zip(vals,v6)]
 prod=[1]
 for q in qs:prod=conv(prod,q,p)
 assert all((x-10*y)%p==0 for x,y in zip(vals,prod))
 grads=[]
 for j in range(6):
  v5=power(qs[j],5,p);prod=[1]
  for k in range(6):
   if k!=j:prod=conv(prod,qs[k],p)
  grads.append([(6*x-10*y)%p for x,y in zip(v5,prod)])
 specs=[[(2,0,1),(3,0,1)],[(2,1,1),(3,1,-1)],[(2,2,1),(3,2,1)],
        [(4,0,1)],[(4,2,1)],[(5,0,1)],[(5,2,1)]]
 cols=[]
 for spec in specs:
  col=[0]*13
  for j,shift,sgn in spec:
   for k,x in enumerate(grads[j]):col[k+shift]=(col[k+shift]+sgn*x)%p
  cols.append([col[2*j] for j in range(7)])
 return rank([[col[j] for col in cols] for j in range(7)],p)
allres=[]
for p in [17,19,23,29]:
 pw=[[pow(x,n,p) for n in range(7)] for x in range(p)]
 ends=[(E,G,I) for E in range(p) for G in range(p) for I in range(p)
       if (2+2*pw[E][6]+pw[G][6]+pw[I][6]-10*E*E*G*I)%p==0]
 roots={}
 for D in range(1,p):roots.setdefault(D*D%p,[]).append(D)
 hist={};samples=[];total=0;equaldirs=0;attempts=0
 for E,G,I in ends:
  for c,f,h in ends:
   Q=[G*I%p,(G*h+I*f)%p,f*h%p]
   R=[E*E%p,(2*E*c+2*E*E)%p,(c*c+4*E*c+E*E)%p,(2*c*c+2*E*c)%p,c*c%p]
   def base(j):
    vv=math.comb(6,j)*(2+2*pw[E][6-j]*pw[c][j]+pw[G][6-j]*pw[f][j]+pw[I][6-j]*pw[h][j])
    vv-=10*sum(R[j-k]*Q[k] for k in range(3) if 0<=j-k<5)
    return vv%p
   b1=base(1);l1=(30*pw[E][4]+10*Q[0])%p
   if l1:
    ds=[-b1*pow(l1,-1,p)%p];ds=[v for v in ds if v in roots]
   elif b1:continue
   else:ds=list(roots)
   if not ds:continue
   b5=base(5);l5=(30*pw[c][4]+10*Q[2])%p
   ds=[v for v in ds if (b5+l5*v)%p==0]
   if not ds:continue
   for j in [2,3,4]:
    bj=base(j)
    L=(30*math.comb(4,j-1)*pw[E][5-j]*pw[c][j-1]+
       10*sum(math.comb(2,j-1-k)*Q[k] for k in range(3) if 0<=j-1-k<=2))%p
    N=30*math.comb(2,j-2)*pw[E][4-j]*pw[c][j-2]%p
    ds=[v for v in ds if (bj+L*v+N*v*v+(2*v*v*v if j==3 else 0))%p==0]
    if not ds:break
   for v in ds:
    D=roots[v][0];point=[E,D,c,G,f,I,h]
    rr=full_check(point,p);total+=2;hist[rr]=hist.get(rr,0)+2
    genuine=(E,G,I)!=(c,f,h)
    if not genuine:equaldirs+=2
    if len(samples)<20 or rr==7:samples.append({"point":point,"rank":rr,"rank3_conic":genuine,"paired_D":roots[v][1]})
 record={"p":p,"endpoint_count":len(ends),"D_nonzero_solutions":total,"rank_histogram":hist,
         "rank2_double_line_solutions":equaldirs,"samples":samples,
         "elapsed_seconds":round(time.time()-start,3)}
 allres.append(record)
 Path("infinity-checkpoint.json").write_text(json.dumps({"schema":"hodge.infinity-chart.v1","completed_primes":allres,
 "source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),"marked_component_membership":False},indent=2)+"\n")
 print(json.dumps({k:v for k,v in record.items() if k!="samples"}),flush=True)
 if any(s["rank"]==7 and s["rank3_conic"] for s in samples):break
print(json.dumps({"stage":"complete","elapsed_seconds":round(time.time()-start,3)}),flush=True)
