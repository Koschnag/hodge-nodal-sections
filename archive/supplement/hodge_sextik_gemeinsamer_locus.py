"""Exact polynomial and rank checks for a common eight-dimensional Hodge subspace.
Requires SymPy. The geometric/variation arguments are separate from these checks.
"""
from itertools import product
import sympy as s
x,y,z,w,V,v,u,c,d,eps=s.symbols('x y z w V v u c d eps')
B=sum(z**k*w**(4-k) for k in range(5))
F=x**6+y**6+z**6-w**6+V**6+v**6
for a,b in [(V,v),(v,V)]:
    q=x**2+u*a**2; q2=x**4-u*x**2*a**2+u**2*a**4
    f=y**3-s.I*b**3; f2=y**3+s.I*b**3
    assert s.rem(s.expand(q*q2+f*f2-(x**6+y**6+V**6+v**6)),u**3-1,u)==0
    J=s.Matrix([q,q2,f,f2]).jacobian([x,y,a,b]).det()
    assert s.expand(J-216*s.I*u*x*y**2*a*b**2*(x**2-u*a**2))==0
    # Normalized coefficient vectors from two choices of cube root of 1.
    assert s.Matrix([[1,-1],[1,-u]]).det()==1-u
q=x**2-c*V*v; q2=x**4+c*x**2*V*v+c**2*V**2*v**2
for e in [1,-1]:
    f=V**3+e*v**3+s.I*y**3; f2=V**3+e*v**3-s.I*y**3
    assert s.rem(s.expand(q*q2+f*f2-(x**6+y**6+V**6+v**6)),c**3-2*e,c)==0
    J=s.Matrix([q,q2,f,f2]).jacobian([x,y,V,v]).det()
    assert s.expand(J-108*s.I*c*x*y**2*(x**2+c*V*v)*(V**3-e*v**3))==0
# Normalized coordinates on the four Aoki-Shioda blocks.
A=s.Matrix([[1,-1,c,-c],[1,-1,d,-d],[1,1,-c,-c],[1,1,-d,-d]])
assert s.factor(A.det())==4*(c-d)**2 or s.factor(A.det())==-4*(c-d)**2
print('Aoki coefficient determinant:',s.factor(A.det()))
# 8 distinct blocks (i,j,a,b) of x^i y^j B V^a v^b.
blocks=[(1,2,3,2),(3,2,1,2),(1,2,2,3),(3,2,2,1),
        (1,2,4,1),(1,2,1,4),(3,2,3,0),(3,2,0,3)]
assert len(set((a,b) for i,j,a,b in blocks))==8
Q=[q for q in product(range(5),repeat=4) if sum(q)==6]
assert len(Q)==68

def matrix(i,j):
    rows={}
    for col,dq in enumerate(Q):
        for k in range(5):
            target=tuple(a+b for a,b in zip((i,j,k,4-k),dq))
            if max(target)<=4:
                rows.setdefault(target,[0]*len(Q))[col]+=1
    return s.Matrix(list(rows.values()))
M=matrix(1,2); N=matrix(3,2)
assert M.rank()==9
assert N.rank()==3
assert M.col_join(N).rank()==9
print('High, low, stacked ranks:',M.rank(),N.rank(),M.col_join(N).rank())
# Incidence tangent calculation on H: x2=x3, coordinates x,y,w.
mon=lambda k,n:[e for e in product(range(k+1),repeat=n) if sum(e)==k]
shift=lambda E,a:{tuple(i+j for i,j in zip(e,a)) for e in E}
sets=[shift(mon(3,3),(0,3,0)),shift(mon(2,3),(4,0,0)),shift(mon(1,3),(0,0,5))]
assert list(map(len,sets))==[10,6,3]
assert len(set.union(*sets))==19
assert len(mon(6,3))==28 and len(mon(6,4))==84 and len(mon(5,4))==56
print('Incidence codimension:',84-(56+19))
print('All exact checks passed.')
