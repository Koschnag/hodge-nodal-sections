#!/usr/bin/env python3
"""Exact certificate for the e=-c, h!=d even-fixed subfamily.

No numerical sampling and no external source input.  The adjacent
odd_membership.json contains five explicitly checkable ideal identities.
Only rational polynomial expansion is needed for their verification.
"""
import json
from pathlib import Path
import sympy as z

ROOT = Path(__file__).resolve().parent
x,y,u,Z,a,b,c,d,h,B,C,s,p,t = z.symbols('x y u Z a b c d h B C s p t')
checks=[]
def check(name, expr):
    assert z.expand(expr)==0, (name,z.factor(expr))
    checks.append(name)

def D(v,Q):
    return z.Matrix([1,4*v+2*Q,6*v*v+4*v*Q+Q*Q/5,
                     4*v**3+2*v*v*Q,v**4])

# Derive normalized odd coefficient vectors from an actual fifth power.
q=x*x+u*x*y+d*y*y
odd=z.expand((q**5-q.subs(x,-x)**5)/2)
for j,k in enumerate([1,3,5,7,9]):
    raw=z.cancel(odd.coeff(x,10-k).coeff(y,k)/(5*u))
    check('normalized_odd_coefficient_'+str(k),raw-D(d,u*u)[j])

forms=[x*x+a*y*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,
       x*x+c*x*y+d*y*y,x*x-c*x*y+h*y*y]
P=z.prod(forms)
Podd=z.expand((P-P.subs(x,-x))/2)
check('odd_product_factorization',Podd-c*(h-d)*x*y**3*(x*x+a*y*y)*
      ((x*x+y*y)**2-b*b*x*x*y*y))
W=z.Matrix([0,1,a+2-B,1+a*(2-B),a])
for j,k in enumerate([1,3,5,7,9]):
    check('odd_product_coefficient_'+str(k),
          Podd.coeff(x,10-k).coeff(y,k)-c*(h-d)*W[j].subs(B,b*b))

# The two last odd vectors are independent if h!=d, since their first
# coordinates are 1 and their second coordinates differ by 4(h-d).
V=z.Matrix([0,4,4*C+6*s,2*C*s+4*(s*s-p),s*(s*s-2*p)])
for j in range(5):
    check('divided_difference_'+str(j),
          D(h,C)[j]-D(d,C)[j]-(h-d)*V[j].subs({s:d+h,p:d*h}))

# A=D(1,B) lies on the affine line through D(d,C),D(h,C).
# Its second coordinate fixes t=(B-C+2)/2.  The remaining interpolants:
interpolant=z.Matrix([1,4*t+2*C,
                     C*C/5-6*p+(6*s+4*C)*t,
                     -(4*s+2*C)*p+(4*(s*s-p)+2*C*s)*t,
                     -p*(s*s-p)+s*(s*s-2*p)*t])
for j in range(5):
    check('secant_interpolant_'+str(j),
          (D(d,C)[j]+(t-d)*V[j]-interpolant[j]).subs({s:d+h,p:d*h}))

# W=V/4.  The first two nontrivial product equations solve linearly
# for a and p, with B=C+2t-2.  The third is F0=0.
B0=C+2*t-2
a0=2*C+z.Rational(3,2)*s+2*t-4
p0=z.expand(s*s+C*s/2-1-a0*(2-B0))
check('first_product_equation',a0+2-B0-C-z.Rational(3,2)*s)
check('second_product_equation',1+a0*(2-B0)-s*s+p0-C*s/2)
F=[z.expand(4*a0-s*(s*s-2*p0)),
   z.expand((B0*B0+20*B0+30-C*C+30*p0-5*(6*s+4*C)*t)/2),
   z.expand((2*B0+4+(4*s+2*C)*p0-(4*(s*s-p0)+2*C*s)*t)/2),
   z.expand(1+p0*(s*s-p0)-s*(s*s-2*p0)*t)]
