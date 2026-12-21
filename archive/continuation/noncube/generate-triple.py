import sympy as s
from pathlib import Path
import hashlib,json
base=Path(__file__).parent
out=base/'regenerated';out.mkdir(exist_ok=True)
syn=lambda e:str(e).replace('**','^')
t,j,B,L=s.symbols('t j B L')
receipt={}
for n in [-1,0]:
 N=3+n;aa=s.symbols('a0:'+str(N));P=t**N+sum(aa[i]*t**i for i in range(N));Ps=s.expand(t**N*P.subs(t,1/t));Q=(t-1)**3;T=t+B*(t*t+1)
 if n==-1:F=j*(t*P**3-t*t*Ps**3)-2*T*P*Ps*Q-L*Q**3
 else:F=j*(t*t*P**3-Ps**3)-2*T*P*Ps*Q-L*t*Q**3
 F=s.Poly(s.expand(F),t);deg=F.degree();assert s.expand(F.as_expr()+t**deg*F.as_expr().subs(t,1/t))==0
 cs=[F.nth(i) for i in range((deg+1)//2)];gate=j*B*L*aa[0]*P.subs(t,1)*P.subs(t,-1)
 names=','.join(['iv','j','B','L']+[str(a) for a in aa]);code='ring r=0,('+names+'),dp;\nideal I='+','.join(syn(c) for c in cs)+',iv*('+syn(gate)+')-1;\n'
 if n==-1:code+='ideal G=std(I);print(dim(G));print(size(G));print(G);quit;\n';name='triple-n-1-0.sing'
 else:code+='LIB "modstd.lib"; ideal G=modStd(I,1);print(dim(G));print(size(G));print(G);quit;\n';name='triple-n0-exact.sing'
 (out/name).write_text(code);assert code==(base/name).read_text()
 receipt[name]={'sha256':hashlib.sha256(code.encode()).hexdigest(),'identical_to_executed_input':True,'anti_palindromic':True,'independent_coefficients':len(cs)}
t,a,b,c,d,B,j,L=s.symbols('t a b c d B j L');P=t**4+d*t**3+c*t*t+b*t+a;Ps=s.expand(t**4*P.subs(t,1/t));Q=(t-1)**3
F=s.Poly(s.expand(j*(t*P**3-Ps**3)-2*(t+B*(t*t+1))*P*Ps*Q-L*t*t*Q**3),t)
assert s.expand(F.as_expr()+t**13*F.as_expr().subs(t,1/t))==0
cs=[s.expand(F.nth(i).subs(j,2*B*a)) for i in range(7)];assert cs[0]==0
be=s.solve(cs[1],B)[0];le=s.factor(s.solve(cs[2],L)[0].subs(B,be))
assert s.factor(cs[1].subs(B,be))==0
assert s.factor(cs[2].subs({B:be,L:le}))==0
res=[s.factor(s.together(e.subs({B:be,L:le})).as_numer_denom()[0]) for e in cs[3:]]
gate=a*P.subs(t,1)*P.subs(t,-1)*s.denom(s.factor(be))*s.numer(le)
code='ring r=0,(iv,a,b,c,d),dp;\nideal I='+','.join(syn(e) for e in res)+',iv*('+syn(gate)+')-1;\nLIB "modstd.lib";ideal G=modStd(I,1);print(dim(G));print(size(G));print(G);quit;\n'
name='triple-n1-reduced-exact.sing';(out/name).write_text(code);assert code==(base/name).read_text()
receipt[name]={'sha256':hashlib.sha256(code.encode()).hexdigest(),'identical_to_executed_input':True,'anti_palindromic':True,'residual_total_degrees':[int(s.total_degree(e)) for e in res]}
(base/'generator-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
