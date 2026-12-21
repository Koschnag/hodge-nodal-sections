"""Independent Newton-identity audit of the even/fixed-quadric involution case."""
import sympy as s
z,r,b,e,t,B,E,H=s.symbols('z r b e t B E H')
phi=r**4-r**3+r*r-r+1
red=lambda h:s.rem(s.expand(h),phi,r)
def zero(h): assert s.expand(h)==0,s.factor(h)
A=lambda rr,bb:rr*z*z+bb*(1+rr)*z+bb*bb+(rr-1)**2
W=lambda rr,bb:(1+rr)*z+2*bb
N=lambda rr,bb:s.expand(W(rr,bb)**5-5*A(rr,bb)*W(rr,bb)**3+5*A(rr,bb)**2*W(rr,bb))
U=t+b+r/t;V=r*t+b+1/t
zero(U+V-W(r,b).subs(z,t+1/t))
zero(U*V-A(r,b).subs(z,t+1/t))
zero(U**5+V**5-N(r,b).subs(z,t+1/t))
np=s.Poly(N(r,b),z)
zero(np.nth(5)-1-r**5)
zero(np.nth(4)-5*b*(1+r**4))
assert s.gcd(1+r**4,1+r**5)==1
assert s.gcd(r*r-r+1,1+r**5)==1
mods=[s.rem(np.nth(j),r**5+1,r) for j in range(5)]
zero(mods[1].subs({b**4:r*r/s.Integer(4),b*b:-r/s.Integer(2)})+15*r*r*(r+1)/4)
print('Newton expansion, degree coefficients, and r=-1 exceptional branch verified')

known={1:[4*r*r+3*r+4,4*r*r+3*r+4,4*r*r+4*r+4],
       3:[(-7*r*r+r-7)/11,(37*r**3+34*r-34)/11,(5*r**3-7*r*r+5*r)/11]}
defects={1:r*(8*r*r+7*r+8),3:3*(r-1)*(163*r*r+60*r+163)/121}
for k in (1,3):
    rr=red(r**k)
    a=[red(q) for q in mods]
    c=[red(q.subs({r:rr,b:e},simultaneous=True)) for q in mods]
    product=s.Poly(red(A(r,b)*A(rr,e)),z)
    exprs=[s.cancel((c[2]*a[4]-a[2]*c[4])/(50*b*e)),
           s.cancel((a[4]*product.nth(2)-r*rr*a[2])/(5*b)),
           s.cancel((a[4]*product.nth(3)-r*rr*a[3])/5)]
    lin=[]
    for expr in exprs:
        poly=s.Poly(red(expr),b,e)
        assert all(i+j in (0,2) for i,j in poly.monoms())
        transformed=poly.coeff_monomial(b*b)*B+poly.coeff_monomial(e*e)*E+poly.coeff_monomial(b*e)*H+poly.coeff_monomial(1)
        zero(transformed.subs({B:b*b,E:e*e,H:b*e})-poly.as_expr())
        lin.append(transformed)
    for eq in lin:
        assert red(eq.subs(dict(zip((B,E,H),known[k]))))==0
    M,rhs=s.linear_eq_to_matrix(lin,(B,E,H))
    assert s.gcd(red(M.det()),phi)==1
    assert red(known[k][2]**2-known[k][0]*known[k][1]-defects[k])==0
    assert s.gcd(defects[k],phi)==1
    basis=s.groebner(lin+[H*H-B*E,phi],B,E,H,r)
    assert list(basis)==[1]
    print(f'k={k}: independent linear system, stated solution, invertible defect, and Groebner [1] verified')
print('ALL EXACT CHECKS PASSED')
