import sympy as S
r,u,h,k,zeta = S.symbols('r u h k zeta')
a,b = r*(r-24)**3,r-27
c,d = u*(u-24)**3,u-27
P = a**3*d**3+c**3*b**3-a*a*c*c*b*d+1488*(a*a*c*b*d*d+a*c*c*b*b*d)-162000*(a*a*b*d**3+c*c*d*b**3)+40773375*a*c*b*b*d*d+8748000000*(a*b*b*d**3+c*d*d*b**3)-157464000000000*b**3*d**3
factors = S.factor_list(P)[1]
assert [(S.Poly(v,r,u).degree_list(),m) for v,m in factors] == [((3,3),1),((9,9),1)]
F=factors[0][0]
R=4/(h*h*(h+1)); U=2*(3*h+1)**3/(h*(h+1)**2); W=2*(3*h+1)/(h*(h+1))
assert S.cancel(F.subs({r:R,u:U}))==0
assert S.cancel(R*U-W**3)==0
# Normalized 2-isogeny: E1 has rational 2-torsion x=-h^2/4.
p=h*h*(h+1)/4;x=-h*h/4
assert S.expand(x**3+x*x/4+p*x/2+p*p/4)==0
a=(1-3*h*h)/4;b=h**3*(3*h+2)/16;A=-2*a;B=a*a-4*b
c4=16*(A*A-3*B);c6=-64*A**3+288*A*B
p2=1/U;d4=1-24*p2;d6=-1+36*p2-216*p2*p2
assert S.cancel(c4/d4-(3*h+1)**4)==0
assert S.cancel(c6/d6-(3*h+1)**6)==0
D=k*k*h*(h+1)-8*zeta*(3*h+1)
assert S.expand(S.discriminant(D,h)-(k**4-16*zeta*k*k+576*zeta*zeta))==0
# Nonzero numerator at poles h=0,-1, hence discriminant is not a square.
assert D.subs(h,0)==-8*zeta and D.subs(h,-1)==16*zeta
print('Bidegrees:',[(S.Poly(v,r,u).degree_list(),m) for v,m in factors])
print('Cubic factor:',F)
print('Parametrization, cube identity, rational isogeny invariants, discriminant: verified.')
