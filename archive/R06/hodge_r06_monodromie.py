"""R06: exact rational certificates, requires SymPy. No numerical periods."""
import sympy as s
x=s.symbols('x')
I=s.eye(4)
def companion(p):
    cs=s.Poly(p,x).all_coeffs(); m=s.zeros(4)
    for i in range(3): m[i+1,i]=1
    m[:,3]=s.Matrix([-c for c in cs[:0:-1]])
    return m
f=(x-1)**3*(x+1); g=x**4+x**2+1
assert s.gcd(f,g)==1
A=companion(f); B=companion(g)
Q=s.Matrix([[2,2,-1,-4],[2,2,2,-1],[-1,2,2,2],[-4,-1,2,2]])
assert A.T*Q*A==B.T*Q*B==Q and Q.det()==81
# invariant symmetric bilinear forms: one dimension
basis=[]
for i in range(4):
    for j in range(i,4):
        e=s.zeros(4); e[i,j]=e[j,i]=1; basis.append(e)
T=s.Matrix.hstack(*[(A.T*e*A-e).reshape(16,1).col_join((B.T*e*B-e).reshape(16,1)) for e in basis])
assert T.rank()==9
# explicit rational split: two-dimensional totally isotropic subspace
V=s.Matrix([[1,0],[-1,0],[0,1],[0,-1]])
assert V.rank()==2 and V.T*Q*V==s.zeros(2)
W0=s.Matrix.hstack(I[:,0],I[:,2]); W=W0*(V.T*Q*W0).inv()
W=W-V*(W.T*Q*W)/2
S=V.row_join(W)
assert S.det()!=0 and S.T*Q*S==s.BlockMatrix([[s.zeros(2),s.eye(2)],[s.eye(2),s.zeros(2)]]).as_explicit()
# local monodromy and exact Lie algebra of connected Zariski closure
assert B**6==I and B**3!=I and B**2!=I
C=A.inv()*B
assert C*C==I and (C-I).rank()==1
E=A**2-I
assert E**3==s.zeros(4) and E**2!=s.zeros(4)
N=E-E**2/2
assert N.T*Q+Q*N==s.zeros(4)
L=[B**i*N*B**(-i) for i in range(6)]
C=L+[a*b-b*a for a in L for b in L]
T=s.Matrix.hstack(*[m.reshape(16,1) for m in C])
cols=[0,1,2,3,7,8]; rows=[0,1,2,4,5,8]
assert T.extract(rows,cols).det()==-1296 and T.rank()==6
assert all(m.T*Q+Q*m==s.zeros(4) for m in C)
# genus of modular curve X(7) (index and cusp count)
index=7*(7**2-1)//2; cusps=index//7
assert 1+s.Rational(index,12)-s.Rational(cusps,2)==3
print('A =', A, '\nB =', B, '\nQ =', Q)
print('det(Q)=81; unique invariant symmetric form; split Witt index 2')
print('rational hyperbolic basis S =', S)
print('local monodromy: B order 6; reflection A^-1 B; A^2 unipotent index 3')
print('Lie rank 6; exact 6x6 minor determinant -1296; full SO(Q) identity component')
print('X(7) genus 3')
