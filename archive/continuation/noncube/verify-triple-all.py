import sympy as s
import json
from pathlib import Path
t,r=s.symbols('t r')
m=r*r+198*r-892
def nf(f):
 num,den=s.cancel(f).as_numer_denom()
 return s.rem(s.rem(num,m,r)*s.invert(s.rem(den,m,r),m,r),m,r)
aa=(37-r)/17;bb=(25*r-7)/17;cc=(151-5*r)/17
den=aa**4-2*aa*r-3*aa+bb
B1=nf(-aa/den)
j1=nf(2*B1*aa)
L1=nf(-2*(aa**5*r-3*aa**5-2*aa**4*bb+2*aa**2*cc+aa**2*r*r+6*aa**2*r+5*aa**2-2*aa*bb*r-3*aa*bb-aa*cc+bb*bb)/den)
cases=[
(-1,t*t+s.Rational(5,8)*t+s.Rational(5,8),s.Rational(-1,92),s.Rational(-108,23),s.Rational(5,368)),
(0,t**3-41*t*t-5*t-27,s.Rational(-1,686),s.Rational(27,343),s.Rational(16384,343)),
(1,t**4+r*t**3+cc*t*t+bb*t+aa,B1,j1,L1)]
receipt=[]
for n,P,B,j,L in cases:
 N=3+n;Ps=s.expand(t**N*P.subs(t,1/t));Q=(t-1)**3;T=t+B*(t*t+1)
 if n==-1:F=j*(t*P**3-t*t*Ps**3)-2*T*P*Ps*Q-L*Q**3
 elif n==0:F=j*(t*t*P**3-Ps**3)-2*T*P*Ps*Q-L*t*Q**3
 else:F=j*(t*P**3-Ps**3)-2*T*P*Ps*Q-L*t*t*Q**3
 for coeff in s.Poly(s.expand(F),t).all_coeffs():
  assert (nf(coeff) if n==1 else coeff)==0
 gate=B*j*L*P.subs(t,0)*P.subs(t,1)*P.subs(t,-1)
 if n==1:
  assert s.gcd(s.Poly(nf(gate),r),s.Poly(m,r)).degree()==0
  assert s.gcd(s.Poly(nf(den),r),s.Poly(m,r)).degree()==0
  dval=nf(8/(B*B*L*j*j))
 else:
  assert gate!=0
  dval=s.factor(8/(B*B*L*j*j))
 receipt.append({'n':n,'full_trace_zero':True,'all_pole_gates_nonzero':True,'beta':str(B),'j':str(j),'L':str(L),'constant_d':str(dval)})
Path(__file__).with_name('candidate-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
