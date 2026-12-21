from sympy import (Poly, Rational, cancel, expand, factor, factor_list,
                   gcd, gcd_list, rem, resultant, solve, symbols, together)

y,a,t,z,e=symbols('y a t z e')
q=(1-t*t)/4
p2=1-3*q
p1=1+e-3*q*z
P=p2*y*y+p1*y+e
D=(y+a*a)*(y+1)
local1=(1+a*a)/(2*a)
local2=-(a*a-1)**2/(8*a**3)
lead=(1-q)*t
R=lead*y**3+(a*p2+local1*p1+local2*e)*y*y+(a*p1+local1*e)*y+a*e
qq=Poly(together(R.subs(y,-a*a)).as_numer_denom()[0],e)
assert qq.nth(1)==expand(3*a*(a*a-1)**2)
ev=solve(qq.as_expr(),e)[0]
B=z-e
J=(y+z)**2+B*(y+z)+B*B
den=8*a**3
RR=Poly(expand(den*R),y)
FF=Poly(expand(den**2*(D*P**2-4*q**3*(y+a*a)*y**3*J)),y)
rr=Poly(expand(RR.as_expr()**2-FF.as_expr()),y)
assert [n for (n,),_ in rr.terms()]==[5,4,3]
entries=[]
outside=[]
for k in (5,4,3):
    f=factor(rr.nth(k).subs(e,ev))
    factored=factor_list(f.as_numer_denom()[0])[1]
    variable=[g for g,n in factored if Poly(g,z).degree()>0]
    assert len(variable)==1
    core=variable[0]
    entries.append(core)
    outside.append(factor(cancel(f.as_numer_denom()[0]/core)))
# All other factors are units under the stated gates, apart from at=1.
allowed={a,a-1,a+1,t*t+3,a*t-1}
for i,f in enumerate(outside):
    observed={g for g,n in factor_list(f)[1]}
    assert observed <= allowed
assert cancel((z-ev).subs(t,1/a))==0
lin=Poly(entries[0],z)
assert lin.degree()==1
l,m=lin.nth(1),lin.nth(0)
assert l==expand(3*(a*a-1)*(t*t-1)*(a*t*t-3*a+2*t))
assert factor(resultant(m,l,a))==52488*t*(t-3)**2*(t-1)**13*(t+1)**13*(t+3)**2
res=[resultant(entries[0],f,z) for f in entries[1:]]
C=3*a**4*t*t+9*a**4-6*a**3*t**3-18*a**3*t+4*a*a*t**4+8*a*a*t*t-12*a*a-2*a*t**3+26*a*t-11*t*t-1
common=factor(gcd(*res))
allow=a*a*(a*a-1)**4*(t*t-1)**2*(t*t+3)*(a*t-1)**4
assert cancel(common/(allow*C))==27
assert Poly(C,a).LC()==3*t*t+9
assert gcd_list(Poly(C,a).all_coeffs())==1
assert expand(rem(C,t*t+3,t)-32*(a*t+1))==0
assert C.subs({a:0,t:0})==-1

zz=cancel(-m/l)
b_function=cancel((z-ev).subs(z,zz))
mu_function=cancel((2*z-1-a*a).subs(z,zz))
T,s,A=symbols('T s A')
def mod_T(f):
    return rem(expand(f),T*T+3,T)

# Smooth finite branch at t=T, a=T/3. Local parameter s=t-T.
at=T/3+T*s*s/9
cc=Poly(expand(C.subs({a:at,t:T+s},simultaneous=True)),s)
assert all(mod_T(cc.nth(j))==0 for j in range(3))
assert mod_T(C.diff(a).subs({a:T/3,t:T},simultaneous=True))==32*T
def coefficients(f):
    pp=Poly(expand(f.subs({a:at,t:T+s},simultaneous=True)),s)
    return [mod_T(pp.nth(j)) for j in range(3)]
bn,bd=b_function.as_numer_denom()
mn,md=mu_function.as_numer_denom()
assert coefficients(bn)[:2]==[0,-32]
assert coefficients(bd)==[0,0,-16*T/3]
assert coefficients(mn)[0]==128*T/3 and coefficients(md)==[0,0,-16*T/3]
# Smooth infinity point with a=1/A and t=T, ramification 3.
p=Poly(C,a)
reverse=sum(p.nth(j)*A**(4-j) for j in range(5))
reverse_mod=Poly(mod_T(reverse.subs(t,T)),A)
assert all(reverse_mod.nth(j)==0 for j in range(3)) and reverse_mod.nth(3)==32*T
assert mod_T(reverse.diff(t).subs({A:0,t:T}))==6*T

print('Generic retained h=1: at=1 forces B=0; other branches force irreducible raw quartic')
print('On the quartic: val B=-1, val mu2=-2, hence val d=-7 at the smooth finite branch')
print('GENERIC_RETAINED_H1_CANONICAL_FIELDS_EXCLUDED')
