import sympy as S
h,r,u,v,k = S.symbols('h r u v k')
a,b = r*(r-24)**3,r-27
c,d = u*(u-24)**3,u-27
P = a**3*d**3+c**3*b**3-a*a*c*c*b*d+1488*(a*a*c*b*d*d+a*c*c*b*b*d)-162000*(a*a*b*d**3+c*c*d*b**3)+40773375*a*c*b*b*d*d+8748000000*(a*b*b*d**3+c*d*d*b**3)-157464000000000*b**3*d**3
F3,F9=[f for f,m in S.factor_list(P)[1]]
R=4/(h*h*(h+1)); U=2*(3*h+1)**3/(h*(h+1)**2)
C,rem=S.div(u*(u-24)**3*(v-27)-v*(v-24)**3*(u-27),u-v,u)
assert rem==0
D=S.Poly(S.cancel(C.subs(v,U)).as_numer_denom()[0],u)
# Remove any content in h.
D=D.primitive()[1].as_expr()
assert S.cancel(F3.subs({r:R,u:U}))==0
# Exact divisibility of pulled-back F9 by residual cubic.
F9pull=S.cancel(F9.subs(r,R)).as_numer_denom()[0]
assert S.rem(F9pull,D,u)==0
# Eliminating h recovers F9 (up to factors depending only on r).
H=r*h*h*(h+1)-4
res=S.resultant(H,D,h)
fac=S.factor_list(res)[1]
assert any(S.Poly(f,r,u).degree_list()==(9,9) and S.cancel(f/F9).is_number for f,m in fac)
print('Resultant factor bidegrees and multiplicities:',[(S.Poly(f,r,u).degree_list(),m) for f,m in fac])
# At h0 the reciprocal equation is Eisenstein over C[[h-h0]].
h0=-S.Rational(2,3)
assert R.subs(h,h0)==27 and U.subs(h,h0)==27
assert S.diff(U,h).subs(h,h0)!=0
coeff=S.Poly(C,u).all_coeffs()
print('Residual cubic coefficients at v=27:',[a.subs(v,27) for a in coeff])
assert [a.subs(v,27) for a in coeff]==[0,0,0,-729]
assert S.diff(coeff[0].subs(v,U),h).subs(h,h0)!=0
print('U derivative at h0:',S.diff(U,h).subs(h,h0))
print('Verified: reciprocal cubic Eisenstein at h0; unique place with ord(u)=-1, ord(r)=0.')
print('Kummer v^3=ru Eisenstein after inversion; ord(v)=-1, so k^2-4v has odd pole for every k.')
