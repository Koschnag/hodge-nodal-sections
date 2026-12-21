#!/usr/bin/env python3
"""Exact simple infinity lift and a certified exclusion from the marked component."""
import json,hashlib,time
from pathlib import Path
import sympy as S
start=time.time()
old=Path("infinity_chart.py").read_text();ns={}
exec(old[:old.index("allres=[]")],ns,ns)
conv,power=ns["conv"],ns["power"]
def equations_jac(b,v,m):
 E,D,c,G,f,I,h=v
 qs=[[1,b,1],[1,-b%m,1],[E,D,c],[E,-D%m,c],[G,0,f],[I,0,h]]
 vals=[0]*13
 for q in qs:vals=[(x+y)%m for x,y in zip(vals,power(q,6,m))]
 prod=[1]
 for q in qs:prod=conv(prod,q,m)
 vals=[(x-10*y)%m for x,y in zip(vals,prod)]
 assert not any(vals[1::2])
 grads=[]
 for j in range(6):
  prod=[1]
  for k in range(6):
   if k!=j:prod=conv(prod,qs[k],m)
  grads.append([(6*x-10*y)%m for x,y in zip(power(qs[j],5,m),prod)])
 specs=[[(2,0,1),(3,0,1)],[(2,1,1),(3,1,-1)],[(2,2,1),(3,2,1)],[(4,0,1)],[(4,2,1)],[(5,0,1)],[(5,2,1)]]
 cols=[]
 for spec in specs:
  col=[0]*13
  for j,shift,sgn in spec:
   for k,x in enumerate(grads[j]):col[k+shift]=(col[k+shift]+sgn*x)%m
  cols.append(col[::2])
 return vals[::2],[[col[j] for col in cols] for j in range(7)]
def solve(A,y,p):
 A=[row[:]+[v] for row,v in zip(A,y)];det=1
 for j in range(7):
  k=next(k for k in range(j,7) if A[k][j]%p)
  if k!=j:A[k],A[j]=A[j],A[k];det=-det%p
  v=A[j][j]%p;det=det*v%p;iv=pow(v,-1,p)
  A[j]=[x*iv%p for x in A[j]]
  for k in range(7):
   if k!=j:
    v=A[k][j]
    A[k]=[(x-v*y)%p for x,y in zip(A[k],A[j])]
 return [row[-1] for row in A],det
p=23;v=[3,3,3,7,10,10,7]
F,J=equations_jac(0,v,p);assert F==[0]*7
_,det=solve(J,[0]*7,p)
lifts=[]
for n in range(1,4):
 m=p**n;M=m*p
 vals,_=equations_jac(0,v,M)
 assert all(x%m==0 for x in vals)
 dv,_=solve(J,[-(x//m)%p for x in vals],p)
 v=[x+m*y for x,y in zip(v,dv)]
 vals,_=equations_jac(0,v,M);assert vals==[0]*7
 assert v[0]==v[2] and v[3]==v[6] and v[4]==v[5]
 lifts.append({"modulus":M,"point":v[:]})
# w=b^2 derivative from pair expansion.
E,D,c,G,f,I,h=[3,3,3,7,10,10,7]
A=power([1,1],4,p);A=[0]+[(30*x)%p for x in A]+[0]
B=conv([E*E,(2*E*c-D*D)%p,c*c],conv([G,f],[I,h],p),p)
B=[0]+[(10*x)%p for x in B]+[0]
L=[(x+y)%p for x,y in zip(A,B)]
jet,_=solve(J,[-x%p for x in L],p)
assert jet[0]==jet[2] and jet[3]==jet[6] and jet[4]==jet[5]
# Exact polynomial symmetry behind unique-lift argument.
s,b,E,D,c,G,f,I,h=S.symbols("s b E D c G f I h")
q=[1+b*s+s*s,1-b*s+s*s,E+D*s+c*s*s,E-D*s+c*s*s,G+f*s*s,I+h*s*s]
sigma={E:c,c:E,G:h,h:G,f:I,I:f}
qq=[v.subs(sigma,simultaneous=True) for v in q]
perm=[0,1,2,3,5,4]
assert all(S.expand(qq[j]-s*s*q[perm[j]].subs(s,1/s))==0 for j in range(6))
result={"schema":"hodge.infinity-lift-exclusion.v1","stage":"complete","elapsed_seconds":round(time.time()-start,3),
"p":p,"point_mod_p":[3,3,3,7,10,10,7],"variable_order":["E","D","c","G","f","I","h"],
"jacobian_determinant_mod_p":det,"lifts":lifts,"first_w_jet_mod_p":jet,
"symmetry_exact":True,"fixed_equations_balanced":["E=c","G=h","I=f"],
"fixed_equations_original":["e=a*c","g=a*h","i=a*f"],
"marked_point_mod17":[9,2,2,1,12,3,15,6],"marked_e_minus_ac_mod17":10,
"claim":{"simple_char0_infinity_branch_exists":True,"this_coefficient_component_is_marked":False,
"reason":"Unique Hensel branch fixed by exact involution; its linear fixed equations fail at marked point.",
"all_infinity_components_classified":False,"quality_review":"pending"},
"source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
Path("infinity-lift-result.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
print(json.dumps(result,sort_keys=True),flush=True)
