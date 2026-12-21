"""R07: exact checks for the Dwork sextic binomial-hyperplane test.
Python 3 + SymPy + NumPy. No floating point calculations.
"""
from itertools import product
from fractions import Fraction
from math import comb
import sympy as sp
import numpy as np

# Fermat characters, unique nonzero lift of each G-character.
a=(1,2,3,3,4,5)
for b in (a,tuple((-x)%6 for x in a)):
    lifts=[tuple((x+k)%6 for x in b) for k in range(6)]
    lifts=[c for c in lifts if all(c)]
    assert lifts==[b] and sum(b)==18
pairs=((0,5),(1,4),(2,3))
assert all((a[i]+a[j])%6==0 for i,j in pairs)
# Intersection with full diagonal Fourier sum over the 216 planes.
z=sp.Symbol('z'); phi=z*z-z+1
weights=[0]*6
for r in product(range(6),repeat=3):
    k=r.count(0)
    intersection=(1-(-5)**k)//6
    assert 6*intersection==1-(-5)**k
    weights[sum(a[i]*x for (i,j),x in zip(pairs,r))%6]+=intersection
p=sum(w*z**k for k,w in enumerate(weights))
assert sp.rem(p,phi,z)==36
assert sp.rem(sum(w*z**((-k)%6) for k,w in enumerate(weights)),phi,z)==36
norm=Fraction(2*36,216)
assert norm==Fraction(1,3)
assert norm*norm-(norm/2)**2==Fraction(1,12)
print('Fermat Fourier numerator: 36; rational projection square: 1/3; two-vector Gram determinant: 1/12')

# First-order normal obstruction: monomial t^2 u^2 v^2 not in degree-six ideal (t^5,u^5,v^5).
mon6=[r for r in product(range(7),repeat=3) if sum(r)==6]
assert (2,2,2) in mon6 and not any(x>=5 for x in (2,2,2))
print('Plane first-order obstruction: nonzero')

# Full-dimensional simplex when the two sixth powers cancel.
v=sp.Matrix([2,1,1,1]); E=sp.Matrix.hstack(v,sp.Matrix([0,6,0,0]),sp.Matrix([0,0,6,0]),sp.Matrix([0,0,0,6]))
assert E.det()==432
# Noncancelling case: product term strictly interior to simplex.
assert sp.Matrix([sp.Rational(2,6),sp.Rational(1,6),sp.Rational(1,6),sp.Rational(1,6)])*6==v
assert sum(v)==5
H=sp.diag(72,36,36,36)-6*v*v.T
assert H.det()==559872
print('Cancellation simplex determinant:',E.det(),'; nodal logarithmic Hessian determinant:',H.det())

# Normal form nodes: t,u,v,w in mu_6, t^2*u*v*w=1, s=1.
N=[r for r in product(range(6),repeat=4) if (2*r[0]+sum(r[1:]))%6==0]
assert len(N)==216
# Degree-7 homogeneous forms in 5 vars restrict to monomials of degree <=7 in four vars.
M=[r for r in product(range(8),repeat=4) if sum(r)<=7]
assert len(M)==comb(11,4)==330
v=(2,1,1,1)
def key(a):return min(tuple((x+k*y)%6 for x,y in zip(a,v)) for k in range(6))
all_chars={key(r) for r in product(range(6),repeat=4)}
hit={key(r) for r in M}
assert len(all_chars)==216 and len(hit)==204
missing=sorted(all_chars-hit)
print('Evaluation rank over C (distinct group characters):',len(hit),'; defect:',len(missing))
print('Missing character representatives:',missing)
# Independent modular matrix check. 4 has exact order 6 in F_13.
prime=13; root=4
assert pow(root,6,prime)==1 and all(pow(root,k,prime)!=1 for k in (1,2,3))
A=np.array([[pow(root,sum(x*y for x,y in zip(n,m))%6,prime) for m in M] for n in N],dtype=np.int64)
r=0
for j in range(A.shape[1]):
    rows=np.flatnonzero(A[r:,j])
    if not len(rows):continue
    i=r+int(rows[0]); A[[r,i]]=A[[i,r]]
    A[r]=(A[r]*pow(int(A[r,j]),-1,prime))%prime
    if r+1<len(A):A[r+1:]=(A[r+1:]-A[r+1:,j:j+1]*A[r:r+1])%prime
    r+=1
    if r==len(A):break
assert r==204
print('Independent evaluation rank mod 13:',r)
print('All exact checks passed.')
