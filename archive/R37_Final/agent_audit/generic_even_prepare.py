#!/usr/bin/env python3
"""Prepare four symmetric even pure-relation equations, without solving them.
Exact polynomial construction in QQ[a,S,p]; no Groebner computation.
"""
from pathlib import Path
import sympy as s,json,time
ROOT=Path(__file__).parent
a,S,p,T=s.symbols('a S p T')
D=S*S-2*p;K=p*p+3*D+1;A=K-4*D;L=K+4*A;J=a*K-L
ZN=-((16*D*D-5*K*K)*S*D+64*D*K*(S*S-p+1)-(288*D*D+6*K*K)*S)
ZD=64*A*A*S*D
Z=s.expand(K*ZN); M=s.expand((8*K-24*D)*ZN+8*ZD)
W=M-a*Z
# z=ZN/ZD=Z/(K*ZD), m=M/(K*ZD), beta=(M-aZ)/Z=W/Z.
P=[s.Integer(2),S]
for j in range(2,7):P.append(s.expand(S*P[-1]-p*P[-2]))
def cross(m,n):return p**min(m,n)*P[abs(m-n)]
Cnum=4*D*(T*T+1)-2*K*T
EE=[K*K,5*K*K*T+10*K*Cnum,
    10*K*K*T*T+30*K*T*Cnum+5*Cnum*Cnum]
EE +=[T*EE[2],T**3*EE[1],K*K*T**5]
AA=[];BB=[]
for j,F in enumerate(EE):
 coeff=s.Poly(F,T)
 AA.append(s.expand(sum(co*(cross(4,n[0])-P[n[0]])for n,co in coeff.terms())))
 BB.append(s.expand(sum(co*(cross(5,n[0])-cross(1,n[0]))for n,co in coeff.terms())))
Fbar=[s.expand(W*Aj-Z*Bj)for Aj,Bj in zip(AA,BB)]
G=[s.binomial(5,j)*a**j for j in range(6)]
Ebase=[K*K,5*K*L,10*K*K+60*A*K+20*A*A,
       10*K*K+60*A*K+20*A*A,5*K*L,K*K]
Ucoef=s.expand(K*Fbar[1]-5*L*Fbar[0])
Vcoef=s.expand(5*a*Fbar[0]-Fbar[1])
res=[]
for j in range(6):
 pol=s.expand(5*J*K*Fbar[j]-K*Ucoef*G[j]-Vcoef*Ebase[j])
 if j<2:assert pol==0
 else:res.append(pol)
print('Constructed',[(s.Poly(f,a,S,p).total_degree(),len(s.Poly(f,a,S,p).terms()))for f in res],flush=True)
# Only factors whose nonvanishing is proved in the parent's generic branch ledger.
known=[('K',K),('S',S),('D',D),('A=(d^2-1)(h^2-1)',A),
       ('Znum (because z!=0)',ZN),('pivot J',J),('discriminant d-h',S*S-4*p),
       ('(d^2+1)(h^2+1)',(p-1)**2+S*S),('B-4 numerator',K+4*D)]
reduced=[];cancel=[]
for j,f in enumerate(res,start=2):
 pp=s.Poly(f,a,S,p,domain=s.QQ)
 content,pp=pp.primitive();cc=[{'factor':'rational content','value':str(content)}]
 for name,fac in known:
  facp=s.Poly(fac,a,S,p,domain=s.QQ);count=0
  while True:
   quo,rem=pp.div(facp)
   if not rem.is_zero:break
   pp=quo;count+=1
  if count:cc.append({'factor':name,'polynomial':str(s.expand(fac)),'power':count})
 reduced.append(pp.as_expr());cancel.append(cc)
 print('row',j,'after known cancellation',pp.total_degree(),len(pp.terms()),cc,flush=True)
# Store large equations without asking a solver to decide their zero set.
out={'status':'PREPARED AND IDENTITIES VERIFIED; no solve or saturation',
 'variables':['a','S','p'],'definitions':{'D':str(D),'K':str(K),'A':str(A),'L':str(L),'J':str(J),
 'ZN':str(s.expand(ZN)),'ZD':str(s.expand(ZD)),'Z':str(Z),'M':str(M),'beta':'(M-a*Z)/Z',
 'k':'4*D/K','B':'2*A/K','z':'ZN/ZD','m':'M/(K*ZD)'},
 'even_power_scaled_coefficients':list(map(str,EE)),
 'symmetric_A_coefficients':list(map(str,AA)),'symmetric_B_coefficients':list(map(str,BB)),
 'Fbar_coefficients':list(map(str,Fbar)),
 'pure_relation_u_numerator':str(Ucoef),'pure_relation_v_numerator':str(Vcoef),
 'residual_rows':[2,3,4,5],'raw_residuals':list(map(str,res)),
 'cancelled_factors':cancel,'four_reduced_even_equations':list(map(str,reduced)),
 'full_support_caution':'Require u numerator nonzero; v corresponds to r1+r2 and may vanish despite full support.',
 'not_cancelled':'p=dh is NOT assumed nonzero. No factor p was removed.',
 'scope':'Only the parent-confirmed generic T_d=T_h=0 branch with nonzero listed denominators; combine with its odd and product-root equations.'}
(ROOT/'generic_even_system.json').write_text(json.dumps(out,indent=2)+'\n')
print('Saved four exact necessary even equations; no Groebner calculation performed.',flush=True)
