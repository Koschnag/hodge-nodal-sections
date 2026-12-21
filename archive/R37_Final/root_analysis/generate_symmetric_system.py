import sympy as s,json,time
from pathlib import Path
S,p,k,t=s.symbols('S p k t')
K=p*p+3*S*S-6*p+1
kv=4*(S*S-2*p)/K
A=k*k-5;Cc=-18*k*k-6;D0=64*(1-k)**2
z=-(A*S*(S*S-2*p)+16*k*(S*S-p+1)+Cc*S)/(D0*S*(S*S-2*p))
z=s.factor(z.subs(k,kv));m=s.factor((8-6*kv)*z+8/K)
R=[z,m,z+1]
# Remaining (constant) coefficient of N(t)+D0*z*t4-D0*(1+z), after
# reduction by t2-S*t+p. The linear coefficient was solved above.
G=s.factor(((A+D0*s.Symbol('z'))*(p*p-S*S*p)-16*k*S*p-Cc*p+A-D0*(1+s.Symbol('z'))).subs({k:kv,s.Symbol('z'):z}))
Gn=s.factor(s.together(G).as_numer_denom()[0])
Qbeta=(kv*S-2)*t*t+2*kv*(p-1)*t+2*p-kv*S
Rpoly=s.factor(z*t*t+m*t+z+1)
Rnum=s.together(Rpoly).as_numer_denom()[0];Qnum=s.together(Qbeta).as_numer_denom()[0]
res=s.factor(s.resultant(Rnum,Qnum,t))
print('G factors',[(str(f),n) for f,n in s.factor_list(Gn)[1]],flush=True)
print('resultant factors stats',[(s.Poly(f,S,p).total_degree(),len(s.Poly(f,S,p).terms()),n) for f,n in s.factor_list(res)[1]],flush=True)
# Classify factors and preserve every denominator explicitly.
record={'variables':['S','p'],'K':str(K),'k':str(kv),'z':str(z),'m':str(m),'pure_equation':str(G),'pure_numerator':str(Gn),'beta_quad':str(Qbeta),'quotient_quad':str(Rpoly),'root_resultant':str(res),'resultant_factors':[{'poly':str(f),'power':int(n)}for f,n in s.factor_list(res)[1]]}
Path(__file__).with_name('generic_symmetric_system.json').write_text(json.dumps(record,indent=2))
