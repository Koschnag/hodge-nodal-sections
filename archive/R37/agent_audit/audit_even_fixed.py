#!/usr/bin/env python3
"""Independent exact e=-c audit: original forms to polynomial identities.

No Groebner computation, numerical sampling, or use of a rank-pivot minor.
The saved compact certificates are verified by exact polynomial expansion.
"""
from pathlib import Path
import hashlib,json
import sympy as z
ROOT=Path(__file__).resolve().parent
x,y,a,b,c,d,e,h,B,C,s,p,t,v,Z=z.symbols('x y a b c d e h B C s p t v Z')
checks=[]
def zero(name,expr):
    assert z.expand(expr)==0,name
    checks.append(name)
def check(name,condition):
    assert condition,name
    checks.append(name)
forms=[x*x+a*y*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,
       x*x+c*x*y+d*y*y,x*x-c*x*y+h*y*y]
source=ROOT/'next_even_fixed_system_input.json'
source_data=json.loads(source.read_text())
for i,expr in enumerate(source_data['forms']):
    zero('source_form_'+str(i),z.sympify(expr).subs(e,-c)-forms[i])
def U(q,Q):
    return z.Matrix([1,4*q+2*Q,6*q*q+4*q*Q+Q*Q/5,4*q**3+2*q*q*Q,q**4])
def odd_coefficients(f):
    fp=z.Poly(z.expand(f),x,y)
    return z.Matrix([fp.coeff_monomial(x**(10-j)*y**j) for j in [1,3,5,7,9]])
expected=[z.zeros(5,1),5*b*U(1,b*b),-5*b*U(1,b*b),
          5*c*U(d,c*c),-5*c*U(h,c*c)]
for i,f in enumerate(forms):
    for j,expr in enumerate(odd_coefficients(f**5)-expected[i]):
        zero('power_odd_'+str(i)+'_'+str(j),expr)
W=z.Matrix([0,1,a+2-B,1+a*(2-B),a])
for j,expr in enumerate(odd_coefficients(z.prod(forms))-c*(h-d)*W.subs(B,b*b)):
    zero('product_odd_'+str(j),expr)
zero('independence_of_last_two_odd_vectors',
     z.Matrix.hstack(U(d,C)[:2,0],U(h,C)[:2,0]).det()-4*(h-d))
V=z.Matrix([0,4,4*C+6*s,2*C*s+4*(s*s-p),s*(s*s-2*p)])
for j,expr in enumerate(U(h,C)-U(d,C)-(h-d)*V.subs({s:d+h,p:d*h})):
    zero('odd_divided_difference_'+str(j),expr)

# The power secant interpolant is verified by polynomial remainders only.
interp=U(v,C).applyfunc(lambda q:z.rem(q,v*v-s*v+p,v).subs(v,t))
expected_interp=z.Matrix([1,4*t+2*C,C*C/5+4*C*t+6*(s*t-p),
                         2*C*(s*t-p)+4*((s*s-p)*t-s*p),
                         (s**3-2*s*p)*t-(s*s-p)*p])
for j,expr in enumerate(interp-expected_interp):zero('power_interpolation_'+str(j),expr)
T=(B+2-C)/2
power_necessary=[B*B+20*B+30-C*C-20*C*T-30*(s*T-p),
                 B+2-C*(s*T-p)-2*((s*s-p)*T-s*p),
                 1-(s**3-2*s*p)*T+(s*s-p)*p]
for j,scale in [(2,5),(3,z.Rational(1,2)),(4,1)]:
    zero('power_necessary_'+str(j),power_necessary[j-2]-
         scale*(U(1,B)[j]-interp[j].subs(t,T)))
product_necessary=[a+2-B-C-z.Rational(3,2)*s,
                    1+a*(2-B)-s*s+p-C*s/2,
                    4*a-s*(s*s-2*p)]
for j,scale in [(2,1),(3,1),(4,4)]:
    zero('product_necessary_'+str(j),product_necessary[j-2]-scale*(W[j]-V[j]/4))

# Our independent alpha,beta,tau parameterization and four explicit identities.
alpha=s*(s*s-2*p)/4
beta=alpha+2-C-z.Rational(3,2)*s
tau=(beta+2-C)/2
zero('alpha_solves_last_product',product_necessary[2].subs(a,alpha))
zero('beta_solves_first_product',product_necessary[0].subs({a:alpha,B:beta}))
E=[2+2*alpha*(2-beta)-C*s-2*s*s+2*p,
   beta*beta+20*beta+30-C*C-20*C*tau-30*(s*tau-p),
   beta+2-C*(s*tau-p)-2*((s*s-p)*tau-s*p),
   1-(s**3-2*s*p)*tau+(s*s-p)*p]
