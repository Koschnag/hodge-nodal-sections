import sympy as s
z,r=s.symbols('z r'); x,y,u,U=s.symbols('x y u U')
phi=z**4+z**3+z**2+z+1
G=(1+r*z)*x*y**2-(1+r*z**2)*y**3
h=(x-y)*(x-z*y)
# H is one of U,u,x,y times a monomial of degree 3 in the unchanged V,v pair.
# normalized period: expansion with m factors has prefactor 2*(-1)^m/m!; use factor for multiplicities separately.
def red(a): return s.rem(s.expand(a),phi,z)
def moment(P):
 out=0
 for (i,j,k,l),coef in s.Poly(s.expand(P),U,u,x,y).terms():
  E=[i,j,k,l]; fac=s.S.One
  for e,sgn in zip(E,[1,-1,1,-1]):
   if e%5==4: fac=0;break
   while e>=5:
    fac*=s.Rational(e-4,5*sgn); e-=5
  if not fac or (i%5+j%5!=3) or (k%5+l%5!=3): continue
  out+=coef*fac*(1+r*z**(k%5+1))
 return red(out)
Q=u**2*G; K=u**3*h
# coefficient difference at order 6 from Q,Q,K (m=3): 2*(-1)^3/(2!*1!)=-1
print('cross diff:',s.factor(moment((U-u)*Q**2*K)))
print('order1:',moment(U*Q),moment(u*Q))
print('order4 B matrix:',s.Matrix([[moment(H*u**3*B) for B in [y*y,x*y]] for H in [x,y]]))
print('order4 h:',moment(x*K),moment(y*K))
A=s.Matrix([[moment(H*u**3*B) for B in [y*y,x*y]] for H in [x,y]])
C=-moment((U-u)*Q**2*K)
assert red(A.det()+r*z*(z-1)**2)==0
assert red(C-r*(r-1)*(6*z**3+2*z**2+3*z+4)/25)==0
assert moment((U-u)*u**2*y**3)==0
assert moment(u*u**2*y**3)==1+r*z
assert red(moment(U*Q.subs(r,0))).subs(r,0)==0
# period of L1, keep direction depending on r: calculate directly
assert s.expand((1+r*z)-(1+r*z**2))==r*z-r*z**2
# all monomial numerator degree patterns that can contribute
for n in range(1,51):
 h1=(-2*n+3)%5; h3=(-3*n+3)%5
 assert (h1+h3==1)==(n%5 in [1,4])
print('All exact tests passed.')
print('IFT diagonal factors:',-2*A, C, -2*(1+r*z))
