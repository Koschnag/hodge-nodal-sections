from sympy import Matrix, Poly, discriminant, symbols
from audit_points import hesse_j, investigate

p=13
x=symbols('x')
shape=(11,7,4,0,0,12,3,4)
j,even,odd,phase=investigate(shape,p,8)
assert j not in hesse_j(p,8) and even==(13,5) and odd==(12,9) and not phase

def blocks(params,lam):
    p0,p1,r0,r1,r2,u0,u1,u2,n,h0,h1,h2,h3=params
    P=x*x+p1*x+p0; R=r2*x*x+r1*x+r0; M=x; N=n*x+1
    U=u2*x*x+u1*x+u0
    f=h3*x**3+h2*x*x+h1*x+h0
    A=10*(P*M**4+R*N**4)-lam*U*M**2*N**2
    B=20*(P**3*M**2+R**3*N**2)+lam*U*(P**2*N**2+R**2*M**2)
    C=2*(P**5+R**5)+U**5-lam*U*P**2*R**2
    return P,R,M,N,U,f,A,B,C

def equation(params,lam):
    *_,f,A,B,C=blocks(params,lam)
    pp=Poly(A*f*f+B*f+C,x)
    return [int(pp.nth(i)) for i in range(13)]

p0,p1,r0,r1,r2,u0,u1,n=shape
lam=8
u2=10*(1+r2*n**4)*pow(lam*n*n%p,-1,p)%p
v=[p0,p1,r0,r1,r2,u0,u1,u2,n,0,0,0,0]
*_,f,A,B,C=blocks(v,lam)
a=lambda F,i:int(Poly(F,x).nth(i))%p
v[12]=-a(B,8)*pow(a(A,5),-1,p)%p
for i in (2,1,0):
    v[9+i]=equation(v,8)[8+i]*pow(a(B,8),-1,p)%p
assert not any(c%p for c in equation(v,8))
r=2
assert (3*r**5-5)%p==0 and (10*r-r**6)%p==8
assert (pow(8,5,p)-pow(5,5,p))%p
base=tuple(v)
print('target r residue:',r,'lambda residue:',lam)
print('base polynomial coefficients:',base)

# Independent symbolic differentiation of the 13 polynomial equations.
params=symbols('a:13')
*_,f,A,B,C=blocks(params,8)
F=Poly(A*f*f+B*f+C,x)
assert F.degree()<=12
point=dict(zip(params,base))
J=Matrix([[int(F.nth(i).diff(par).subs(point))%p for par in params] for i in range(13)])
det=int(J.det())%p
assert det==5
inv=J.adjugate().applyfunc(lambda n:int(n)*pow(det,-1,p)%p)

modulus=p
for precision in range(2,9):
    delta=(3*r**5-5)//modulus*pow(15*r**4%p,-1,p)%p
    r-=modulus*delta
    r%=modulus*p
    assert (3*r**5-5)%(modulus*p)==0
    lam=(10*r-r**6)%(modulus*p)
    values=equation(v,lam)
    assert all(c%modulus==0 for c in values)
    corr=inv*Matrix([(-c//modulus)%p for c in values])
    v=[(a+modulus*int(d))%(modulus*p) for a,d in zip(v,corr)]
    modulus*=p
    assert not any(c%modulus for c in equation(v,lam))
    assert tuple(a%p for a in v)==base
    print(f'13^{precision}: r={r}; lambda={lam}; shape and f={tuple(v)}')

print('NON_PHASE_TARGET_CURVE_HENSEL_CERTIFIED')
