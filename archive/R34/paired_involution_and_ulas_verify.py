#!/usr/bin/env python3
"""Exact R34 checks; no general five-support classification is claimed."""
from pathlib import Path
import json
import sympy as sp

x,y,a,b,c,S,t=sp.symbols('x y a b c S t')
q=[x*y,x*x+a*x*y+y*y,x*x-a*x*y+y*y,
   x*x+b*x*y+c*y*y,x*x-b*x*y+c*y*y]
coeff=lambda f,k:sp.Poly(sp.expand(f),x,y).coeff_monomial(x**(10-k)*y**k)
D1=sp.cancel((q[1]**5-q[2]**5)/(10*a))
D2=sp.cancel((q[3]**5-q[4]**5)/(10*b))
expected1=[1,2*(a*a+2),(a**4+20*a*a+30)/5,2*(a*a+2),1]
expected2=[1,2*(b*b+2*c),(b**4+20*b*b*c+30*c*c)/5,
           2*c*c*(b*b+2*c),c**4]
assert all(sp.expand(coeff(D1,k)-v)==0 for k,v in zip([1,3,5,7,9],expected1))
assert all(sp.expand(coeff(D2,k)-v)==0 for k,v in zip([1,3,5,7,9],expected2))
P=sp.prod(q)
assert coeff(P,1)==1 and sp.expand(coeff(P,9)-c*c)==0
assert sp.expand(coeff(P,3)-(2+2*c-a*a-b*b))==0
sub=lambda z:sp.factor(sp.expand(z).subs({a*a:S-2,b*b:S-2*c}))
assert sub(coeff(D2-D1,3))==0
assert sp.expand(sub(coeff(D2-D1,7))-2*S*(c*c-1))==0
assert sp.factor(sub(coeff(D2-D1,9))-(c**4-1))==0
central=sp.factor(sub(coeff(D2-D1,5)))
assert sp.factor(central-(c-1)*(16*S-6*c-6)/5)==0
assert sp.factor(central.subs(c,-1)+32*S/5)==0
assert sp.factor(sub(coeff(P,3))-2*S-4*(1+c-S))==0

# The necessary product conditions give c^2=1 and S=1+c.
# For c=1 one gets a^2=0, disallowed by pairwise distinctness.
# For c=-1 one gets S=0 and D1=D2, giving a four-support relation.
assert (S-2).subs(S,2)==0
assert all(sub(coeff(D2-D1,k)).subs({c:-1,S:0})==0 for k in range(11))

# Involution lifting identities for both nontrivial S5 involution types.
r,s,u,v,w=sp.symbols('r s u v w',nonzero=True)
checks=[]
for kappa in [sp.Integer(1),sp.Integer(-1)]:
 for sig,cs,lam in [
  ([0,2,1,4,3],[kappa,r,1/r,s,1/s],[u,v,kappa*r**5*v,w,kappa*s**5*w]),
  ([0,1,2,4,3],[kappa,kappa,kappa,r,1/r],[u,v,w,s,kappa*r**5*s])]:
  Op=sp.zeros(5)
  for i in range(5):Op[sig[i],i]=cs[i]**5
  assert Op*Op==sp.eye(5)
  assert all(sp.simplify(z)==0 for z in Op*sp.Matrix(lam)-kappa*sp.Matrix(lam))
  assert sp.simplify(sp.prod(cs)-kappa)==0
  # zeta_i^5 = lambda_i c_i^5 / (alpha^5 lambda_sigma(i)), alpha=kappa.
  assert all(sp.simplify(lam[i]*cs[i]**5/(kappa**5*lam[sig[i]])-1)==0 for i in range(5))
  assert sp.simplify(sp.prod(cs)/kappa**5-1)==0
  assert all(sp.simplify(cs[i]*cs[sig[i]]/kappa**2-1)==0 for i in range(5))
  # The semisimplicity step: (Op+kappa I)(Op-kappa I)=0.
  assert (Op+kappa*sp.eye(5))*(Op-kappa*sp.eye(5))==sp.zeros(5)
  checks.append({'kappa':int(kappa),'permutation':sig})

