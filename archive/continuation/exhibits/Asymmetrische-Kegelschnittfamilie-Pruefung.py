"""Exact binary sextic and tangent tests at the good prime 17 for X_10."""
from itertools import permutations
import sympy as sp
from sympy.polys.matrices import DomainMatrix

p = 17
s, y = sp.symbols("s y")
Q = [(9,1,1),(9,-1,1),(2,2,1),(2,-2,1),(12,0,3),(15,0,6)]
def poly(x): return sp.Poly(x,s,modulus=p)
forms = [poly(a+b*s+c*s**2) for a,b,c in Q]
def product(fs): return sp.prod(fs,start=poly(1))
assert sum((f**6 for f in forms),poly(0)) == 10*product(forms)
def matrix_mod(M):
 return DomainMatrix.from_Matrix(M).convert_to(sp.GF(p))
def check(M):
 rankmat=matrix_mod(M)
 rows=rankmat.transpose().rref()[1]
 cols=rankmat.rref()[1]
 det=M.extract(rows,cols).det()%p
 assert det
 return len(cols),list(rows),list(cols),int(det)
D=[6*f**5 - 10*product(forms[:j]+forms[j+1:]) for j,f in enumerate(forms)]
columns=[poly(s**i)*d for d in D for i in range(3)]
J=sp.Matrix([[col.nth(h) for col in columns] for h in range(13)])
print('full Hilbert derivative',check(J))
# q0=(a,1,1),q1=(a,-1,1); q2=(e,d,c),q3=(e,-d,c);
# q4=(g,0,f),q5=(i,0,h). Unknowns a,e,d,c,g,f,i,h.
cols=[D[0]+D[1], D[2]+D[3],poly(s)*(D[2]-D[3]),
      poly(s**2)*(D[2]+D[3]),D[4],poly(s**2)*D[4],D[5],poly(s**2)*D[5]]
assert all(not col.nth(2*i+1) for col in cols for i in range(6))
K=sp.Matrix([[col.nth(2*h) for col in cols] for h in range(7)])
print('restricted derivative',check(K))
print('det fixing each variable',[(j,int(K[:,[k for k in range(8) if k!=j]].det())%p) for j in range(8)])
print('span of conic',check(sp.Matrix(Q)))
disc=[(b*b-4*a*c)%p for a,b,c in Q]
print('disc',disc)
def color(i,j):
 a,b,c=Q[i]; d,e,f=Q[j]
 xy=(b*e-2*a*f-2*c*d)%p
 return ((xy*xy*pow(disc[i]*disc[j],-1,p))%p if disc[i]*disc[j]%p else ('isotropic',xy==0))
print('invariant matrix',[[color(i,j) for j in range(6)] for i in range(6)])
assert all(disc)
autos=[w for w in permutations(range(6)) if all(color(i,j)==color(w[i],w[j]) for i in range(6) for j in range(i))]
print('permutation bounds',autos)
assert all(sum(int(w[i]>w[j]) for i in range(6) for j in range(i+1,6))%2==0 for w in autos)
