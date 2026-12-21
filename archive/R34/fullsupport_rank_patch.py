#!/usr/bin/env python3
"""Prepare the exact remaining rank-three full-support system; do not solve it."""
from pathlib import Path
import itertools,json
import sympy as s
X,Y,ell,b3,d3,b4,d4,b5,d5=s.symbols('X Y ell b3 d3 b4 d4 b5 d5')
variables=[ell,b3,d3,b4,d4,b5,d5]
forms=[X*Y,(X-Y)*(X-ell*Y),X**2+b3*X*Y+d3*Y**2,
       X**2+b4*X*Y+d4*Y**2,X**2+b5*X*Y+d5*Y**2]
columns=[s.Poly(f**5,X,Y) for f in forms]+[s.Poly(-s.prod(forms),X,Y)]
M=s.Matrix([[f.coeff_monomial(X**(10-i)*Y**i) for f in columns] for i in range(11)])
N=M[:,1:]
row_labels=[i for i in range(11) if i!=5]
B=N[row_labels,:]
assert M[:,0]==s.eye(11)[:,5]
fixtures=[]
for p,values,pure_full,product_ok in [
 (7,[3,1,3,5,6,6,5],False,True),
 (11,[5,6,5,10,6,1,6],True,False)]:
 point=dict(zip(variables,values))
 n=N.subs(point).applyfunc(lambda v:int(v)%p)
 bb=n[row_labels,:];C=bb[:,:3];q=bb[:,3];h=-bb[:,4]
 R=[0,1,2];A=C[R,:];delta=int(A.det())%p
 assert delta!=0
 ai=A.inv_mod(p)
 rtail=(-ai*q[R,:]).col_join(s.Matrix([1]))
 ltail=(ai*h[R,:]).col_join(s.Matrix([0]))
 r=s.Matrix([-(n[5,:4]*rtail)[0]]).col_join(rtail).applyfunc(lambda v:int(v)%p)
 lam=s.Matrix([-(n[5,:4]*ltail)[0]-n[5,4]]).col_join(ltail).applyfunc(lambda v:int(v)%p)
 Z=(q-C*ai*q[R,:]).row_join(h-C*ai*h[R,:]).applyfunc(lambda v:int(v)%p)
 assert all(int(v)%p==0 for v in Z[:,0])
 assert all(int(v)%p!=0 for v in r)==pure_full
 assert all(int(v)%p==0 for v in Z[:,1])==product_ok
 mm=M.subs(point).applyfunc(lambda v:int(v)%p)
 assert all(int(v)%p==0 for v in mm[:,:5]*r)
 for u in range(p):
  residual=mm*(lam+u*r).col_join(s.Matrix([1]))
  assert all(int(v)%p==0 for v in residual)==product_ok
 # Direct 4x4 minors equal det(A) times each Schur residual.
 for j in [i for i in range(10) if i not in R]:
  for col,vec in [(3,q),(4,h)]:
   mat=C[R+[j],:].row_join(vec[R+[j],:])
   assert (int(mat.det())-delta*int(Z[j,col-3]))%p==0
 fs=[s.Poly(f.subs(point),X,Y,modulus=p) for f in forms]
 abc=[[int(f.coeff_monomial(t))%p for t in (X*X,X*Y,Y*Y)] for f in fs]
 assert all((b*b-4*a*c)%p for a,b,c in abc)
 for (a,b,c),(d,e,f) in itertools.combinations(abc,2):
  assert int(s.Matrix([[a,b,c,0],[0,a,b,c],[d,e,f,0],[0,d,e,f]]).det())%p
 fixtures.append({'prime':p,'shape':values,'pivot_rows_reduced':R,'Delta':delta,
  'pure_relation':list(map(int,r)),'particular_lambda_mu1':list(map(int,lam)),
  'pure_relation_full_support':pure_full,'product_in_span':product_ok,
  'schur_residual':[[int(v) for v in row] for row in Z.tolist()]})

system={
 'status':'exact remaining full-support rank-three formulation; global existence not solved',
 'variables':[str(v) for v in variables],'forms':[str(f) for f in forms],
 'B':[[str(v) for v in row] for row in B.tolist()],
 'B_row_monomial_indices':row_labels,
 'C':'first three columns of B, corresponding to f2^5,f3^5,f4^5 modulo f1^5',
 'q':'fourth column of B, corresponding to f5^5 modulo f1^5',
 'h':'negative of fifth column of B, corresponding to P modulo f1^5',
 'rank_reason':'Unique relation has all five entries nonzero, so every four pure-power columns are independent. Hence C has rank three.',
 'patches':'Choose any of 120 three-row subsets R with Delta=det(C_R) nonzero. No additional pivot-column choices are needed.',
 'fourteen_equations':'For each of the seven rows j outside R, det([C_R q_R; C_j q_j])=0 and det([C_R h_R; C_j h_j])=0.',
 'pure_kernel':'r5=1; (r2,r3,r4)^t=-C_R^{-1}q_R; r1=-sum_{i=2}^5 r_i [X^5Y^5]f_i^5.',
 'particular_weights':'lambda5^0=0; (lambda2^0,lambda3^0,lambda4^0)^t=C_R^{-1}h_R; lambda1^0=[X^5Y^5]P-sum_{i=2}^4 lambda_i^0 [X^5Y^5]f_i^5.',
 'all_weights_mu1':'lambda_i(u)=lambda_i^0+u*r_i; exclude their finitely many zeros.',
 'eta_fifth_power':'1/(5^5*product_i(lambda_i^0+u*r_i)); a degree-five rational map in u because product_i r_i is nonzero.',
 'open_conditions':['Delta != 0','all r_i !=0','form span rank three','five discriminants !=0','ten pairwise homogeneous resultants !=0'],
 'scope':'A single characteristic-zero point of this exact open system would give a dominant Dwork conic family after finite fifth-root covers, with trivial monomial stabilizer by R34. Existence/emptiness remains open. This is not a Chow or Hodge construction.'}
out=Path(__file__).parent
(out/'next_fullsupport_rank3_system.json').write_text(json.dumps(system,indent=2)+'\n')
(out/'fullsupport_rank_patch_certificate.json').write_text(json.dumps({'status':'all exact patch and boundary-gate assertions passed','fixtures':fixtures,'scope':system['scope']},indent=2)+'\n')
print('PASS: exact 14-equation rank patch, determinant identities, full-support/product gates, and complete affine weight reconstruction.')
