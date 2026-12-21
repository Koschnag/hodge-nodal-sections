#!/usr/bin/env python3
"""R32 exact full-Hilbert deformation certificate at two finite-field I2 points.

This does NOT classify all general conics. It certifies two etale local
branches, including a point in the ten-distinct-coordinate-roots open.
"""
from pathlib import Path
import itertools,json
import sympy as s
u,v,w,X,Y=s.symbols('u v w X Y')
mons=[u**(5-i)*v**i for i in range(6)]+[u**(4-i)*v**i*w for i in range(5)]
qmons=[u*u,u*v,v*v,u*w,v*w]
cases=[
 dict(prime=13,eta=2,a1=5,a2=2,a3=6,x=1,y=2,b=3,expected_det=4),
 dict(prime=17,eta=3,a1=6,a2=14,a3=4,x=4,y=7,b=4,expected_det=6)]
records=[]

def coeff_vector(poly):
 pp=s.Poly(s.expand(poly),u,v,w)
 return [int(pp.coeff_monomial(m)) for m in mons]

def original_at(point,eta):
 z=[u,v,w,point[0]*u+point[1]*v+point[2]*w,point[3]*u+point[4]*v+point[5]*w]
 Q=w*w+sum(point[6+i]*qmons[i] for i in range(5))
 F=s.expand(sum(t**5 for t in z)-5*eta*s.prod(z))
 C,R=s.div(F,Q,w)
 return z,Q,C,s.expand(R)

