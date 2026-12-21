#!/usr/bin/env python3
"""Exact seven-shape-variable reduction and a full-open modular certificate.

General equivalence is the cofactor identity explained in the accompanying
derivation. No global component classification or nonsymmetric existence is
claimed. The sample is a known symmetric conic.
"""
from pathlib import Path
import json
import sympy as s

X,Y,ell,b3,d3,b4,d4,b5,d5=s.symbols('X Y ell b3 d3 b4 d4 b5 d5')
variables=[ell,b3,d3,b4,d4,b5,d5]
forms=[X*Y,(X-Y)*(X-ell*Y),X**2+b3*X*Y+d3*Y**2,
       X**2+b4*X*Y+d4*Y**2,X**2+b5*X*Y+d5*Y**2]
columns=[s.Poly(f**5,X,Y) for f in forms]+[s.Poly(-s.prod(forms),X,Y)]
M=s.Matrix([[f.coeff_monomial(X**(10-i)*Y**i) for f in columns] for i in range(11)])
assert M[:,0]==s.eye(11)[:,5]
N=M[:,1:]
pivot=[0,1,2,3]
remaining=[4,6,7,8,9,10]
point={ell:5,b3:12,d3:14,b4:6,d4:15,b5:3,d5:9}
p=17
at=lambda m:m.subs(point).applyfunc(lambda z:int(z)%p)
Nv=at(N)
J=Nv.extract(pivot,range(5))
cofactor=lambda j:(-1)**j*int(J[:,[k for k in range(5) if k!=j]].det())%p
v=s.Matrix([cofactor(j) for j in range(5)])
lambda1=int(-(Nv[5,:]*v)[0])%p
weights=s.Matrix([lambda1]+list(v))
assert all(int(z)%p==0 for z in at(M)*weights)
assert lambda1==2 and list(v)==[8,12,16,15,12]
assert all(int(z)%p for z in weights)
Delta=int(J[:,:4].det())%p
assert Delta==12 and int(v[4])==Delta
assert [int(z)*pow(lambda1,-1,p)%p for z in weights]==[1,4,6,8,16,6]

# Differentiate the four-by-four cofactor determinants exactly at the sample.
# For each variable, multilinearity gives sum of determinants with one row
# replaced by that row's derivative; no finite-difference approximation.
dN=[at(N.diff(var)) for var in variables]
dv=s.zeros(5,7)
dlambda=[]
for k in range(7):
    dJ=dN[k].extract(pivot,range(5))
    for j in range(5):
        keep=[a for a in range(5) if a!=j]
        C=J[:,keep];dC=dJ[:,keep]
        value=0
        for row in range(4):
            replaced=C.copy();replaced[row,:]=dC[row,:]
            value+=int(replaced.det())
        dv[j,k]=((-1)**j*value)%p
    dlambda.append(int(-(dN[k][5,:]*v+Nv[5,:]*dv[:,k])[0])%p)

jac=s.Matrix([[int((dN[k][row,:]*v+Nv[row,:]*dv[:,k])[0])%p
               for k in range(7)] for row in remaining])
mu=int(v[4])
den=pow(5,5,p)*lambda1
for i in range(4):den=den*int(v[i])%p
eta5=pow(mu,5,p)*pow(den,-1,p)%p
assert eta5==pow(3,5,p)==5
deta5=[]
for k in range(7):
    logarithmic=5*int(dv[4,k])*pow(mu,-1,p)-dlambda[k]*pow(lambda1,-1,p)
    logarithmic-=sum(int(dv[i,k])*pow(int(v[i]),-1,p) for i in range(4))
    deta5.append(eta5*logarithmic%p)
extended=jac.col_join(s.Matrix([deta5]))
det7=int(extended.det())%p
assert det7!=0

