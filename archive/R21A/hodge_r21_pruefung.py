#!/usr/bin/env python3
"""Exact identity checks for R21-A; not a formal proof of the Chow arguments."""
import sympy as s
import json, itertools, pathlib
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
A,b,c,d,P,v,w,u,a,k,r=s.symbols('A b c d P v w u a k r')
checks={}
# Product-map discriminant, with d^2=c.
Qp=v**2-(A+2*d)*v+b
Qm=v**2-(A-2*d)*v+b
assert s.expand(Qp*Qm-v**2*((A-v-b/v)**2-4*d*d))==0
D1=s.discriminant(Qp,v); D2=s.discriminant(Qm,v)
assert s.expand(D1-D2-8*A*d)==0
assert s.expand((D1+D2)/2-(A*A+4*d*d-4*b))==0
assert s.factor(s.resultant(Qp,Qm,v))==16*b*d*d
assert s.expand((w*w-(A-v-b/v)*w+c).subs({A:0,c:b})-(w+v)*(w+b/v))==0
checks['product_discriminant']={'resultant':str(s.factor(s.resultant(Qp,Qm,v))), 'difference_of_quadratic_discriminants':str(s.expand(D1-D2)), 'split_factorization':'(w+v)*(w+b/v)', 'constant_pair_products_A_numerator':str(s.expand(u*(k-u-a/u)))}
# Independent coefficient comparison for square of the monic quartic v^2 Delta.
# Square monic quadratic (v^2+L v+M)^2 -> L=-A, M=b-2c, etc? expand correctly.
F=s.Poly(s.expand((v*v-A*v+b)**2-4*c*v*v),v)
L,M=s.symbols('L M')
E=s.Poly(s.expand(F.as_expr()-(v*v+L*v+M)**2),v)
assert s.expand(E.coeff_monomial(v**3))==-2*A-2*L
assert s.expand(E.coeff_monomial(v**2).subs(L,-A))==2*b-4*c-2*M
assert s.factor(E.coeff_monomial(v).subs({L:-A,M:b-2*c}))==-4*A*c
assert s.factor(E.coeff_monomial(1).subs(M,b-2*c))==4*c*(b-c)
checks['independent_square_test']={'v_coefficient_after_solving':str(s.factor(E.coeff_monomial(v).subs({L:-A,M:b-2*c}))), 'constant_after_solving':str(s.factor(E.coeff_monomial(1).subs(M,b-2*c)))}
# Sum map and three-coordinate map: simple poles.
Ds=A*A-4/(P*v*(b-v))
assert s.simplify(s.limit(v*Ds,v,0)+4/(P*b))==0
assert s.simplify(Ds.subs(b,0)-(A*A+4/(P*v*v)))==0
assert s.discriminant(A*A*v*v+4/P,v)==-16*A*A/P
assert s.simplify(s.limit(u/(u*(k-u)),u,0)-1/k)==0
D3=(A-v)**2-4/(P*v)
assert s.simplify(s.limit(v*D3,v,0)+4/P)==0
checks['sum_and_triple_maps']={'sum_pole_residue':str(s.limit(v*Ds,v,0)), 'sum_b0_numerator_discriminant':str(s.discriminant(A*A*v*v+4/P,v)), 'sum_exception_inverse_product_residue':str(s.limit(1/(k-u),u,0)), 'triple_pole_residue':str(s.limit(v*D3,v,0))}
# Count maps; first pair unordered, second pair unordered disjoint.
I=set(range(6)); maps=[(i,j) for i in itertools.combinations(range(6),2) for j in itertools.combinations(sorted(I-set(i)),2)]
assert len(maps)==len(set(maps))==90
assert len(list(itertools.combinations(range(6),3)))==20
checks['maps']={'product':90,'sum':90,'triple':20}
# Five-variable torus isogeny for one coordinate fixed.
E5=5*s.eye(4)-s.ones(4)
assert E5.det()==125
assert list(smith_normal_form(E5,domain=ZZ).diagonal())==[1,5,5,5]
ker=[t for t in itertools.product(range(5),repeat=4) if all(int(z)%5==0 for z in E5*s.Matrix(t))]
assert len(ker)==125
checks['quintic_cover']={'matrix':str(E5),'det':125,'kernel_count':len(ker)}
# Critical coordinate values at k=8 exp(i pi/6).
f=r*(8-r)**5+5**5
assert s.expand(s.diff(f,r)-(r-8)**4*(8-6*r))==0
assert s.gcd(f,s.diff(f,r))==1
assert f.subs(r,0)==5**5
checks['critical_polynomial']={'expanded':str(s.expand(f)),'derivative':str(s.factor(s.diff(f,r))), 'gcd_with_derivative':str(s.gcd(f,s.diff(f,r))), 'degree':s.degree(f,r)}
# Explicit rational discriminant on the v11 rescaled model, product -1 and sum 8.
t,e2,e3,e4,e5=s.symbols('t e2 e3 e4 e5')
poly=t**6-8*t**5+e2*t**4-e3*t**3+e4*t*t-e5*t-1
D=s.Poly(s.discriminant(poly,t),e2,e3,e4,e5)
assert D.total_degree()<=10
# independent exact evaluations via Sylvester determinant at 3 integral coefficient tuples.
for vals in [(0,0,0,0),(1,-2,3,-4),(15,20,15,6)]:
    sub=dict(zip((e2,e3,e4,e5),vals)); p=s.Poly(poly.subs(sub),t); q=p.diff(); n=p.degree();m=q.degree()
    mat=s.zeros(n+m)
    for i in range(m):
        for j,x in enumerate(p.all_coeffs()):mat[i,i+j]=x
    for i in range(n):
        for j,x in enumerate(q.all_coeffs()):mat[m+i,i+j]=x
    assert D.as_expr().subs(sub)==(-1)**(n*(n-1)//2)*mat.det()
checks['rational_model_discriminant']={'monomials':len(D.terms()),'total_degree':D.total_degree(),'sylvester_tests':3}
root=pathlib.Path(__file__).parent
(root/'hodge_r21_diskriminante.txt').write_text(str(D.as_expr())+'\n')
(root/'hodge_r21_zertifikat.json').write_text(json.dumps(checks,indent=2,default=str)+'\n')
print(json.dumps(checks,indent=2,default=str))
