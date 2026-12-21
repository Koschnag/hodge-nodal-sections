import sympy as s
from itertools import combinations
x,y,a,b,c,t,u=s.symbols('x y a b c t u'); I=s.I
f=[-2*(-I)**j*x*x-2*x*y+I**j*y*y for j in range(4)]
vec=lambda p:s.Matrix([s.expand(p).coeff(x,10-k).coeff(y,k) for k in range(11)])
A=s.Matrix.hstack(*[vec(h**5) for h in f]); P=s.expand(s.prod(f)); assert A.rank()==3
assert A*s.Matrix([1,-1,1,-1])==s.zeros(11,1)
assert P==-16*x**8+56*x**4*y**4-y**8
# Direct coefficient identity / necessary conditions, independent of nullspace solver.
g=a*x*x+b*x*y+c*y*y; H=vec(g*P-t*g**5)
L=[{3:1},{0:s.Rational(15,2),4:1},{1:s.Rational(3,10),5:1},{2:-s.Rational(1,2),6:1},{7:1}]
for d in L:
 row=s.Matrix([[d.get(k,0) for k in range(11)]])
 assert row*A==s.zeros(1,4)
E=[s.factor(sum(v*H[k] for k,v in d.items())) for d in L]
assert E[0]==-10*a*a*b*t*(2*a*c+b*b)
assert E[4]==-10*c*c*b*t*(2*a*c+b*b)
# b=1, c=-1/(2a): contradictory nonzero constants
assert s.simplify(-2*E[1].subs({b:1,c:-1/(2*a)})/a+10*E[2].subs({b:1,c:-1/(2*a)}))==640
# b=0,a=1: force c^2=-1/4, t=-64/5, then direct check below
assert s.simplify(-2*E[1].subs({b:0,a:1}))==20*c*c*t+15*t+128
assert s.simplify(-2*E[3].subs({b:0,a:1})/c)==20*c*c*t-5*t-128
assert s.simplify(E[2].subs({a:0,b:1,c:0}))==s.Rational(256,5)-t
cases=[(x*y,[s.Rational(1,20)-u,u,s.Rational(1,20)-u,u,s.Rational(256,5)],(-x,y),[2,3,0,1],-1),
 (x*x+I*y*y/2,[-u+(1-I)/20,u-(1-I)/20,-u,u,-s.Rational(64,5)],(-I*y/2,x),[1,0,3,2],I/2),
 (x*x-I*y*y/2,[-u,u+(1+I)/20,-u-(1+I)/20,u,-s.Rational(64,5)],(I*y/2,x),[3,2,1,0],-I/2)]
# Homogeneous resultant of two quadratics, including roots at infinity.
def coeffs(h): return [s.expand(h).coeff(x,2-k).coeff(y,k) for k in range(3)]
def res(h,k):
 p,q,r=coeffs(h); z,v,w=coeffs(k)
 return s.simplify(s.Matrix([[p,q,r,0],[0,p,q,r],[z,v,w,0],[0,z,v,w]]).det())
for g,lam,xy,perm,scale in cases:
 ff=f+[g]; V=s.Matrix.hstack(*[vec(h**5) for h in ff]); assert V.rank()==4
 assert (V*s.Matrix(lam)-vec(P*g)).applyfunc(s.expand)==s.zeros(11,1)
 assert s.Matrix([coeffs(h) for h in ff]).rank()==3
 assert all(s.simplify(q*q-4*p*r)!=0 for p,q,r in map(coeffs,ff))
 assert all(res(h,k)!=0 for h,k in combinations(ff,2))
 # Under common scale, fifth powers of original weighted coordinates permute.
 for j,k in enumerate(perm+[4]):
  H=s.expand(ff[j].subs({x:xy[0],y:xy[1]},simultaneous=True));
  assert s.expand(lam[j]*H**5-scale**5*lam[k]*ff[k]**5)==0
 assert s.expand(s.prod([h.subs({x:xy[0],y:xy[1]},simultaneous=True) for h in ff])-scale**5*P*g)==0
 z=s.factor(1/(5**5*s.prod(lam)))
 assert s.diff(z,u)!=0
 print('g=',g,'; weights=',lam,'; eta^5=',z,'; symmetry=',perm)
print('All exact tests passed.')
