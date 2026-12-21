import sympy as s
t=s.symbols('t');j=s.Rational(-108,23);B=s.Rational(-1,92);L=s.Rational(5,368)
P=t*t+s.Rational(5,8)*t+s.Rational(5,8);Ps=s.expand(t*t*P.subs(t,1/t));Q=(t-1)**3
trace=j*(t*P**3-t*t*Ps**3)-2*(t+B*(t*t+1))*P*Ps*Q-L*Q**3
assert s.factor(trace)==0
X=j*j*t*P*Ps/Q**2;A=j**3*t*P**3/Q**3;Ap=-j**3*t*t*Ps**3/Q**3
sv=1+B*(t+1/t);Y=(A-Ap)/2;k=B*B;ell=L*j*j/8
assert s.factor(A*Ap+X**3)==0
assert s.factor(Y*Y-X**3-(sv*X+4*ell)**2)==0
W=Y/(B*(t-1/t))
assert s.factor(W-W.subs(t,1/t))==0
assert s.factor(X-X.subs(t,1/t))==0
print('PASS: full trace, norm, twist, and descent under t->1/t')
print('k=',k,'ell=',ell,'d=',s.factor(1/(k*ell)))
