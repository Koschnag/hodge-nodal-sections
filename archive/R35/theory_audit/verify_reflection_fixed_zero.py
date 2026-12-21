"""Exact checks for the fixed-zero reflection lemma, 2026-12-05."""
import itertools
import sympy as s

x, y, b, e, c, rho, t = s.symbols('x y b e c rho t')


def coefficient(poly, k):
    return s.expand(poly).coeff(x, 10-k).coeff(y, k)


def O(c, d):
    # Polynomial expression, so no numerical or formal division by d required.
    A = x*x+c*y*y
    return x*y*(A**4+2*d*d*x*x*y*y*A**2+d**4*x**4*y**4/s.Integer(5))


def zero(expr):
    assert s.expand(expr) == 0, s.factor(expr)


zero(10*b*O(c, b)-((x*x+b*x*y+c*y*y)**5-(x*x-b*x*y+c*y*y)**5))
expected = {1:1, 3:4*c+2*b*b, 5:6*c*c+4*c*b*b+b**4/s.Integer(5),
            7:c*c*(4*c+2*b*b), 9:c**4}
for k in range(11):
    zero(coefficient(O(c,b),k)-expected.get(k,0))
print('O coefficient identities: passed')

P = x*y*(x*x+b*x*y+y*y)*(x*x-b*x*y+y*y)*(x*x+e*x*y+rho*y*y)*(x*x-e*x*y+rho*y*y)
zero(coefficient(P,1)-1)
zero(coefficient(P,3)-(2+2*rho-b*b-e*e))
zero((coefficient(P,3)-coefficient(O(1,b),3)).subs(e**2,b*b+2-2*rho)-4*(rho-1-b*b))
zero((1-rho*rho)*(rho+1)+(rho-1)*(rho+1)**2)
zero(s.expand(O(1,b)-O(-1,e)).subs({b**4:4,b**2:-2,e**4:4,e**2:2}))
print('Reflection product obstruction and exceptional-case equality: passed')

f = [x*y,
     t*x*x+(t*t-1)*x*y+t*y*y,
     t*x*x-(t*t-1)*x*y+t*y*y,
     t*x*x-(t*t+1)*x*y-t*y*y,
     t*x*x+(t*t+1)*x*y-t*y*y]
A = [64*t*t*(1-t**8),t*t+1,-t*t-1,t*t-1,1-t*t]
zero(sum(a*g**5 for a,g in zip(A,f)))
print('Ulas five-term identity: passed')


def L(g):
    return t*t*coefficient(g,3)-2*(t**4+1)*coefficient(g,1)


for g in f:
    zero(L(g**5))
zero(L(s.prod(f))+4*t**4*(t**4+1))
print('Ulas annihilator L(s_i^5)=0 and L(P)=-4*t^4*(t^4+1): passed')


def abc(g):
    h=s.expand(g)
    return h.coeff(x,2),h.coeff(x).coeff(y),h.coeff(y,2)


D = [1,t**4-6*t*t+1,t**4-6*t*t+1,t**4+6*t*t+1,t**4+6*t*t+1]
for g,d0 in zip(f,D):
    aa,bb,cc=abc(g)
    zero(bb*bb-4*aa*cc-d0)
R = [t*t,t*t,-t*t,-t*t,4*t*t*(t*t-1)**2,
     8*t**4,8*t**4,8*t**4,8*t**4,-4*t*t*(t*t+1)**2]
for (i,j),r0 in zip(itertools.combinations(range(5),2),R):
    aa,bb,cc=abc(f[i]);dd,ee,ff=abc(f[j])
    zero(s.Matrix([[aa,bb,cc,0],[0,aa,bb,cc],[dd,ee,ff,0],[0,dd,ee,ff]]).det()-r0)
print('Five discriminants and ten homogeneous resultants: passed')

# Uniform rank witnesses on t*(t^4-1)!=0.
formdet=s.Matrix([abc(f[0]),abc(f[1]),abc(f[3])]).det()
zero(formdet-2*t*t)
even1=s.expand(f[1]**5+f[2]**5)
even2=s.expand(f[3]**5+f[4]**5)
even_det=s.Matrix([[coefficient(even1,k),coefficient(even2,k)] for k in (0,10)]).det()
zero(even_det+8*t**10)
zero(coefficient(f[1]**5-f[2]**5,1)-10*t**4*(t*t-1))
print('Uniform form/power rank witnesses: passed')
print('ALL EXACT CHECKS PASSED')