zero('remaining_product_scale',E[0]-2*product_necessary[1].subs({a:alpha,B:beta}))
for j in range(3):zero('remaining_power_'+str(j),E[j+1]-power_necessary[j].subs(B,beta))
scales=[8,16,8,8]
G=[z.expand(scale*f) for scale,f in zip(scales,E)]
targets=[(p-s+1)*(p+s-3),(s-2)*(p-s+1),s*(s-2)**3*(s*s+2*s+4),
         8*C*s+32*p-s**4+2*s**3+4*s*s-40*s+32]
data=json.loads((ROOT/'compact_membership.json').read_text())
for i,g in enumerate(G):zero('membership_generator_and_scale_'+str(i),g-z.sympify(data['generators'][i]))
for i,cert in enumerate(data['certificates']):
    zero('membership_target_'+str(i),targets[i]-z.sympify(cert['target']))
    mult=[z.sympify(q) for q in cert['multipliers']]
    zero('explicit_membership_'+str(i),sum(q*g for q,g in zip(mult,G))-targets[i])
    for j,terms in enumerate(cert['multiplier_sparse_terms']):
        sparse=sum(z.Rational(q['coefficient'])*z.prod(var**n for var,n in zip([C,p,s],q['exponents'])) for q in terms)
        zero('multiplier_two_representations_'+str(i)+'_'+str(j),sparse-mult[j])

# Algebraic finish. Nonvanishing assumptions are used in the written proof.
zero('s2_forces_p1',targets[0].subs(s,2)-(p-1)**2)
zero('s2_p1_repeated_last_parameter',(s*s-4*p).subs({s:2,p:1}))
Q=s*s+2*s+4
zero('C_equals_three',z.rem(targets[3].subs(p,s-1)-8*s*(C-3),Q,s))
zero('a_reconstruction',z.rem(alpha.subs(p,s-1)-4-z.Rational(3,2)*s,Q,s))
zero('B_equals_three',z.rem(beta.subs({p:s-1,C:3})-3,Q,s))
zero('last_parameters_factorization',v*v-s*v+s-1-(v-1)*(v-s+1))
zero('form_collision_d1_cplusb',forms[3].subs({d:1,c:b})-forms[1])
zero('form_collision_d1_cminusb',forms[3].subs({d:1,c:-b})-forms[2])
zero('form_collision_h1_cplusb',forms[4].subs({h:1,c:b})-forms[2])
zero('form_collision_h1_cminusb',forms[4].subs({h:1,c:-b})-forms[1])

# Independent check of the other agent's smaller-coordinate certificate.
other=json.loads((ROOT/'other_odd_membership_input.json').read_text())
B1=C+2*t-2
a1=2*C+z.Rational(3,2)*s+2*t-4
p1=s*s+C*s/2-1-a1*(2-B1)
F=[4*a1-s*(s*s-2*p1),
   (B1*B1+20*B1+30-C*C-20*C*t-30*(s*t-p1))/2,
   B1+2-C*(s*t-p1)-2*((s*s-p1)*t-s*p1),
   1-(s**3-2*s*p1)*t+(s*s-p1)*p1]
K=[s*(s-2)*(t-1),-24*C+3*s**3-6*s*s-4*s*t-8*s-24*t+48,
   30*C*C+30*C*s-90*C+15*s*s-23*s*t-37*s+6*t+54,
   (t-1)*(10*C+11*s-22),(t-1)*(3*s-5*t-1)]
for i,f in enumerate(F):zero('other_membership_input_'+str(i),f-z.sympify(other['F'][i]))
for j,k in enumerate(K):
    zero('other_membership_target_'+str(j),k-z.sympify(other['K'][j]))
    zero('other_explicit_membership_'+str(j),sum(z.sympify(q)*f for q,f in zip(other['representations'][j],F))-k)

out={'date':'2026-12-05','status':'all exact assertions passed','number_of_checks':len(checks),'checks':checks,
     'claim':'On a*b*c*(h-d)!=0 and e=-c, a power relation with nonzero last two coefficients plus product-span forces duplicated quadrics.',
     'no_rank_pivot_assumption':True,'no_groebner_call_in_verifier':True,
     'source_system_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
     'necessary_equation_scales':scales,'verified_ideal_memberships':9,
     'limits':'c=0 or h=d additionally require the previously established involution exclusion; no general Hodge conclusion.'}
(ROOT/'audit_even_fixed.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS:',len(checks),'exact assertions, including nine explicit ideal memberships; no Groebner call.')
