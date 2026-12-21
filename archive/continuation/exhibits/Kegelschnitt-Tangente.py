"""A marked conic over a number field and an exact Hilbert tangent calculation."""
import sympy as sp

def calc(p,a,z):
    u,v,w=sp.symbols('u v w')
    b=4*z*pow(13*a,-1,p)%p
    assert (13*a**3-146)%p==0 and (949*(1+z**6)-160*z**3)%p==0
    assert 3*z*z*(2*949*z**3-160)%p!=0
    Q=u**2+a*v**2+b*w**2
    P=[u**2,a*v**2,b*w**2]
    R=65*(sum(f*f for f in P)-sum(P[i]*P[j] for i,j in [(0,1),(0,2),(1,2)]))
    F=65*u**6+730*v**6+(1+z**6)*w**6-60*z*u**2*v**2*w**2
    assert sp.Poly(F-Q*R,u,v,w,modulus=p).is_zero
    def basis(d):
        return [u**i*v**j*w**(d-i-j) for i in range(2) for j in range(d-i+1)]
    cols=[R*m for m in basis(2)]
    for i,(r,U) in enumerate(zip((2,3,z),(u,v,w))):
        other=[j for j in range(3) if j!=i]
        der=6*r**5*U**5-10*U*sp.prod((2,3,z)[j]*(u,v,w)[j]**2 for j in other)
        cols += [der*m for m in (u,v,w)]
    def reduced(f):
        ans=0
        for (i,j,k),c in sp.Poly(f,u,v,w,modulus=p).terms():
            ans+=c*u**(i%2)*(-a*v*v-b*w*w)**(i//2)*v**j*w**k
        return sp.Poly(ans,u,v,w,modulus=p)
    reduced_cols=list(map(reduced,cols))
    M=sp.Matrix([[col.coeff_monomial(m) for col in reduced_cols] for m in basis(6)])
    from sympy.polys.matrices import DomainMatrix
    A=DomainMatrix.from_Matrix(M).convert_to(sp.GF(p))
    pivcols=list(A.rref()[1]); pivrows=list(A.transpose().rref()[1])
    det=int(M.extract(pivrows,pivcols).det())%p
    assert det
    return {'p':p,'a':a,'z':z,'b':b,'rank':len(pivcols),'rows0':pivrows,'cols0':pivcols,'minor':det}
if __name__=="__main__":
 print(calc(17,5,5))
