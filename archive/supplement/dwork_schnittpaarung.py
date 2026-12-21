"""Exact arithmetic for conditional Guillera constants in the Dwork model.
Does not prove rational period ratios or identify the geometric integral lattice.
Requires sympy; no network or other files required.
"""
import sympy as s
A=s.Matrix([[0,0,0,0,-1],[1,0,0,0,-1],[0,1,0,0,-1],[0,0,1,0,-1],[0,0,0,1,-1]])
B=s.Matrix([[0,0,0,0,1],[1,0,0,0,-5],[0,1,0,0,10],[0,0,1,0,-10],[0,0,0,1,5]])
Q=s.Matrix([[265,151,-119,-329,-119],[151,265,151,-119,-329],[-119,151,265,151,-119],[-329,-119,151,265,151],[-119,-329,-119,151,265]])
I=s.eye(5)
assert A.T*Q*A==B.T*Q*B==Q
c=(B-I).nullspace()[0]
C=s.Matrix.hstack(*[A**k*c for k in range(6)])
assert C.rank()==5
N=sum((s.Rational((-1)**(j+1),j)*(B-I)**j for j in range(1,5)),s.zeros(5))
assert N**5==s.zeros(5) and N.T*Q+Q*N==s.zeros(5)
assert N**4==c*c.T*Q/144
cases=[(-s.Rational(1,80**3),5418,[1,-59,221,-325,221,-59],128*s.sqrt(5)),(-s.Rational(3,4)**6,1930,[1,-5,15,-21,15,-5],s.Integer(384)),(s.Rational(3,5)**6,532,[1,-6,24,-39,31,-11],s.Rational(375,4))]
for z,d2,r,expected in cases:
    r=s.Matrix(r)
    w=(C[:,:5].T*Q).inv()*r[:5,0]
    assert C.T*Q*w==r
    norm=(w.T*Q*w)[0]
    const2=s.factor(d2**2/(2304*(1-z)*norm))
    assert const2==expected**2
    print('z=',z,'norm=',norm,'pi^4 times (D F0)^2=',const2,'positive constant=',s.sqrt(const2))
print('All exact conditional arithmetic identities passed.')
