import sympy as s
R,a,b,c,x=s.symbols('R a b c x')
for n in (3,5,7,9,11):
    P=s.expand((R+a)*(2*s.chebyshevt(n,R/2)+b)-c)
    d=(n+1)//2
    for twist in (0,1):
        fac=R**2-4 if twist else 1
        deg=d-twist
        S=R**deg
        for j in range(1,deg+1):
            S+=s.expand(P-fac*S**2).coeff(R,2*d-j)*R**(deg-j)/2
        rem=s.Poly(P-fac*S**2,R)
        high=[rem.nth(j) for j in range(2,2*d) if rem.nth(j)!=0]
        if n==3 and not twist:
            B=a*(12-a*a)/8
            C=-9*(a*a-4)**2/64
            assert s.expand((P-S**2).subs({b:B,c:C}))==0
            print(n,twist,'square family: b=',B,'c=',C)
        else:
            g=s.Poly(s.gcd_list(high),a).monic().as_expr()
            assert g in ((a*a-4).expand(),((a*a-4)**2).expand())
            for av in (-2,2):
                bv=s.solve(rem.nth(1).subs(a,av),b)[0]
                cv=s.solve(rem.nth(0).subs({a:av,b:bv}),c)[0]
                assert cv==0
                assert s.expand((P-fac*S**2).subs({a:av,b:bv,c:cv}))==0
            print(n,twist,'gcd:',g,'all solutions c=0')
for k2 in (-2880,-64,100):
    P=s.Poly(729*(x-4)**6+512*k2**3*x*(12-x),x)
    assert P.degree()==6 and s.gcd(P,P.diff()).degree()==0
    assert all(P.eval(z)!=0 for z in (0,4,12))
    print('k^2=',k2,'six distinct admissible roots')
