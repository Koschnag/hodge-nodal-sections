"""Lift a marked X10 conic and its curve parameter by exact modular linear algebra."""
import math
P=17
def mul(A,B):
 C=[0]*(len(A)+len(B)-1)
 for i,a in enumerate(A):
  for j,b in enumerate(B): C[i+j]+=a*b
 return C
def prod(forms):
 A=[1]
 for B in forms:A=mul(A,B)
 return A
def residual(coords, k=10):
 a,e,d,c,g,f,i,h=coords
 forms=[[a,1,1],[a,-1,1],[e,d,c],[e,-d,c],[g,0,f],[i,0,h]]
 products=prod(forms); powers=[prod([q]*6) for q in forms]
 vals=[sum(q[n] for q in powers)-k*products[n] for n in range(13)]
 assert all(value==0 for value in vals[1::2])
 return vals[::2]
def solve(A,y):
 T=[[a%P for a in v]+[b%P] for v,b in zip(A,y)]
 for i in range(len(T)):
  j=next(j for j in range(i,len(T)) if T[j][i])
  T[i],T[j]=T[j],T[i]
  v=pow(T[i][i],-1,P);T[i]=[x*v%P for x in T[i]]
  for j in range(len(T)):
   if j!=i:
    c=T[j][i];T[j]=[(u-c*v)%P for u,v in zip(T[j],T[i])]
 return [row[-1] for row in T]
x=[9,2,2,1,12,3,15,6]
r=residual(x);assert all(t%P==0 for t in r)
cols=[]
for i in range(8):
 t=x.copy();t[i]+=P
 cols.append([((b-a)//P)%P for a,b in zip(r,residual(t))])
matrix=list(zip(*cols[1:]))
print('tangent da=1:',[1]+solve(matrix,[-v for v in cols[0]]))
for exp in range(1,4):
 b=P**exp
 r=residual(x); assert all(v%b==0 for v in r)
 delta=solve(matrix,[-v//b for v in r])
 x=[x[0]]+[v+b*d for v,d in zip(x[1:],delta)]
 assert all(v%(b*P)==0 for v in residual(x))
 print('precision',b*P,'coefficients',x)