check('F0_factorization',F[0]-(2*C+s+2*t-4)*(2*C*s+s*s+4*s*t-8*s+4))
for j,scale in [(2,z.Rational(5,2)),(3,z.Rational(1,2)),(4,1)]:
    check('secant_remainder_F'+str(j-1),F[j-1]-scale*
          (D(1,B0)[j]-interpolant[j]).subs(p,p0))

K=[s*(s-2)*(t-1),
   -24*C+3*s**3-6*s*s-4*s*t-8*s-24*t+48,
   30*C*C+30*C*s-90*C+15*s*s-23*s*t-37*s+6*t+54,
   (t-1)*(10*C+11*s-22),
   (t-1)*(3*s-5*t-1)]

# Explicit exact membership, independent of any Groebner implementation.
data=json.loads((ROOT/'odd_membership.json').read_text())
for i,f in enumerate(F):
    check('membership_input_F'+str(i),f-z.sympify(data['F'][i]))
for j,k in enumerate(K):
    check('membership_target_K'+str(j),k-z.sympify(data['K'][j]))
    mult=list(map(z.sympify,data['representations'][j]))
    check('explicit_ideal_membership_K'+str(j),
          sum(m*f for m,f in zip(mult,F))-k)

# A second, small exact Groebner recomputation verifies the recorded basis.
GB=z.groebner(F,C,t,s,order='grevlex',domain=z.QQ)
KG=z.groebner(K,C,t,s,order='grevlex',domain=z.QQ)
assert list(GB.polys)==list(KG.polys)
checks.append('identical_exact_reduced_groebner_bases')

# Purely algebraic finishing identities; inequalities are used in the proof.
# a!=0 and 4a=s(s^2-2p) imply s!=0.
# If t!=1, K0 gives s=2; K4 then gives t=1, a contradiction.
check('t_exception_at_s2',K[4].subs(s,2)+5*(t-1)**2)
C0=(s-2)**2*(s+2)/8
check('C_reconstruction_at_t1',K[1].subs(t,1)+24*(C-C0))
Q=s*s+2*s+4
check('final_univariate_factorization',K[2].subs({t:1,C:C0})-
      z.Rational(15,32)*s*(s-2)**3*Q)
# C!=0 excludes s=2.  Thus Q=0 and the following reductions apply.
for name,value,target in [('C',C0,3),('B',B0.subs({t:1,C:C0}),3),
                          ('p',p0.subs({t:1,C:3}),s-1),
                          ('a',a0.subs({t:1,C:3}),3*s/2+4)]:
    check('exceptional_'+name,z.rem(value-target,Q,s))
v=z.symbols('v')
check('last_parameters_factorization',v*v-s*v+(s-1)-(v-1)*(v-s+1))

out={
    'date':'2026-12-05',
    'claim':'On e=-c and a*b*c*(h-d)!=0, a relation with nonzero last two coefficients plus product-span forces duplicated quadrics.',
    'field':'Characteristic zero; all calculations over QQ.',
    'forms':list(map(str,forms)),
    'variables':{'B':'b^2','C':'c^2','s':'d+h','p':'d*h','t':'(B-C+2)/2'},
    'necessary_equations':list(map(str,F)),
    'small_basis_consequences':list(map(str,K)),
    'exact_membership_file':'odd_membership.json',
    'exceptional_locus':['s^2+2*s+4=0','B=C=3','a=3*s/2+4','p=s-1','{d,h}={1,s-1}'],
    'contradiction':'Since c=+b or c=-b, whichever of d,h is 1 gives g3 or g4 equal to g1 or g2.',
    'number_of_checks':len(checks),'checks':checks,'status':'all exact assertions passed',
    'limits':'No Delta assumption used. The cases c=0 or h=d are separate symmetry cases; this certificate does not reprove their exclusion.'
}
(ROOT/'odd_secant_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS:',len(checks),'exact checks; e=-c, h!=d forces duplicated quadrics.')
print('No rank-pivot denominator, numerical sampling, or Hodge assumption used.')
