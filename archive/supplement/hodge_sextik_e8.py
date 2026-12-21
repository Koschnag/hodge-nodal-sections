"""Exact checks for the binary sextic square/cube construction.
The 240-section theorem is a literature input, not a result of this script.
"""
import sympy as s
from itertools import product
V,v,w,c,g,d,f,z = s.symbols('V v w c g d f z')
G=s.groebner([w*w+w+1,c**3-2],w,c)
def red(p): return G.reduce(s.expand(p))[1]
def vec(p,n,indices):
    p=s.Poly(s.expand(p),V,v)
    return [p.coeff_monomial(V**i*v**(n-i)) for i in indices]
# Four-variable Jacobian for the factorization of g^3+D^3+f^2+C^2.
J4=s.Matrix([g+d,g*g-g*d+d*d,f-s.I*z,f+s.I*z]).jacobian([g,d,f,z]).det()
assert s.expand(J4-6*s.I*(d-g))==0
rows=[]
for k in (0,1):
    for C,D in [(v**3,w**k*V**2),(V**3,w**k*v**2),
                (V**3+v**3,-c*w**k*V*v),(V**3-v**3,c*w**k*V*v)]:
        assert all(red(a)==0 for a in vec(C*C+D**3-V**6-v**6,6,range(7)))
        J=s.diff(D,V)*s.diff(C,v)-s.diff(D,v)*s.diff(C,V)
        rows.append(vec(J,3,range(4))+vec(D*J,5,range(1,5)))
        cols=[vec(2*C*V**i*v**(3-i),6,range(7)) for i in range(4)]
        cols += [vec(3*D**2*V**i*v**(2-i),6,range(7)) for i in range(3)]
        assert red(s.Matrix(cols).det())!=0
M=s.Matrix(rows)
assert red(M.det())==15116544
print('Eight-class determinant:',red(M.det()))
# Relevant output groups for multiplication in the four-variable Jacobian ring.
Dhi={(i,j) for i in range(4) for j in range(3) if 2<=i+j<=6}
Dlo={(i,j) for i in range(2) for j in range(3) if 2<=i+j<=6}
assert len(Dhi)==9 and len(Dlo)==3 and Dlo<=Dhi
print('Ranks:',len(Dhi),len(Dlo),'common:',len(Dhi|Dlo))
# Dimension of first-order square/cube locus allowing hyperplane movement.
mon=lambda n: set((i,j,n-i-j) for i in range(n+1) for j in range(n-i+1))
a={(i,j+3,k) for i,j,k in mon(3)}
b={(i+4,j,k) for i,j,k in mon(2)}
h={(1,0,5),(0,1,5),(0,0,6)}
assert len(a|b|h)==19 and len(mon(6))==28
print('Codimension:',len(mon(6))-len(a|b|h))
print('All exact tests passed.')