for data in cases:
 p=data['prime']; eta=data['eta'];a1=data['a1'];a2=data['a2'];a3=data['a3']
 red=lambda f:s.Poly(s.expand(f),u,v,w,modulus=p).as_expr()
 ia3=pow(a3,-1,p)
 z=[u,v,w,ia3*(u-v)+w,-a1*(u+v)-a2*(ia3*(u-v)+2*w)]
 z=list(map(red,z))
 S=a1*(z[0]+z[1]);T=a2*(z[2]+z[3]);Z=a2*(z[2]-z[3])
 Q0=red(data['x']*S*S+S*T+data['y']*T*T+data['b']*Z*Z)
 leading=int(s.Poly(Q0,w).LC())%p
 assert leading!=0
 Q=red(Q0*pow(leading,-1,p))
 F=red(sum(a**5 for a in z)-5*eta*s.prod(z))
 C,R=s.div(F,Q,w);C=red(C);R=red(R)
 assert R==0
 # Conic and ambient quintic are smooth at the parameter.
 Hess=s.hessian(Q,(u,v,w)); conic_disc=int(Hess.det())%p
 assert conic_disc and pow(eta,5,p)!=1 and eta%p
 # All SIX plane directions and FIVE equation directions. Formula derives
 # by differentiating F=Q*C and reducing delta(F)-C*delta(Q) modulo Q.
 rem=lambda f:red(s.rem(red(f),Q,w))
 grad=[5*z[i]**4-5*eta*s.prod(z[j] for j in range(5) if j!=i) for i in [3,4]]
 cols=[rem(a*b) for a in grad for b in [u,v,w]]+[rem(-C*a) for a in qmons]
 M=s.Matrix([[int(s.Poly(col,u,v,w).coeff_monomial(mon))%p for col in cols] for mon in mons])
 det=int(M.det())%p
 assert det==data['expected_det']
 eta_col=s.Matrix([a%p for a in coeff_vector(rem(-5*s.prod(z)))])
 derivative=[int(a)%p for a in -M.inv_mod(p)*eta_col]
 # Tau=(12)(34) preserves plane and Q. In graph coordinates tau sends
 # (u,v,w) to (v,u,z4); Q has the same monic w² normalization here.
 assert red(z[3].subs({u:v,v:u,w:z[3]},simultaneous=True)-z[2])==0
 assert red(z[4].subs({u:v,v:u,w:z[3]},simultaneous=True)-z[4])==0
 assert red(Q.subs({u:v,v:u,w:z[3]},simultaneous=True)-Q)==0
 planes=[int(s.Poly(z[j],u,v,w).coeff_monomial(t))%p for j in [3,4] for t in [u,v,w]]
 qco=[int(s.Poly(Q,u,v,w).coeff_monomial(t))%p for t in qmons]
 point=planes+qco
 # Numerical Hensel witnesses to p³; existence/uniqueness at every order
 # comes from the invertible Jacobian, not from these finite witnesses.
 lifted=[]
 for n in [1,2]:
  _,_,_,res=original_at(point,eta)
  vec=coeff_vector(res)
  modulus=p**n
  assert all(t%modulus==0 for t in vec)
  rhs=s.Matrix([(-t//modulus)%p for t in vec])
  correction=[int(t)%p for t in M.inv_mod(p)*rhs]
  point=[point[i]+modulus*correction[i] for i in range(11)]
  _,qlift,_,rnext=original_at(point,eta)
  assert all(t%(modulus*p)==0 for t in coeff_vector(rnext))
  # The explicitly computed lifts satisfy the expected fixed-plane locus.
  a,b,c,d,e,f=point[:6]
  assert (a+b)%(modulus*p)==0 and (c-1)%(modulus*p)==0
  assert (d-e-f*a)%(modulus*p)==0
  qdiff=s.Poly(s.expand(qlift.subs({u:v,v:u,w:a*u+b*v+c*w},simultaneous=True)-qlift),u,v,w)
  assert all(int(t)%(modulus*p)==0 for t in qdiff.coeffs())
  lifted.append({'modulus':modulus*p,'plane_and_conic_coefficients':point.copy()})
 records.append({**data,'plane_coordinates':[str(t) for t in z],'Q':str(Q),'cubic_quotient':str(C),
  'conic_hessian_determinant':conic_disc,'Jacobian':[[int(t) for t in row] for row in M.tolist()],'Jacobian_determinant':det,
  'unique_parameter_derivative_mod_prime':derivative,'hensel_witnesses':lifted})

# Same F17 example directly in the R31 binary-quadratic chart, so every
# normalized shape and scale direction is also checked independently.
c,ell,eta=s.symbols('c ell eta')
A3,B3,C3,A4,B4,C4,A5,B5,C5=s.symbols('A3 B3 C3 A4 B4 C4 A5 B5 C5')
xs=[c,ell,A3,B3,C3,A4,B4,C4,A5,B5,C5]
forms=[X*Y,c*(X-Y)*(X-ell*Y),A3*X*X+B3*X*Y+C3*Y*Y,A4*X*X+B4*X*Y+C4*Y*Y,A5*X*X+B5*X*Y+C5*Y*Y]
identity=s.Poly(s.expand(sum(f**5 for f in forms)-5*eta*s.prod(forms)),X,Y)
eq=[identity.coeff_monomial(X**(10-i)*Y**i) for i in range(11)]
vals=[3,7,4,1,-7,-1,3,-8,8,-3,-1]
pt=dict(zip(xs,vals));pt[eta]=3
assert all(int(f.subs(pt))%17==0 for f in eq)
J=s.Matrix([[int(s.diff(f,x).subs(pt))%17 for x in xs] for f in eq])
assert int(J.det())%17==4
open_value=int((c*ell*(ell-1)*(ell*A3-C3)).subs(pt))%17
assert open_value!=0
ff=[s.Poly(f.subs(pt),X,Y,modulus=17) for f in forms]
co=[[int(f.coeff_monomial(mon))%17 for mon in [X*X,X*Y,Y*Y]] for f in ff]
discs=[(b*b-4*a*cc)%17 for a,b,cc in co]
assert all(discs)
resultants=[]
for i,j in itertools.combinations(range(5),2):
 a,b,cc=co[i];d,e,f=co[j]
 Syl=s.Matrix([[a,b,cc,0],[0,a,b,cc],[d,e,f,0],[0,d,e,f]])
 resultants.append(int(Syl.det())%17)
assert all(resultants)
rankminor=s.Matrix(co[:3]).det()%17
assert rankminor!=0
# Exact link to the original graph plane: the supplied binary forms satisfy
# z4=13z1+4z2+z3, z5=16z1+6z2+6z3 and the displayed graph-conic equation.
red2=lambda f:s.Poly(s.expand(f),X,Y,modulus=17).as_expr()
fexpr=[f.as_expr() for f in ff]
assert red2(fexpr[3]-13*fexpr[0]-4*fexpr[1]-fexpr[2])==0
assert red2(fexpr[4]-16*fexpr[0]-6*fexpr[1]-6*fexpr[2])==0
Q17=s.sympify(records[1]['Q'],locals={'u':u,'v':v,'w':w})
assert red2(Q17.subs({u:fexpr[0],v:fexpr[1],w:fexpr[2]}))==0
binary={'prime':17,'eta':3,'variables':[str(t) for t in xs],'point':vals,
 'forms':[str(f.as_expr()) for f in ff],'Jacobian':[[int(t) for t in row] for row in J.tolist()],'Jacobian_determinant':4,
 'coordinate_discriminants':discs,'coordinate_pair_resultants':resultants,'rank_minor':int(rankminor),'open_condition':open_value}
certificate={'status':'all exact assertions passed','sympy_version':s.__version__,
 'full_plane_chart_points':records,'general_binary_chart_point':binary,
 'conclusion':'At both exact finite-field points the full fixed-eta Hilbert Jacobian is invertible. The associated relative scheme is etale over Z_(p)[eta] locally; its unique formal characteristic-zero branch retains the double-transposition symmetry. The F17 point lies in the ten-distinct-coordinate-roots open.',
 'limits':'No claim that all conics lie on these local branches, that all I2 points are etale, that a new nonsymmetric conic exists, or that the general symmetry-free complement is empty. Hensel computations to p^3 are witnesses; all-order uniqueness uses the proved invertible Jacobian.'}
Path(__file__).with_name('general_deformation_certificate.json').write_text(json.dumps(certificate,indent=2)+'\n')
print('PASS: full 11-direction Hilbert Jacobians det4 mod13, det6 mod17; independent binary-chart det4 mod17; all ten roots distinct at F17; Hensel witnesses through p^3 and preserved symmetry.')
