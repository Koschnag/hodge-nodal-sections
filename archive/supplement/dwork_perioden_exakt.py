from fractions import Fraction as F
from math import factorial, floor, ceil
# interval arithmetic using exact rational endpoints
class I:
 def __init__(self,a,b=None):self.a=F(a);self.b=F(a if b is None else b)
 def __add__(self,o):
  if not isinstance(o,I):o=I(o)
  return I(self.a+o.a,self.b+o.b)
 __radd__=__add__
 def __neg__(self):return I(-self.b,-self.a)
 def __sub__(self,o):return self+-o if isinstance(o,I) else self+(-I(o))
 def __mul__(self,o):
  if not isinstance(o,I):o=I(o)
  v=[self.a*o.a,self.a*o.b,self.b*o.a,self.b*o.b];return I(min(v),max(v))
 __rmul__=__mul__
 def __truediv__(self,o):
  if not isinstance(o,I):o=I(o)
  assert o.a*o.b>0
  return self*I(1/o.b,1/o.a)
 def __pow__(self,n):
  a=I(1)
  for _ in range(n):a=a*self
  return a
 def short(self,scale=10**22):return I(F(floor(self.a*scale),scale),F(ceil(self.b*scale),scale))
 def out(self):return float(self.a),float(self.b)
# Gamma(r/6)=6 integral_0^2 t^(r-1)exp(-t^6)dt + tail
# Taylor degrees 250 (upper) and 251 (lower); tail < 2^-64.
def gamma(r):
 s=sum((F(6*(-1)**n*2**(r+6*n),(r+6*n)*factorial(n)) for n in range(251)),F(0))
 nextterm=F(6*2**(r+6*251),(r+6*251)*factorial(251))
 return I(s-nextterm,s+F(1,2**64)).short()
K=[I((-1)**j*6**j)/ (gamma(5-j)**6*factorial(j)) for j in range(5)]
C=[[1,(-1)**(j+1),[1,-1,-2,-1,1][j]] for j in range(5)]
def row(t,N=100):
 z=t**6; f=[];d=[]
 for j in range(5):
  a=F(1);s=a;ds=j*a
  for n in range(N):
   k=6*n+j;a*=z*F((k+1)**5, (k+2)*(k+3)*(k+4)*(k+5)*(k+6));s+=a;ds+=(6*(n+1)+j)*a
  tail=a*z/(1-z); dtail=a*z*((6*(N+1)+j)/(1-z)+6*z/(1-z)**2)
  f.append((K[j]*t**j*I(s,s+tail)).short());d.append((K[j]*t**(j-1)*I(ds,ds+dtail)).short())
 return [sum(f[j]*C[j][i] for j in range(5)) for i in range(3)],[sum(d[j]*C[j][i] for j in range(5)) for i in range(3)]
def dist(a):
 if ceil(a.a)<=floor(a.b):return F(0)
 return min(a.a-floor(a.a),ceil(a.b)-a.b)
for t in [F(1,10),F(1,4),F(1,2),F(3,4),F(9,10)]:
 a,b=row(t);c=[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
 x,y=(c[0]/c[2]).short(),(c[1]/c[2]).short()
 # disregard numerator bound; stronger test all denominators <=1000
 mind=min(max(dist(x*q),dist(y*q)) for q in range(1,1001))
 print(t,x.out(),y.out(),'certified distance lower', float(mind), 'width',float(x.b-x.a),float(y.b-y.a))
