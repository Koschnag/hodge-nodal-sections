#!/usr/bin/env python3
"""Verify the coordinate-free three-form obstruction used after R37.

This verifies polynomial identities.  Its application uses the separately
proved R37 exclusion of an even fixed form with an exchanged pair.
"""
from pathlib import Path
from itertools import combinations
import json
import sympy as s
x,y=s.symbols('x y')
A,B,C,D,E,F=s.symbols('A B C D E F')
Q0,Q1,Q2=s.symbols('Q0 Q1 Q2')
u,v,w,z=s.symbols('u v w z')
alpha=s.symbols('alpha')

def quad(co):return co[0]*x*x+co[1]*x*y+co[2]*y*y
def disc(co):return co[1]**2-4*co[0]*co[2]
def pairing(f,g):return f[1]*g[1]-2*(f[0]*g[2]+g[0]*f[2])
def invariant(f,g,h):return pairing(f,g)**2*disc(h)-pairing(f,h)**2*disc(g)
def pull(co,M):
    poly=s.Poly(quad(co).subs({x:M[0,0]*x+M[0,1]*y,
                            y:M[1,0]*x+M[1,1]*y},simultaneous=True),x,y)
    return s.Matrix([poly.coeff_monomial(mon) for mon in [x*x,x*y,y*y]])
def zero(poly):assert s.expand(poly)==0
def zeros(vec):
    for q in vec:zero(q)
def resultant(f,g):
    A0,B0,C0=f;A1,B1,C1=g
    return s.det(s.Matrix([[A0,B0,C0,0],[0,A0,B0,C0],
                          [A1,B1,C1,0],[0,A1,B1,C1]]))

f=s.Matrix([A,B,C]);g=s.Matrix([D,E,F]);q=s.Matrix([Q0,Q1,Q2])
zero(pairing(f,f)-disc(f))
zero(disc(f+g)-disc(f)-2*pairing(f,g)-disc(g))
res=resultant(f,g)
zero(4*res-pairing(f,g)**2+disc(f)*disc(g))
J=s.Matrix([[-Q1,-2*Q2],[2*Q0,Q1]])
zeros(J*J-disc(q)*s.eye(2))
zero(J.det()+disc(q))
zero(s.trace(J))
zeros(pull(f,J)-disc(q)*f+2*pairing(q,f)*q)

T=s.Matrix([[u,v],[w,z]])
zero(disc(pull(f,T))-T.det()**2*disc(f))
zero(pairing(pull(f,T),pull(g,T))-T.det()**2*pairing(f,g))

aa=s.symbols('A0:3');bb=s.symbols('B0:3');cc=s.symbols('C0:3')
fi,fj,fk=[s.Matrix([aa[i],bb[i],cc[i]]) for i in range(3)]
q=fj-alpha*fk
dq=disc(q)
Ej=alpha*alpha*disc(fk)-disc(fj)
Jq=s.Matrix([[-q[1],-2*q[2]],[2*q[0],q[1]]])
zero(dq-disc(fj)-alpha*alpha*disc(fk)+2*alpha*pairing(fj,fk))
zero(16*alpha*alpha*resultant(fj,fk)-(Ej-dq)**2+4*disc(fj)*dq)
zeros(pull(fi,Jq)-dq*fi+2*(pairing(fi,fj)-alpha*pairing(fi,fk))*q)
zeros(pull(fj,Jq)-alpha*dq*fk-Ej*q)
zeros(alpha*pull(fk,Jq)-dq*fj-Ej*q)
zero(pairing(fi,fj)**2*disc(fk)-pairing(fi,fk)**2*disc(fj)
     -invariant(fi,fj,fk))

li,lj,lk=s.symbols('lambda_i lambda_j lambda_k')
zero(invariant(li*fi,lj*fj,lk*fk)-li*li*lj*lj*lk*lk*invariant(fi,fj,fk))
zero(invariant(fi,fk,fj)+invariant(fi,fj,fk))
# The GL2 weight six follows from the independently checked weights two
# of both D and Delta, with three such factors in each invariant term.
weight=s.symbols('det_T')
zero((weight**2*pairing(fi,fj))**2*(weight**2*disc(fk))
     -(weight**2*pairing(fi,fk))**2*(weight**2*disc(fj))
     -weight**6*invariant(fi,fj,fk))

bj,bk,dj,dk=s.symbols('b_j b_k d_j d_k')
zero(invariant(s.Matrix([0,1,0]),s.Matrix([1,bj,dj]),s.Matrix([1,bk,dk]))
     -4*(dj*bk*bk-dk*bj*bj))

all_A=s.symbols('a0:5');all_B=s.symbols('b0:5');all_C=s.symbols('c0:5')
five=[s.Matrix([all_A[i],all_B[i],all_C[i]]) for i in range(5)]
factors=[]
for i in range(5):
    for j,k in combinations([q for q in range(5) if q!=i],2):
        value=s.expand(invariant(five[i],five[j],five[k]))
        assert value!=0
        assert s.Poly(value,*(all_A+all_B+all_C)).total_degree()==6
        for index in range(5):
            degree=s.Poly(value,all_A[index],all_B[index],all_C[index]).total_degree()
            assert degree==(2 if index in [i,j,k] else 0)
        factors.append({'i':i,'j':j,'k':k,'polynomial':str(value)})
assert len(factors)==30
out={
 'status':'all algebraic identities verified exactly over QQ',
 'discriminant':'B^2-4*A*C',
 'pairing':'B_f*B_g-2*(A_f*C_g+A_g*C_f)',
 'resultant_identity':'4*Res(f,g)=D(f,g)^2-Delta(f)*Delta(g)',
 'matrix':'[[-B_q,-2*C_q],[2*A_q,B_q]]',
 'square_identity':'J_q^2=Delta(q)*I',
 'pullback_identity':'J_q^*f=Delta(q)*f-2*D(q,f)*q',
 'nondegeneracy_identity':'16*alpha^2*Res(f_j,f_k)=(alpha^2*Delta_k-Delta_j-Delta_q)^2-4*Delta_j*Delta_q',
 'scaling_weight':'lambda_i^2*lambda_j^2*lambda_k^2',
 'coordinate_weight':'det(T)^6',
 'xy_chart_simplification':'I_{0;jk}=4*(d_j*b_k^2-d_k*b_j^2)',
 'count':len(factors),
 'thirty_factors':factors,
 'logical_dependency':'I=0 constructs a nontrivial involution with f_i in its even eigenspace and exchanging f_j,f_k. The conclusion that all thirty factors are nonzero uses the separately proved R37 exclusion under the research problem hypotheses.'
}
Path(__file__).with_name('invariant_obstruction_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: polarized discriminant and exact homogeneous resultant normalization.')
print('PASS: J_q square, determinant, trace and pullback formula.')
print('PASS: alpha construction, nondegeneracy and exchanged-form identities.')
print('PASS: individual scaling and GL2 covariance weights; xy-chart simplification.')
print('PASS: all thirty index choices, degree six and multidegree (2,2,2).')