# The sample is in the open set with ten distinct coordinate roots.
fv=[s.Poly(f.subs(point),X,Y,modulus=p) for f in forms]
abc=[[int(f.coeff_monomial(m))%p for m in [X**2,X*Y,Y**2]] for f in fv]
discriminants=[(b*b-4*a*c)%p for a,b,c in abc]
resultants=[]
for i in range(5):
    for j in range(i+1,5):
        a,b,c=abc[i];d,e,f=abc[j]
        syl=s.Matrix([[a,b,c,0],[0,a,b,c],[d,e,f,0],[0,d,e,f]])
        resultants.append(int(syl.det())%p)
assert all(discriminants) and all(resultants)
rank_minor=int(s.Matrix(abc[:3]).det())%p
assert rank_minor!=0

# Independently produced actual coordinate forms and quintic identity.
actual=[X*Y,4*X**2+10*X*Y+3*Y**2,10*X**2+X*Y+4*Y**2,
        9*X**2+3*X*Y+16*Y**2,16*X**2+14*X*Y+8*Y**2]
scales=[1,4,10,9,16]
assert all(s.Poly(q-a*f.subs(point),X,Y,modulus=p).is_zero for q,a,f in zip(actual,scales,forms))
assert s.Poly(sum(q**5 for q in actual)-15*s.prod(actual),X,Y,modulus=p).is_zero
assert [pow(a,5,p) for a in scales]==[1,4,6,8,16]
assert 5*3*s.prod(scales)%p==6

system={
 'status':'exact rank-patch formulation; global component classification NOT performed',
 'variables':[str(t) for t in variables],
 'forms':[str(f) for f in forms],
 'coefficient_matrix':[[str(M[i,j]) for j in range(6)] for i in range(11)],
 'row_monomial':'row j corresponds to X^(10-j)*Y^j; first column is e_5',
 'N':'columns 1 through 5 in zero-based indexing of M',
 'pivot_rows':pivot,'remaining_rows':remaining,
 'kernel':'v_j=(-1)^j det(N[pivot_rows, columns other than j]), j=0,...,4',
 'weights':'lambda_1=-N[row 5]*v; (lambda_2,lambda_3,lambda_4,lambda_5,mu)=v',
 'six_equations':'N[row]*v=0 for row in remaining_rows; equivalently the six five-by-five determinants obtained by appending that row to the four pivot rows',
 'open_conditions':['rank of the four pivot rows is 4','all lambda_i and mu nonzero','five quadratic forms span dimension 3','all five discriminants and ten pairwise homogeneous resultants nonzero'],
 'specific_verified_patch':'Delta=det(N[pivot_rows, first four columns]) != 0, so mu=Delta !=0',
 'eta_fifth_power':'mu^5/(5^5*lambda_1*lambda_2*lambda_3*lambda_4*lambda_5)',
 'exceptions':'Other pivot charts, rank at most 3 of N with row5 removed, zero weights, tangency/shared-root boundaries, and all nonsymmetric component classification remain unclassified.'}
out=Path(__file__).parent
(out/'seven_shape_system.json').write_text(json.dumps(system,indent=2)+'\n')
cert={'status':'all exact assertions passed','prime':p,
 'shape_point':{str(k):v for k,v in point.items()},'eta':3,'eta5':eta5,
 'pivot_rows':pivot,'Delta':Delta,'kernel_v':list(map(int,v)),
 'lambda1':lambda1,'normalized_kernel':[1,4,6,8,16,6],
 'six_equation_jacobian':[[int(z) for z in jac.row(i)] for i in range(6)],
 'eta5_derivative':deta5,'extended_determinant_mod17':det7,
 'coordinate_discriminants':discriminants,'pairwise_resultants':resultants,'rank_minor':rank_minor,
 'actual_coordinate_forms':[str(q) for q in actual],
 'scope':'The fixture is a known symmetric I2 conic. The nonzero determinants are exact modular certificates of rank and of a characteristic-zero nonempty etale patch, NOT a global absence or existence result for nonsymmetric conics.'}
(out/'linear_weights_certificate.json').write_text(json.dumps(cert,indent=2)+'\n')
print('PASS: exact linear-weight reduction; seven-shape full-open fixture; six-equation and eta^5 differential certificate.')
print('Delta=',Delta,'extended determinant mod17=',det7,'eta^5=',eta5)
