"""Independent exact audit, 2026-12-05."""
import sympy as s
X,Y,B,e1,e2,e3,m,d,e,b = s.symbols('X Y B e1 e2 e3 m d e b')
E=(X+Y)**5+10*B*X*Y*(X+Y)**3+5*B**2*X**2*Y**2*(X+Y)
Q=(X+Y)**2-B*X*Y
R=X**3+e1*X**2*Y+e2*X*Y**2+e3*Y**3
def D(H):
    return e3*s.diff(H,X,3)-e2*s.diff(H,X,2,Y)+e1*s.diff(H,X,Y,2)-s.diff(H,Y,3)
def cs(H):
    return [s.expand(H).coeff(X,2-j).coeff(Y,j) for j in range(3)]
def zero(H):
    assert s.cancel(s.expand(H))==0,s.factor(H)
a=cs(D(E)/30);c=cs(D(Q*R)/6)
a_expected=[B**2*e1-B**2+6*B*e1-4*B*e2-6*B+2*e1-2*e2+2*e3-2,
            2*((B**2+6*B+2)*(e1-e2)+(4*B+2)*(e3-1)),
            -B**2*e2+B**2*e3+4*B*e1-6*B*e2+6*B*e3+2*e1-2*e2+2*e3-2]
c_expected=[(2-B)*e1**2-e1*e2+(3*B-6)*e2+9*e3,
            2*(e1**2+3*e1*e3-e2**2-3*e2),
            (6-3*B)*e1*e3+(B-2)*e2**2+e1*e2-9*e3]
for left,right in zip(a+c,a_expected+c_expected): zero(left-right)
print('Six apolarity coefficients derived and verified')
sub={e1:m+d,e2:m-d,e3:1+e}
aa=[s.expand(z.subs(sub)) for z in a]
S=aa[0]+aa[2];H=aa[1]/2
det=s.Matrix([[s.diff(S,z) for z in (d,e)],[s.diff(H,z) for z in(d,e)]]).det()
zero(det+2*B**3*(B+8))
zero(aa[0].subs({d:0,e:0})-B*((B+2)*m-B-6))
assert aa[0].subs({d:0,e:0,B:-2})==8
zero(c[0].subs({e1:(B+6)/(B+2),e2:(B+6)/(B+2),e3:1})-2*B**2*(B+8)/(B+2)**2)
print('Generic elimination and B=-2 exclusion verified')
special={B:-8,e:6*d/s.Integer(5),m:d/s.Integer(5)+s.Rational(1,3)}
for z in aa: zero(z.subs(special))
cp=[s.factor(z.subs(sub).subs(special)) for z in c]
expected=[128*d*(9*d+25)/75,256*d*(3*d+5)/75,128*d*(21*d+25)/75]
for left,right in zip(cp,expected): zero(left-right)
assert s.Poly(s.gcd(cp[0],cp[1]),d).degree()==1
print('B=-8 exceptional branch and common-zero exclusion verified')
v=s.sqrt(-2);r2=(-1+2*v)/3;r3=(-1-2*v)/3
beta=(1+11*v)/2;gamma=(1-11*v)/2
zero(E.subs(B,-8)-beta*(X+r2*Y)**5-gamma*(X+r3*Y)**5)
print('Four-support exceptional identity and coefficient orientation verified')

x,y=s.symbols('x y')
F=s.expand((x*x+b*x*y+y*y)**5)
C=[F.coeff(x,10-j).coeff(y,j) for j in range(11)]
for j in range(11): zero(C[j]-C[10-j])
for j,value in {0:1,1:5*b,2:5+10*b*b,3:20*b+10*b**3,4:10+30*b*b+5*b**4}.items(): zero(C[j]-value)
assert s.gcd(C[1],C[4])==5
assert s.gcd(C[2],C[3])==5
print('Order-five Fourier coefficient coprimality verified')
print('ALL EXACT CHECKS PASSED')
