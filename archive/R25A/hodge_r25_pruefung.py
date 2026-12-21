import sympy as s
S,T,W,A,B,r,u,v,w,p,D,a,b,c,h,j=s.symbols('S T W A B r u v w p D a b c h j')
F=A*(S**5+10*r*S**3*W+5*r*r*S*W**2)+B*(T**5+10*T**3*W+5*T*W**2)-16*(S+T)**5+5*p*(S+T)*(S**2-r*W)*(T**2-W)
z=[(S-c*D)/(2*a),(S+c*D)/(2*a),(T+D)/(2*b),(T-D)/(2*b),-S-T]
eta=p*a*a*b*b
assert s.cancel(16*(sum(x**5 for x in z)-5*eta*s.prod(z))-F.subs({A:a**-5,B:b**-5,r:c*c,W:D*D}))==0
R=s.Poly(F.subs(W,-(u*S*S+v*S*T+w*T*T)).expand(),S,T)
f=s.Matrix([R.coeff_monomial(S**(5-i)*T**i) for i in range(6)])
f0=f.subs(r,0); L=5*w*w-10*w+1; q=w**4-92*w**3+134*w*w-28*w+1
B0=16/L; v0=L/(2*(w-1)); u0=2*(w-1)-p*(7*w*w-10*w-1)/32
assert s.cancel(f0[2].subs({B:B0,v:v0,u:u0},simultaneous=True))==0
assert s.cancel(f0[3].subs({B:B0,v:v0,u:u0},simultaneous=True)+10*(w-3)**2*(p*w*(w-1)**2-2*(w+1)**2)/((w-1)**2*L))==0
p0=2*(w+1)**2/(w*(w-1)**2); u1=L**2/(16*w*(w-1)**2); A0=16-5*p0*u1
assert s.cancel(u0.subs(p,p0)-u1)==0
assert s.cancel(f0[1].subs({B:B0,v:v0,u:u1,p:p0},simultaneous=True)+5*(w-3)*(w+1)*q/(16*w*w*(w-1)**4))==0
assert s.cancel(4*u1*w-v0*v0)==0
assert s.gcd(q,s.diff(q,w))==1

def mod(m,x):
 def red(t):
  n,d=s.fraction(s.cancel(t));return s.rem(s.rem(n,m,x)*s.invert(s.rem(d,m,x),m,x),m,x)
 return red

def inverse(M,m,x):
 red=mod(m,x); n=M.rows; aug=M.row_join(s.eye(n)).applyfunc(red)
 for i in range(n):
  k=next(k for k in range(i,n) if s.gcd(aug[k,i],m)==1);aug.row_swap(i,k); inv=s.invert(aug[i,i],m,x)
  for j in range(i,2*n):aug[i,j]=red(aug[i,j]*inv)
  for k in range(n):
   if i==k:continue
   fac=aug[k,i]
   for j in range(i,2*n):aug[k,j]=red(aug[k,j]-fac*aug[i,j])
 out=aug[:,n:];assert (M*out).applyfunc(red)==s.eye(n);return out
sub={A:A0,B:B0,u:u1,v:v0,p:p0,r:0}
J=f.jacobian([A,B,u,v,w,p]); red=mod(q,w)
assert f.subs(sub,simultaneous=True).applyfunc(red)==s.zeros(6,1)
for t in [A0,B0,u1,v0,w]: assert s.gcd(red(t),q)==1
inverse(J.subs(sub,simultaneous=True).applyfunc(red),q,w)
assert red(p0**5/(A0**2*B0**2))==s.Rational(128,3)
sm={x:s.sympify(y).subs(w,-1) for x,y in sub.items()};sm[w]=-1
assert f.subs(sm,simultaneous=True)==s.zeros(6,1)
assert J.subs(sm,simultaneous=True).det()==-2560000
print('r=0: quartic and w=-1 smooth signless germs, reducible at boundary; exact inverse certificates verified')
base={A:5*p*p-20*p+16,B:1,u:4-p,v:4,w:3,r:0}
assert f.subs(base,simultaneous=True).applyfunc(s.expand)==s.zeros(6,1)
assert s.factor(f.jacobian([A,B,u,v,w,r]).subs(base,simultaneous=True).det()-480000*(p-1)*(3*p-8)*(p*p-12*p+16))==0
assert f.subs({A:1,B:1,p:1,u:3/(1+r),v:4/(1+r),w:3/(1+r)},simultaneous=True).applyfunc(s.cancel)==s.zeros(6,1)
for m,Y,Hexpected in [(p-1,[A,B,u,v,w,p,r],s.Matrix([[0,-240],[-240,0]])),(3*p-8,[A,B,u,v,w,p,r],s.Matrix([[0,90],[90,0]])),(p*p-12*p+16,[A,B,u,v,r,p,w],s.Matrix([[0,9*p/4-24],[9*p/4-24,5*p-60]]))]:
 red=mod(m,p);J=f.jacobian(Y).subs(base,simultaneous=True).applyfunc(red);C=J[:5,:5];Mi=inverse(C,m,p)
 left=(-(J[5,:5]*Mi).T).col_join(s.Matrix([1])).applyfunc(red);K=(-Mi*J[:5,5:]).col_join(s.eye(2)).applyfunc(red)
 assert (left.T*J).applyfunc(red)==s.zeros(1,7) and (J*K).applyfunc(red)==s.zeros(6,2)
 Hs=[s.hessian(t,Y).subs(base,simultaneous=True).applyfunc(red) for t in f]
 H=sum((left[i]*Hs[i] for i in range(6)),s.zeros(7)).applyfunc(red)
 Hred=(K.T*H*K).applyfunc(red);assert (Hred-Hexpected).applyfunc(red)==s.zeros(2)
 assert s.gcd(Hred[0,1],m)==1
 print('boundary modulus',m,'Hessian',Hred)
 if s.degree(m,p)==2:
  slope=red(-Hred[1,1]/(2*Hred[0,1]));assert slope==-5*p/6
  tan=(K*s.Matrix([slope,1])).applyfunc(red);assert tan[4]==0 and K[4,:]==s.zeros(1,2)
  second=(-Mi*s.Matrix([red((tan.T*Hj*tan)[0]/2) for Hj in Hs[:5]])).applyfunc(red)
  assert second[4]==(11-p)/240 or red(second[4]-(11-p)/240)==0
  assert s.gcd(red(second[4]),m)==1 and s.gcd(32-12*p,m)==1
  vals=[s.sympify(base.get(x,x))+tan[i]*h+(second[i] if i<5 else 0)*h*h for i,x in enumerate(Y)]
  # Independent coefficient check without Hessian: direct quintic remainder and eta^5 identity.
  for eq in f[:5]:
   pol=s.Poly(eq.subs(dict(zip(Y,vals)),simultaneous=True).expand(),h)
   assert all(red(pol.nth(i))==0 for i in range(3))
  aa,bb,uu,vv,rr,pp,ww=vals
  ep=s.Poly(s.expand(pp**5-aa**2*bb**2),h)
  assert red(ep.nth(0))==0 and red(ep.nth(1))==0
  assert red(ep.nth(2)/base[A]**2-25*(p-8)/144)==0
  # Unknown second-order p correction is tangent to r=0, eta^5 stationary on it.
  assert red(5/p-2*s.diff(base[A],p)/base[A])==0
  assert red((4*tan[6]-3*tan[3])/16)==-s.Rational(5,16)
  print('r=h^2*(11-p0)/240+O(h^3); eta^5=1+25*(p0-8)/144*h^2+O(h^3)')
print('ALL EXACT CHECKS PASSED')
