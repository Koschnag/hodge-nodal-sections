#!/usr/bin/env python3
"""Direct polynomial inconsistency certificate for x=3/4, p=4-4y, Delta!=0."""
import sympy as s,json
from pathlib import Path
y=s.symbols('y');x=s.Rational(3,4);p=4-4*y
c=s.Matrix([-20,-80,-80,80*(y-1)])
A=s.Integer(1);B=16*(5*y*y-5*y+1)
M=s.Matrix([[1,x,0,0],[y,1,x,0],[0,y,1,x],[0,0,y,1]])
Delta=s.factor(M.det())
assert M*c==s.Matrix([-80,-160+5*p,-160+5*p,-80])
assert 16+x*c[0]==A and s.expand(16+y*c[3]-B)==0
L=s.Matrix([[c[0],x,0,-10*A],[c[1],1,x,0],[c[2],y,1,5*p],[c[3],0,y,5*p]])
R=s.Matrix([-5*p,-5*p,0,10*B])
assert s.expand(L.det())==0
w=s.Matrix([28*y*y-44*y+16,-4*y*y+24*y-12,-17*y+9,3*y-1])
assert all(s.expand(t)==0 for t in (w.T*L))
compat=80*(3*y-1)**2*(4*y-3)
assert s.expand(w.dot(R)-compat)==0
nums=[]
for j in range(4):
 J=L.copy();J[:,j]=R;nums.append(s.factor(J.det()))
expected=[100,8000,0,400]
for n,k in zip(nums,expected):assert s.expand(n-k*(3*y-1)**2*(4*y-3))==0
assert s.expand(compat)!=0
out={'status':'all exact assertions passed','assumptions':['x=3/4','p=4-4y','Delta!=0'], 'Delta':str(Delta),'A':str(A),'B':str(B),'cubic':[str(t) for t in c], 'L':[[str(L[i,j]) for j in range(4)] for i in range(4)],'R':[str(t) for t in R],'left_null_vector':[str(t) for t in w],'compatibility':str(compat),'cramer_numerators':[str(t) for t in nums], 'conclusion':'Original Z^2 system inconsistent over C(y). Within Delta!=0, only y=1/3 or 3/4 can be compatible. Finite Delta=0 values are excluded from this certificate and handled by R29.'}
path=Path(__file__).with_name('x34_certificate.json');path.write_text(json.dumps(out,indent=2));print(json.dumps({'status':out['status'],'output':str(path)}))
