from itertools import combinations, product
import json
import sympy as sp

n,A,B,s,k,u,t,a,z=sp.symbols('n A B s k u t a z')
P=4*(3*n+s)*(n**3-3*A*n-2*B)-9*(n*n-A)**2
disc=sp.factor(sp.discriminant(P,n))
assert sp.expand(disc-110592*(A**3-B**2)*(-729*A**3+729*B**2-108*B*s**3+4*s**6))==0
Q=P.subs({n:u,A:1+144*t**6,B:1-648*t**6,s:12*k*t**4})
H=sp.cancel(Q.subs(u,-1+t*t*a)/t**6).expand()
assert sp.expand(H.subs(t,0)+12*(a**3+1728))==0
mod=a**3+1728
field=sp.QQ.frac_field(k)
def rem(x):
 return sp.Poly(x,a,domain=field).rem(sp.Poly(mod,a,domain=field)).as_expr()
def inv(x):
 return sp.invert(x,mod,domain=field)
H0_derivative=sp.diff(H,a).subs(t,0)
V2=rem(-H.coeff(t,2)*inv(H0_derivative))
E=sp.expand(H.subs(a,a+V2*t**2)).coeff(t,4)
V4=rem(-E*inv(H0_derivative))
Big4=-sp.expand(Q.subs(u,3)).coeff(t,4)/sp.diff(Q,u).subs({u:3,t:0})
Big6=-sp.expand(Q.subs(u,3)).coeff(t,6)/sp.diff(Q,u).subs({u:3,t:0})
assert sp.expand(V2+(a**2+16*k)/4)==0
assert sp.expand(V4+(a**2*k**2-3888)/108)==0
assert Big4==-4*k and Big6==-108

# t=1/s0, z0=12*s0*n=t^(-4)*u. Q is the monic quartic up to 3
# after this normalization. Small u=-1+t^2(a+V2*t^2+V4*t^4+...).
def rc(e):
 return sp.rem(sp.expand(e),z*z+z+1,z)
cases={}
for k0 in (10,-10):
 small=[rc(V4.subs({a:-12*z**i,k:k0})) for i in range(3)]
 quartic=[Big6.subs(k,k0),*small]
 # This term is the coefficient of t^2 in each z0-root.
 assert rc(sum(quartic))==0
 for size in (1,2,3):
  for ids in combinations(range(4),size):
   assert rc(sum(quartic[j] for j in ids))!=0
 # In sqrt(z0+4k), t^2 cancels. Its t^4 coefficient divided by i
 # is 18*i*sqrt(3)=18*(2*z+1) for the big root, -V4/2 for small roots.
 sign_coeff=[18*(2*z+1),*(-q/2 for q in small)]
 for signs in product((1,-1),repeat=4):
  assert rc(sum(sign*a for sign,a in zip(signs,sign_coeff)))!=0
 cases[str(k0)]={'quartic_t2':[str(u) for u in quartic],
                  'sign_t4_over_i':[str(u) for u in sign_coeff],
                  'quartic_subset_traces':'PASS','sign_traces':'PASS'}
print(json.dumps({"discriminant":str(disc),"cases":cases},sort_keys=True))
