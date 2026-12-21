import json, sympy as s
from rand_check import K,zz,A0,qS,qST,xx,yy,ev,P,x,y,P1
from pathlib import Path
j=json.loads(Path('factorization.json').read_text()); fs=[s.Poly.from_dict({(i,k):int(c) for i,k,c in v['terms']},(x,y),domain=s.ZZ) for v in j['remaining_factors'] if not v['rand_nonzero']];assert len(fs)==1; F=fs[0]
print('vanishing factor',F.as_expr(),flush=True)
# roots t1=a, t2=z*a in t=1+T/S. F0=A -16t^5+5p*t*(t-1)^2 + B*(t-1)^5.
# qS=(1-t1)(1-t2), qST=2-t1-t2. qT=1.
def tangent(dt1,dt2):
 ds=-(1-zz*A0)*dt1-(1-A0)*dt2; dst=-dt1-dt2
 return (ds/qST-qS*dst/qST**2,-dst/qST**2)
va=tangent(K.one,zz)
vp=tangent(5*P1*A0*(A0-1)**2/(80*A0**4),5*P1*zz*A0*(zz*A0-1)**2/(80*(zz*A0)**4))
fx,fy=ev(F.diff(x),(xx,yy)),ev(F.diff(y),(xx,yy))
da=fx*va[0]+fy*va[1]; dp=fx*vp[0]+fy*vp[1];print('dF/da',da,'dF/dr (a fixed)',dp,flush=True)
assert da==K.zero and dp!=K.zero
# check tangent compatibility with P: solve a' from dP/dr, since P=0 on the branch
px,py=ev(P.diff(x),(xx,yy)),ev(P.diff(y),(xx,yy)); pa=px*va[0]+py*va[1]; pp=px*vp[0]+py*vp[1]; assert pa!=K.zero
ap=-pp/pa
print('P determines a prime',ap,flush=True)
Path('tangent_certificate.json').write_text(json.dumps({'vanishing_factor':str(F.as_expr()),'dF_da':str(da),'dF_dr':str(dp),'P_da_nonzero':bool(pa),'a_prime_if_P':str(ap)},indent=2))
