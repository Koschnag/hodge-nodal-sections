import sympy as s
import json
from pathlib import Path
S,T,Z,a2,a3,eta,u,v,w=s.symbols('S T Z a2 a3 eta u v w')
r,alpha,tau=s.symbols('r alpha tau')
z=[(S-a3*Z)/2,(S+a3*Z)/2,(T+Z)/2,(T-Z)/2,-a2*T]
F=s.expand(16*(sum(x**5 for x in z)-5*eta*s.prod(z)))
F0=S**5+10*r*S**3*Z**2+5*r*r*S*Z**4+(1-16*alpha)*T**5+10*T**3*Z**2+5*T*Z**4+5*tau*T*(S*S-r*Z*Z)*(T*T-Z*Z)
assert s.expand(F-F0.subs({r:a3*a3,alpha:a2**5,tau:eta*a2}))==0
q=u*S*S+v*S*T+w*T*T
rem=s.rem(F0,Z*Z+q,Z).expand()
coeff=[rem.coeff(S,5-i).coeff(T,i) for i in range(6)]
assert s.expand(rem-s.Add(*[coeff[i]*S**(5-i)*T**i for i in range(6)]))==0
c=1+2/s.sqrt(5); h,L,H,J,E=s.symbols('h L H J E'); K=s.QQ.algebraic_field(c)
def pol(x,*vars):return s.Poly(x,*vars,domain=K).as_expr()
assert s.simplify(5*c*c-10*c+1)==0
# c=ru, d=rv=L*h², e=rw=E*h⁴, j=tau*h=J*h²
# equivalently u=c*h, v=L*h³, w=E*h⁵, tau=J*h, r=1/h
sub={r:1/h,u:c*h,v:L*h**3,w:E*h**5,tau:J*h}
cc=[s.expand(co.subs(sub)) for co in coeff]
# middle coefficient factors
j0=pol(-(2*(c-1)*L+c*c)/(c*(c+1)),L)
e0=pol(-(L*L+j0*(2*c+1)*L+2*c*L)/(2*(c-1)),L)
assert pol(cc[1]/(5*h*h)- (2*(c-1)*L+J*c*(c+1)+c*c),L,J,h)==0
assert pol(cc[2]/(5*h**4)-(2*(c-1)*E+L*L+J*(2*c+1)*L+2*c*L),L,J,E,h)==0
# after reconstruction, 3 and 4 coefficients scale as h and L*h³
f0=pol(s.expand(cc[3].subs({J:j0,E:e0})/(5*h)),L,h)
g0=pol(s.cancel(cc[4].subs({J:j0,E:e0})/(5*L*h**3)),L,h)
print('j',j0,'e',e0)
print('f0',f0,'g0',g0)
f=pol(f0.subs(h**5,H),L,H); g=pol(g0.subs(h**5,H),L,H)
assert not f.has(h) and not g.has(h)
F1=s.Poly(f,H).coeff_monomial(H); F0=s.Poly(f,H).coeff_monomial(1)
G1=s.Poly(g,H).coeff_monomial(H); G0=s.Poly(g,H).coeff_monomial(1)
D=pol(F1*G0-G1*F0,L)
print('F1',F1,'F0',F0,'G1',G1,'G0',G0)
print('D factor',s.factor(D,extension=c))
print('gcd constants',s.gcd(s.Poly(F0,L,domain=K),s.Poly(G0,L,domain=K)))
assert D!=0
assert s.gcd(s.Poly(F0,L,domain=K),s.Poly(G0,L,domain=K)).degree()==0
# Since F0,G0 cannot vanish together, at each actual L one coefficient F1 or G1 is nonzero.
# Degree D gives count upper bound, not a proof of existence of any root.
cert={'field':'Q(sqrt(5)); conjugation covers other c','j':str(j0),'e':str(e0),'f':str(f),'g':str(g),'D':str(D),'D_factor':str(s.factor(D,extension=c)),'D_degree':int(s.Poly(D,L,domain=K).degree()),'gcd_F0_G0':'1','direct_coordinate_reconstruction':True}
assert pol(D-L*(-s.Rational(4025,2)+900*s.sqrt(5))*(L-1-9*s.sqrt(5)/20)*(L**2+(41*s.sqrt(5)/80+s.Rational(21,16))*L-s.Rational(83,320)-37*s.sqrt(5)/320),L)==0
cert['branches']=[]
# Exact quotient-ring classification of the three possible nonzero L roots.
for fac,m in s.factor_list(D,L,extension=c)[1]:
    P=s.Poly(fac,L,domain=K).monic()
    if P.as_expr()==L:continue
    def red(x):return s.rem(s.Poly(x,L,domain=K),P).as_expr()
    def inv(x):return s.invert(s.Poly(x,L,domain=K),P).as_expr()
    try: H0=red(-F0*inv(F1))
    except s.NotInvertible: H0=red(-G0*inv(G1))
    assert red(F1*H0+F0)==0 and red(G1*H0+G0)==0
    W=red(e0*H0); A=red((1-10*W+5*W**2+5*j0*W*(1+W))/16)
    det=red(4*c*e0-L**2)
    print('factor',P.as_expr(),'H',H0,'det',det,'alpha',A)
    rec={'factor':str(P.as_expr()),'H':str(H0),'det_normalized':str(det),'alpha':str(A)}
    cert['branches'].append(rec)
    if P.degree()==1: assert det==0
    else: assert P.degree()==2 and det!=0 and A!=0
    if det!=0 and A!=0:
        et=red(j0**5*H0*inv(A)); print('eta^5',et)
        assert red(et*A-j0**5*H0)==0
        for val in (H0,det,A):assert s.gcd(s.Poly(val,L,domain=K),P).degree()==0
        X=s.Symbol('X'); R=s.Poly(P.as_expr(),L,domain=K.poly_ring(X)).resultant(s.Poly(X-et,L,domain=K.poly_ring(X)))
        norm=s.Poly(s.expand(R*R.xreplace({s.sqrt(5):-s.sqrt(5)})),X,domain=s.QQ).clear_denoms()[1].primitive()[1]
        print('eta5 polynomial',norm.as_expr(),s.factor(norm.as_expr()))

        expected=180249344*X**4-88422411088*X**3+3246872530979*X**2-11502201690*X+360855
        assert norm.as_expr()==expected
        assert s.gcd(norm,norm.diff()).degree()==0
        rec['eta5']=str(et); rec['eta5_polynomial']=str(expected); rec['H_det_alpha_units']=True
        assert s.gcd(s.Poly(j0,L,domain=K),P).degree()==0
Path(__file__).with_name('boundary_certificate.json').write_text(json.dumps(cert,indent=2)+'\n')
print('PASS: all exact assertions')
