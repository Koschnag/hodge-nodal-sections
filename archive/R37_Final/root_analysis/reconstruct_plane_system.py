import sympy as s,json
from pathlib import Path
S,p,z=s.symbols('S p z');A=S*S-2*p;Z=p*p+S*S-2*p+1;K=p*p+3*S*S-6*p+1
k=4*A/K;N=64*(1-k)**2
W=S*((k*k-5)*A-18*k*k-6)+16*k*(S*S-p+1)
pi=s.factor(1-N*S*A/W);sigma=s.factor(8*(pi+p*p)/K)
G=s.expand(3*S*K*K*(p+S+1)+8*S*A*Z*(p+S+1)-32*A*Z*K)
F1=s.Poly(s.together(z*z-sigma*z+pi).as_numer_denom()[0],z,S,p).primitive()[1].as_expr()
F2=s.Poly(s.together((k*S-2)*z*z+2*k*(1-p)*z+2*p-k*S).as_numer_denom()[0],z,S,p).primitive()[1].as_expr()
R0=s.factor(s.resultant(F1,F2,z));fac=s.factor_list(R0)
print('factorstats',[(s.Poly(f,S,p).total_degree(),len(s.Poly(f,S,p).terms()),int(n),str(f)if s.Poly(f,S,p).total_degree()<2 else '')for f,n in fac[1]],flush=True)
R=max((f for f,n in fac[1]),key=lambda f:s.Poly(f,S,p).total_degree())
old=json.loads(Path(__file__).with_name('generic_symmetric_system.json').read_text());loc={'S':S,'p':p}
Gold=s.cancel(s.sympify(old['pure_numerator'],locals=loc)/(2*(-S+p+1)))
assert s.Poly(G-Gold,S,p).is_zero
Rold=max((s.sympify(v['poly'],locals=loc)for v in old['resultant_factors']),key=lambda f:s.Poly(f,S,p).total_degree())
assert s.Poly(R,S,p).monic()==s.Poly(Rold,S,p).monic()
assert s.gcd(G,R)==1
out={'variables':['S','p','z'],'G':str(G),'pi':str(pi),'sigma':str(sigma),'F1':str(F1),'F2':str(F2),'root_resultant':str(R0),'R':str(R),'gcd_GR':1,'factorization_constant':str(fac[0]),'factorization':[{'poly':str(f),'power':int(n)}for f,n in fac[1]]}
Path(__file__).with_name('plane_system_verified.json').write_text(json.dumps(out,indent=2))
print('PASS: independent compact pi/sigma root-system reconstruction, same R21, gcd(G6,R21)=1.')