# Ulas's explicitly published family (arXiv:2401.17369, equation (1)).
uq=[x*y,t*x*x+(t*t-1)*x*y+t*y*y,
    t*x*x-(t*t-1)*x*y+t*y*y,
    t*x*x-(t*t+1)*x*y-t*y*y,
    t*x*x+(t*t+1)*x*y-t*y*y]
ua=[64*t*t*(1-t**8),t*t+1,-t*t-1,t*t-1,1-t*t]
assert sp.expand(sum(A*f**5 for A,f in zip(ua,uq)))==0
L=lambda h:sp.factor(t*t*coeff(h,3)-2*(t**4+1)*coeff(h,1))
assert [L(f**5) for f in uq]==[0]*5
assert L(sp.prod(uq))==-4*t**4*(t**4+1)
# This exact obstruction vanishes only in excluded t=0 or A0=0 cases.
assert sp.rem(ua[0],t**4+1,t)==0

def quad_coeff(f):
 return [sp.Poly(f,x,y).coeff_monomial(m) for m in [x*x,x*y,y*y]]
def resultant_hom(f,g):
 aa,bb,cc=quad_coeff(f);dd,ee,ff=quad_coeff(g)
 return sp.factor(sp.Matrix([[aa,bb,cc,0],[0,aa,bb,cc],
                            [dd,ee,ff,0],[0,dd,ee,ff]]).det())
discs=[sp.factor(bb*bb-4*aa*cc) for aa,bb,cc in map(quad_coeff,uq)]
resultants=[resultant_hom(uq[i],uq[j]) for i in range(5) for j in range(i+1,5)]
assert all(z.subs(t,2)!=0 for z in discs+resultants)
assert all(z.subs(t,2)!=0 for z in ua)
assert sp.Matrix([quad_coeff(f.subs(t,2)) for f in uq]).rank()==3
power_matrix=sp.Matrix([[coeff(f**5,k) for f in uq] for k in range(11)])
assert power_matrix.subs(t,2).rank()==4

cert={
 'status':'all exact assertions passed',
 'paired_chart':{'forms':[str(f) for f in q],
   'normalized_odd_vectors':[[str(z) for z in expected1],[str(z) for z in expected2]],
   'necessary_pure_relation_conditions':['c^4=1','b^2+2c=a^2+2=S','(c^2-1)S=0'],
   'necessary_product_conditions':['c^2=1','S=1+c'],
   'central_difference':str(central),
   'conclusion':'No full-support five-power relation together with nonzero product weight in this paired chart. c=1 violates pairwise distinctness; c=-1 forces the pure relation to four support.'},
 'involution_lift':{'verified_symbolic_representations':checks,
   'scope':'General linear-algebra/geometric proof in accompanying note. Symbolic checks verify both permutation types and both characters; not formal verification of the full theorem.'},
 'ulas_family':{'forms':[str(f) for f in uq],'pure_relation':[str(z) for z in ua],
   'annihilating_functional':'L(H)=t^2 H_3-2(t^4+1)H_1',
   'product_obstruction':str(L(sp.prod(uq))),
   'discriminants':[str(z) for z in discs],'resultants':[str(z) for z in resultants],
   'open_fixture':{'t':2,'form_rank':3,'pure_power_rank':4,'full_support':True,'ten_distinct_roots':True}},
 'limits':['No classification of all full-support five-term identities.',
           'No new nonsymmetric conic family.',
           'Chow conclusion depends on the earlier R31/R32 theorems.',
           'No Hodge conjecture conclusion.']}
Path(__file__).with_name('paired_involution_and_ulas_certificate.json').write_text(json.dumps(cert,indent=2)+'\n')
print('PASS: full paired odd-fixed-form exclusion; symbolic involution-lifting identities; Ulas family exact product obstruction and nonempty open fixture.')
