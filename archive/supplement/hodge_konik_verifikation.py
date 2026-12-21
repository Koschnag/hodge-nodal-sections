"""Exact algebraic checks for the five-quadrics subproblem (SymPy).

Run: python hodge_konik_verifikation.py
These checks support the accompanying mathematical argument; they do not
constitute a formal proof of the Hodge conjecture.
"""
from itertools import combinations
import sympy as S

# 1. Three independent summands: mixed conics are singular; identity on
#    the two remaining smooth conics makes the sum non-squarefree.
x,y,z,a=S.symbols('x y z a')
for j in (1,2):
    A,B,C=[a]*j+[-1-a]*(3-j)
    Qmat=S.Matrix([[2,A,B],[A,2,C],[B,C,2]])
    assert S.rem(Qmat.det(),a*a+a-1,a)==0
Q=x*x+y*y+z*z+a*(x*y+x*z+y*z)
G=S.groebner([Q,a*a+a-1],x,y,z,a)
assert G.reduce((2-a)*(x**5+y**5+z**5)-5*(1-a)*x*y*z*(x+y+z)**2)[1]==0
print('Independent triple: exact identity and mixed determinants OK')

# 2. Collinear triple: final symmetric case. In the 3-dimensional span
#    of x^5,y^5,(x+y)^5 the four mixed coefficients have ratio 1:2:2:1.
n,K=S.symbols('n K'); R=x*x+x*y+y*y
for A,expected in [(x+n*y,[K**2-4*K,n**2-n]),(y,[K**2-4*K])]:
    p=S.Poly(16*A**5-20*K*A**3*R+5*K**2*A*R**2,x,y)
    p1,p2,p3,p4=[p.coeff_monomial(x**(5-i)*y**i) for i in range(1,5)]
    assert list(S.groebner([p2-2*p1,p3-2*p1,p4-p1],K,n,domain=S.QQ))==expected
for A,target in [(x,16*((x+y)**5-y**5)),(y,16*((x+y)**5-x**5)),(x+y,16*(x**5+y**5))]:
    assert S.expand(16*A**5-80*A**3*R+80*A*R**2-target)==0
print('Collinear triple: Groebner bases and final identities OK')

# 3. Semisimple normal form. Compute the matrices directly from F^5.
s,t,u,v,b,c,w=S.symbols('s t u v b c w')
F=s*s*u*u+t*t*v*v+b*(s*s*v*v+t*t*u*u)+c*s*t*u*v
p=S.Poly(F**5,t,v,s,u)
M=S.Matrix(11,11,lambda i,j:p.coeff_monomial(t**j*v**i*s**(10-j)*u**(10-i)))
assert all(M[i,j]==0 for i in range(11) for j in range(11) if (i-j)%2)
assert all(M[i,j]==M[10-i,10-j] for i in range(11) for j in range(11))
D=[]
for parity,sign,removed in [(0,1,25*(1+b)**3),(0,-1,25*(1-b)**3),(1,1,50*c**3),(1,-1,50*c**2*(1-b*b)**2)]:
    js=[j for j in range(5) if j%2==parity]
    if sign==1 and parity==1: js+=[5]
    B=S.Matrix([[M[i,j]+sign*M[i,10-j] if j!=5 else M[i,j] for j in js] for i in js])
    # The sign of a constant is irrelevant; check exact polynomial division.
    reduced=S.Poly(S.cancel(B.det()/removed),c,b)
    assert all(ij[0]%2==0 for ij,k in reduced.terms())
    D.append(S.Poly(sum(k*w**(ij[0]//2)*b**ij[1] for ij,k in reduced.terms()),b,w,domain=S.QQ).primitive()[1].as_expr())
expected={(0,1,2):(18,18),(0,1,3):(8,6),(0,2,3):(8,6),(1,2,3):(6,8)}
for ids in combinations(range(4),3):
    f,g,h=[D[i] for i in ids]
    R1=S.resultant(f,g,w); R2=S.resultant(f,h,w)
    gcd=S.Poly(S.gcd(R1,R2),b,domain=S.QQ).monic()
    m,n=expected[ids]
    assert gcd==S.Poly((b-1)**m*(b+1)**n,b,domain=S.QQ)
    print(tuple(i+1 for i in ids), 'monic gcd =', S.factor(gcd.as_expr()))

# 4. Nonsemisimple two-eigenvalue case. Distinct coefficients on the
#    triangular diagonal have no common nonzero root, apart from reversal.
q=S.Poly((1+c*x+x*x)**5,x)
assert all(q.nth(i)==q.nth(10-i) for i in range(11))
for i,j in combinations(range(2,6),2):
    g=S.Poly(S.gcd(q.nth(i),q.nth(j)),c,domain=S.QQ).monic()
    assert g.as_expr() in (S.Integer(1),c)
print('Jordan case: pairwise gcd checks OK')
print('ALL EXACT CHECKS PASSED')
