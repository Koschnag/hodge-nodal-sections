import sympy as s
from hodge_r27_pruefung import Q,P,u,v,x,y
z=s.symbols('z'); K=s.QQ.algebraic_field(s.CRootOf(z**4+z**3+z**2+z+1,0)); zz=K.unit
# domain's unit is generator
one=K.one
A0=(46*zz**3+8*zz**2+46*zz)/55
qS=(1-A0)*(1-zz*A0); qST=2-(1+zz)*A0
xx=qS/qST; yy=one/qST
print('xx yy',xx,yy)
# evaluation exact via Horner powers

def ev(F,vals):
 return sum((K.convert(c)*vals[0]**i*vals[1]**j for (i,j),c in F.terms()),K.zero)
assert ev(P,(xx,yy))==K.zero
print('grad nonzero',ev(P.diff(x),(xx,yy))!=K.zero,ev(P.diff(y),(xx,yy))!=K.zero)
D=(xx*yy)**2-3*xx*yy+1
print('D',D, bool(D));assert D
# solve F0 at p=0; use Q0 and C from R26 by exact division in K[S] for S=1, variable w = T.
w=s.symbols('w'); a=16*A0**5
# T coefficients in binary normalized quotient: qST * (A-16(1+w)^5)/((w+1-a0)*(w+1-z*a0))
qq=s.Poly.from_dict({(0,):qS,(1,):qST,(2,):one},w,domain=K)
ff=s.Poly.from_dict({(i,):(-16*s.binomial(5,i) if i else a-16) for i in range(6)},w,domain=K)
cc,rr=ff.div(qq);assert rr.is_zero
# F0 quotient for q=q_original/qST, multiply by qST
c=[cc.rep.nth(i)*qST for i in range(4)]
# determinant F2 with p=0, using unscaled matrix
from sympy.polys.matrices import DomainMatrix
mat=DomainMatrix([[c[0],xx,K.zero,-10*a],[c[1],K.one,xx,K.zero],[c[2],yy,K.one,K.zero],[c[3],K.zero,yy,K.zero]],(4,4),K)
print('det',mat.det());assert mat.det()!=K.zero
# P1 not zero and comparison at roots for q variation
P1=(-32*zz**3-64*zz**2-32*zz)*A0**4
assert P1!=K.zero
assert A0*(A0-1)**2-zz*A0*(zz*A0-1)**2!=K.zero
print('nonconstant projection proved')
