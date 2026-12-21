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
