"""Exact rank certificate for generic fibre on P=0, not existence."""
import sympy as s
from hodge_r27_pruefung import P,x,y
from pathlib import Path
import json
p=s.symbols('p')
M=s.Matrix([[1,x,0,0],[y,1,x,0],[0,y,1,x],[0,0,y,1]])
D=s.expand(M.det()); assert D==x*x*y*y-3*x*y+1
N=(M.adjugate()*s.Matrix([-80,-160+5*p,-160+5*p,-80])).applyfunc(s.expand)
A=s.expand(16*D+x*N[0]); B=s.expand(16*D+y*N[3])
L=s.Matrix([[N[0],x,0,-10*A],[N[1],1,x,0],[N[2],y,1,5*p*D],[N[3],0,y,5*p*D]])
R=s.Matrix([-5*p*D,-5*p*D,0,10*B])
T=s.Poly(L.det(method='domain-ge'),x,y,p).as_expr()
V=[]
for i in range(4):
 J=L.copy();J[:,i]=R;V.append(s.Poly(J.det(method='domain-ge'),x,y,p).as_expr())
f=s.Poly(V[0]*V[1]-5*A*V[3]**2-5*p*D*V[3]*T,x,y,p)
g=s.Poly(V[0]*V[2]-5*B*T**2-5*p*D*V[3]*T,x,y,p)
import math, json, subprocess, time
from pathlib import Path
# divide numerical content and polynomial content before determinant
ff=s.Poly(f.as_expr(),p,domain=s.ZZ[x,y]);gg=s.Poly(g.as_expr(),p,domain=s.ZZ[x,y]); cf,ff=ff.primitive();cg,gg=gg.primitive();print('contents',s.factor(cf),s.factor(cg),flush=True)
F=[s.Poly(ff.nth(i),x,y,domain=s.ZZ) for i in range(6)];G=[s.Poly(gg.nth(i),x,y,domain=s.ZZ) for i in range(6)]
M=[[ (F if j<5 else G)[i-j%5] if 0<=i-j%5<=5 else s.Poly(0,x,y) for j in range(10)] for i in range(10)]
# determinant coefficient l1 <= 10! max entry l1^10
L=max(sum(abs(int(c)) for c in z.coeffs()) for row in M for z in row)
H=math.factorial(10)*L**10
bits=(2*H).bit_length()+1; stride=1+10*max(z.degree(x) for z in F+G); ymax=10*max(z.degree(y) for z in F+G)
print('bound',bits,stride,ymax,flush=True)
def encode(z): return sum(int(c) << (bits*(i+stride*j)) for (i,j),c in z.terms())
Path('matrix.hex').write_text('\n'.join(format(encode(z),'x') for row in M for z in row)+'\n')
subprocess.run(['g++','-O2','det.cpp','-lgmpxx','-lgmp','-o','det'],check=True)
subprocess.run(['./det'],check=True)
val=int(Path('det.hex').read_text().strip(),16)
# balanced digits via modulo 2^bits; each coefficient bounded by H
base=1<<bits;mask=base-1; result={}
for j in range(ymax+1):
 for i in range(stride):
  c=val&mask
  if c>=base//2:c-=base
  val=(val-c)>>bits
  assert abs(c)<=H
  if c:result[i,j]=c
assert val==0
R=s.Poly.from_dict(result,(x,y),domain=s.ZZ);print('det degrees',R.total_degree(),R.degree(x),R.degree(y),len(result),flush=True)
assert not R.is_zero
cont,R=R.primitive();print('det numeric content',cont,flush=True)
# sign convention Sylvester ascending map differs at most by sign
q,rem=R.div(P); print('P remainder zero',rem.is_zero,flush=True);assert rem.is_zero
# strip candidate factors
factors=[]
for fac in [D,4*x*y-1,x-y,4*x-3,4*y-3,x,y,x+y-1, x+y, x*y-1]:
 fac=s.Poly(fac,x,y,domain=s.ZZ);m=0
 while True:
  a,b=q.div(fac)
  if not b.is_zero:break
  q=a;m+=1
 if m:factors.append((str(fac.as_expr()),m))
print('factors',factors,'remaining degrees',q.total_degree(),len(q.terms()),flush=True)
print('remaining factorization',s.factor(q.as_expr()),flush=True)
Path('result.json').write_text(json.dumps({'bits':bits,'stride':stride,'ymax':ymax,'coefficient_bound':str(H),'numeric_content':str(cont),'contents':[str(cf),str(cg)],'factors':factors,'remaining_terms':[[i,j,str(c)] for (i,j),c in q.terms()],'primitive_determinant_terms':[[i,j,str(c)] for (i,j),c in R.terms()]},indent=2))
