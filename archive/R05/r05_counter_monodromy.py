"""Exact rational hypergeometric monodromy for the sextic Dwork rank-five part.

The companion model, the explicit rational Fermat class alpha, and genuine
closed conifold-loop words give a rational geometric basis.  This does not
identify the full geometric integral lattice or construct a new Hodge point.
The geometric identification uses Katz/Levelt and the 108-plane orbit alpha.
"""
import json
import sympy as s
from math import gcd,lcm
from functools import reduce

A=s.Matrix([[0,0,0,0,-1],
            [1,0,0,0,-1],
            [0,1,0,0,-1],
            [0,0,1,0,-1],
            [0,0,0,1,-1]])
B=s.Matrix([[0,0,0,0,1],
            [1,0,0,0,-5],
            [0,1,0,0,10],
            [0,0,1,0,-10],
            [0,0,0,1,5]])
I=s.eye(5)
C=A.inv()*B
assert A**6==I and C*C==I and (C-I).rank()==1
assert (B-I)**5==s.zeros(5) and (B-I)**4!=s.zeros(5)

xs=s.symbols('q:15'); Q=s.zeros(5); k=0
for i in range(5):
    for j in range(i,5):Q[i,j]=Q[j,i]=xs[k];k+=1
eq=list(A.T*Q*A-Q)+list(B.T*Q*B-Q)
mat,_=s.linear_eq_to_matrix(eq,xs)
null=mat.nullspace()
assert len(null)==1
v=null[0];den=reduce(lcm,[int(x.q) for x in v],1)
ints=[int(den*x) for x in v];g=reduce(gcd,ints)
ints=[x//g for x in ints]
Q=Q.subs(dict(zip(xs,ints)))
assert A.T*Q*A==Q and B.T*Q*B==Q and Q.det()!=0

U=B-I
N=sum((s.Rational((-1)**(j+1),j)*U**j for j in range(1,5)),s.zeros(5))
assert N.T*Q+Q*N==s.zeros(5)

def flat(X):return s.Matrix(list(X))
lie=[]
def insert(X):
    if X==s.zeros(5):return False
    M=s.Matrix.hstack(*[flat(Y) for Y in lie],flat(X))
    if M.rank()>len(lie):lie.append(X);return True
    return False
for j in range(6):insert(A**j*N*A**(-j))
changed=True
while changed:
    changed=False
    old=list(lie)
    for X in old:
        for Y in old:
            if insert(X*Y-Y*X):changed=True
assert len(lie)==10
for X in lie:assert X.T*Q+Q*X==s.zeros(5)

# alpha is the primitive average of one 108-plane orbit at Fermat.  It has
# alpha^2=1/6 and eigenvalue -1 under the order-six Fermat symmetry.  Thus its
# companion-model line is Q*v.  Each A^j*C*A^{-j} has zero covering character
# for z=psi^{-6}, hence is represented by a closed loop in the psi-family.
v=s.Matrix([1,0,1,0,1])
assert A*v==-v and (A+I).rank()==4
assert (v.T*Q*v)[0]==81
conifold_words=[A**j*C*A**(-j) for j in range(4)]
conifold_basis=s.Matrix.hstack(v,*[T*v for T in conifold_words])
assert conifold_basis.det()==243
for T in conifold_words:
    assert T*T==I and (T-I).rank()==1 and T.T*Q*T==Q
geometric_conifold_Gram=conifold_basis.T*Q*conifold_basis/486

if __name__=='__main__':
    x=s.symbols('x')
    # Exact inertia by rational symmetric elimination; here LDL succeeds.
    L,D=Q.LDLdecomposition(hermitian=False)
    assert L*D*L.T==Q
    signs=[s.sign(D[i,i]) for i in range(5)]
    print(json.dumps({'A':A.tolist(),'B':B.tolist(),'reflection_C':C.tolist(),
      'invariant_form_Q':Q.tolist(),'det_Q':int(Q.det()),
      'LDL_diagonal':[str(D[i,i]) for i in range(5)],
      'inertia_positive_negative':[signs.count(1),signs.count(-1)],
      'Lie_algebra_dimension':len(lie),
      'characteristic_A':str(A.charpoly(x).as_expr()),
      'characteristic_B':str(B.charpoly(x).as_expr()),
      'Fermat_alpha_eigenvector':list(v),
      'conifold_loop_matrices':[T.tolist() for T in conifold_words],
      'geometric_rational_basis_columns':conifold_basis.tolist(),
      'basis_determinant':int(conifold_basis.det()),
      'basis_geometric_Gram':geometric_conifold_Gram.tolist(),
      'scope':'geometric rational basis via the explicit Fermat alpha and closed conifold monodromy; full connected orthogonal monodromy; no new Hodge point constructed'},
      default=str,indent=2))
