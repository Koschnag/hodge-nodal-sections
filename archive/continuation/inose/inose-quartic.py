import itertools
import json
import sympy as sp

n,A,B,s,k,u,t,a,c=sp.symbols('n A B s k u t a c')
P=4*(3*n+s)*(n**3-3*A*n-2*B)-9*(n*n-A)**2
disc=sp.factor(sp.discriminant(P,n))
print('discriminant',disc)
Q=P.subs({n:u,A:1+144*t**6,B:1-648*t**6,s:12*k*t**4})
H=sp.cancel(Q.subs(u,-1+t*t*a)/t**6).expand()
assert sp.expand(H.subs(t,0)+12*(a**3+1728))==0
mod=a**3+1728
def rem(x):
 return sp.Poly(x,a,domain=sp.QQ.frac_field(k)).rem(sp.Poly(mod,a,domain=sp.QQ.frac_field(k))).as_expr()
def inv(x):
 return sp.invert(x,mod,domain=sp.QQ.frac_field(k))
V2=rem(-H.coeff(t,2)*inv(sp.diff(H,a).subs(t,0)))
E=sp.expand(H.subs(a,a+V2*t**2)).coeff(t,4)
V4=rem(-E*inv(sp.diff(H,a).subs(t,0)))
Vbig2=-sp.expand(Q.subs(u,3)).coeff(t,4)/sp.diff(Q,u).subs({u:3,t:0})
Vbig4=-sp.expand(Q.subs(u,3)).coeff(t,6)/sp.diff(Q,u).subs({u:3,t:0})
print('small V2',sp.factor(V2),'small V4',sp.factor(V4),'big t4',Vbig2,'big t6',Vbig4)
# Specialize the two sign-equivalent k choices and test all proper subsets,
# using a=-12*z and z^2+z+1=0 as exact cyclotomic arithmetic.
z=sp.symbols('z')
for k0 in (10,-10):
 def rc(e):return sp.rem(sp.expand(e),z*z+z+1,z)
 coeffs=[Vbig4.subs(k,k0)]+[rc(V4.subs({a:-12*z**i,k:k0})) for i in range(3)]
 print('coefficients',k0,[str(x) for x in coeffs])
 assert rc(sum(coeffs))==0
 for size in (1,2,3):
  for ids in itertools.combinations(range(4),size):
   assert rc(sum(coeffs[j] for j in ids))!=0
print('PASS: all nonempty proper subset traces have a pole at t=0 in their polynomial-in-s condition via a nonzero t^2 coefficient')
