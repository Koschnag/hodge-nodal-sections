import sympy as s
u,v,z,q,a,r=s.symbols('u v z q a r');U=u-v;S=u-z;H=u-1
K=s.expand(U**3*H**2-6*q*u*U**2*H*S+9*q*q*u*u*U*S*S-4*q**3*(u*u+u+1)*S**3)
K1=K.subs(q,1)
C=-v**3+9*v*v*z-15*v*v-24*v*z*z+30*v*z-18*v+16*z**3-24*z*z+9*z-9
assert s.factor(s.discriminant(K1,u)+48*(z-v)**6*(z-1)**3*C)==0
Ca=s.expand(C.subs(z,v+a));assert s.factor(s.discriminant(Ca,v)-9*(4*a-3)**3)==0
vr=-(r**3-3*r*r+6*r-6)/(3*(r-1));zr=-(r**3-9*r*r+15*r-15)/(12*(r-1));wr=(5*r**3-9*r*r+15*r-3)/(3*(r-1)*(r+1)**2)
assert s.factor(C.subs({v:vr,z:zr}))==0
B=r**3-3*r*r*u-3*r*r+6*r*u+3*r-3*u+3
assert s.factor(K1.subs({v:vr,z:zr})+(r+1)**2*(u-wr)*B**2/(48*(r-1)**2))==0
mu=(vr+wr)/2;dd=s.factor(432*mu**5/(vr-wr)**2)
N=r**5-r**4-4*r**3+12*r*r-21*r-3
assert s.factor(dd+N**5/(2*(r-1)**5*(r+1)**6*(r*r+3)**4))==0
assert N.subs(r,1)==-16
K4=s.expand(K.subs({q:s.Rational(1,4),z:v+1}))
assert s.factor(s.discriminant(K4,u)-3*v**3*(9*v*v-33*v-1)/256)==0
assert s.factor(K4.subs(v,0)-(u-1)**2/16)==0
assert s.degree(K1.subs(z,v+1),u)==2
assert s.Poly(K1.subs(z,v+1),u).LC()==4
print('PASS: both leading-drop identities, rational parameterization and order-five pole')
print('d=',dd)
