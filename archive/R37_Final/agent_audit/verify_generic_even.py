#!/usr/bin/env python3
"""Independent exact checks of the generic symmetric even construction.
No Groebner computation; checks coefficient identities and cancellation chains.
"""
from pathlib import Path
import sympy as s,json
ROOT=Path(__file__).parent
a,S,p,k,d,h,T=s.symbols('a S p k d h T')
loc={'a':a,'S':S,'p':p,'k':k,'d':d,'h':h,'T':T};parse=lambda x:s.sympify(x,locals=loc)
data=json.loads((ROOT/'generic_even_system.json').read_text());df={q:parse(v)for q,v in data['definitions'].items()if q not in ['beta','k','B','z','m']}
D=df['D'];K=df['K'];A=df['A'];L=df['L'];J=df['J'];Z=df['Z'];M=df['M'];ZN=df['ZN'];ZD=df['ZD']
print('STAGE setup',flush=True)
assert s.expand(A-((p+1)**2-S*S))==0
assert s.expand(L-(5*K-16*D))==0
# Exact rational representations of z,m and beta, without numerical roots.
z_original=-((k*k-5)*S*D+16*k*(S*S-p+1)-(18*k*k+6)*S)/(64*(1-k)**2*S*D)
assert s.cancel(z_original.subs(k,4*D/K)-ZN/ZD)==0
assert s.expand(Z-K*ZN)==0
assert s.expand(M-((8*K-24*D)*ZN+8*ZD))==0
print('STAGE z and m checked',flush=True)
# Independent universal symmetric-power-sum identities before substituting k.
Ps=[s.Integer(2),S]
for j in range(2,7):Ps.append(s.expand(S*Ps[-1]-p*Ps[-2]))
for j,Pj in enumerate(Ps):assert s.expand(Pj.subs({S:d+h,p:d*h})-d**j-h**j)==0
cross=lambda m,n:p**min(m,n)*Ps[abs(m-n)]
C=k*(T*T+1)-2*T
Ev=[s.Integer(1),5*T+10*C,10*T*T+30*T*C+5*C*C]
Ev +=[T*Ev[2],T**3*Ev[1],T**5]
AA=[];BB=[]
for j,E in enumerate(Ev):
 print('STAGE universal row',j,flush=True)
 ep=s.Poly(E,T)
 Aj=s.expand(sum(co*(cross(4,n[0])-Ps[n[0]])for n,co in ep.terms()))
 Bj=s.expand(sum(co*(cross(5,n[0])-cross(1,n[0]))for n,co in ep.terms()))
 Ed=E.subs(T,d);Eh=E.subs(T,h)
 assert s.expand(Aj.subs({S:d+h,p:d*h})-((d**4-1)*Eh+(h**4-1)*Ed))==0
 assert s.expand(Bj.subs({S:d+h,p:d*h})-(d*(d**4-1)*Eh+h*(h**4-1)*Ed))==0
 aa=s.cancel(K*K*Aj.subs(k,4*D/K));bb=s.cancel(K*K*Bj.subs(k,4*D/K))
 assert s.denom(aa)==1 and s.denom(bb)==1
 assert s.expand(aa-parse(data['symmetric_A_coefficients'][j]))==0
 assert s.expand(bb-parse(data['symmetric_B_coefficients'][j]))==0
 AA.append(aa);BB.append(bb)
print('STAGE universal identities finished',flush=True)
# Parse the stored expanded polynomials straight into an exact sparse ring.
# This avoids costly repeated symbolic Add simplification and introduces no floats.
import ast,sys
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
sys.setrecursionlimit(10000)
R,ra,rS,rp=ring('a,S,p',QQ)
names={'a':ra,'S':rS,'p':rp}
def parse_ring(text):
 def walk(n):
  if isinstance(n,ast.Constant) and isinstance(n.value,int):return R.ground_new(QQ(n.value))
  if isinstance(n,ast.Name):return names[n.id]
  if isinstance(n,ast.UnaryOp):
   v=walk(n.operand)
   if isinstance(n.op,ast.USub):return -v
   if isinstance(n.op,ast.UAdd):return v
  if isinstance(n,ast.BinOp):
   x=walk(n.left)
   if isinstance(n.op,ast.Pow):
    assert isinstance(n.right,ast.Constant) and isinstance(n.right.value,int) and n.right.value>=0
    return x**n.right.value
   y=walk(n.right)
   if isinstance(n.op,ast.Add):return x+y
   if isinstance(n.op,ast.Sub):return x-y
   if isinstance(n.op,ast.Mult):return x*y
   if isinstance(n.op,ast.Div):
    assert len(y)==1 and (0,0,0) in y
    return x/y[(0,0,0)]
  raise ValueError('Unsupported polynomial syntax')
 return walk(ast.parse(text,mode='eval').body)
RK,RL,RJ,RZ,RM=map(R.from_expr,[K,L,J,Z,M])
RF=[parse_ring(v)for v in data['Fbar_coefficients']]
for Fj,Aj,Bj in zip(RF,AA,BB):assert Fj==(RM-ra*RZ)*R.from_expr(Aj)-RZ*R.from_expr(Bj)
RU=RK*RF[1]-5*RL*RF[0];RV=5*ra*RF[0]-RF[1]
assert RU==parse_ring(data['pure_relation_u_numerator'])
assert RV==parse_ring(data['pure_relation_v_numerator'])
Ebase=[K*K,5*K*L,10*K*K+60*A*K+20*A*A,10*K*K+60*A*K+20*A*A,5*K*L,K*K]
RE=list(map(R.from_expr,Ebase));degrees=[];counts=[]
for j,raw,reduced,factors in zip(data['residual_rows'],data['raw_residuals'],data['four_reduced_even_equations'],data['cancelled_factors']):
 print('STAGE residual row',j,flush=True)
 expected=5*RJ*RK*RF[j]-RK*RU*int(s.binomial(5,j))*ra**j-RV*RE[j]
 raw_poly=parse_ring(raw);red_poly=parse_ring(reduced)
 assert expected==raw_poly
 scale=R.one
 for rec in factors:
  if rec['factor']=='rational content':scale*=parse_ring(rec['value'])
  else:
   assert rec['factor']=='K'
   scale*=parse_ring(rec['polynomial'])**rec['power']
 assert raw_poly==scale*red_poly
 degrees.append(max(map(sum,red_poly.keys())));counts.append(len(red_poly))
out={'status':'PASS: independent exact coefficient and cancellation audit',
 'rows':[2,3,4,5],'degrees':degrees,
 'counts':counts,
 'equivalence':'On the recorded generic open branch, four equations are equivalent to Fsym lying in span of (U+aV)^5 and E1(B).',
 'support_caution':'The first reconstructed coefficient is nonzero for full r0. The coefficient of E1 is proportional to r1+r2 and is allowed to be zero.',
 'scope':'No emptiness, existence, or saturation result is asserted by this verifier.'}
(ROOT/'generic_even_verification.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: universal d,h symmetric coefficient identities, before rational substitution.')
print('PASS: z,m denominator clearing, all four Cramer residuals, and known-factor cancellations.')
print('PREPARED ONLY: four even equations; no Groebner or existence decision.')
