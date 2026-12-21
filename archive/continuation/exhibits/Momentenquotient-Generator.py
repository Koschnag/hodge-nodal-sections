#!/usr/bin/env python3
"""Exact finite quotient of conic family, marked open saturation over F17(w), bounded Groebner attempt."""
import sympy as S,json,time,hashlib,signal
from pathlib import Path
started=time.time()
w,E,c,T,P,u,v,x,z=S.symbols("w E c T P u v x z")
vs=[E,c,T,P,u,v]
def emit(stage,**kw):
 obj={"schema":"hodge.marked-saturation.v1","stage":stage,"elapsed_seconds":round(time.time()-started,3),
      "source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),**kw}
 Path("saturation-checkpoint.json").write_text(json.dumps(obj,indent=2,sort_keys=True)+"\n")
 print(json.dumps({k:q for k,q in obj.items() if k not in ["equations","moment_coefficients"]}),flush=True)
def integral(poly):
 return S.Poly(S.expand(poly),*vs,w).clear_denoms()[1].as_expr()
pair=2*((1+x)**6+15*w*x*(1+x)**4+15*w*w*x*x*(1+x)**2+w**3*x**3)
pair+=2*((E+c*x)**6+15*T*x*(E+c*x)**4+15*T*T*x*x*(E+c*x)**2+T**3*x**3)
prod=((1+x)**2-w*x)*((E+c*x)**2-T*x)*P*(1+u*x+v*x*x)
seqpoly=S.Poly(S.expand(10*prod-pair),x)
mom=[seqpoly.nth(j)/S.binomial(6,j) for j in range(7)]
eq=[integral(mom[j+2]-u*mom[j+1]+v*mom[j]) for j in range(5)]
delta=u*u-4*v
eq.append(integral(u*mom[0]*mom[1]-v*mom[0]**2-mom[1]**2-P**6*delta))
# Universal reconstruction identity.
X,Y,r,s=S.symbols("X Y r s")
seq=[X*r**j+Y*s**j for j in range(7)]
assert all(S.expand(seq[j+2]-(r+s)*seq[j+1]+r*s*seq[j])==0 for j in range(5))
assert S.expand((r+s)*seq[0]*seq[1]-r*s*seq[0]**2-seq[1]**2-X*Y*(r-s)**2)==0
mark={w:2,E:4,c:1,T:8,P:6,u:5,v:3};p=17
def modrat(q):
 n,d=S.cancel(q).as_numer_denom();return int(n)%p*pow(int(d)%p,-1,p)%p
assert all(modrat(q.subs(mark))==0 for q in eq)
J=S.Matrix([[modrat(S.diff(q,t).subs(mark)) for t in vs] for q in eq])
det=int(J.det())%p;assert det!=0
factor=P*T*delta*(E-c)*(E+c)
unit=modrat(factor.subs(mark));assert unit!=0
linear=S.Poly(eq[0],P)
assert linear.degree()==1
L=linear.nth(1);K=linear.nth(0)
Lmark=modrat(L.subs(mark))
metadata={"parameter":"w=b^2=1/a","variables":[str(t) for t in vs],
 "marked_point":{str(k):int(q) for k,q in mark.items()},
 "marked_jacobian_determinant_mod17":det,
 "saturation_factor":str(factor),"factor_value_at_mark_mod17":unit,
 "first_recurrence_P_coefficient_at_mark":Lmark,
 "exact_quotient_reconstruction":True,
 "claim_scope":"Exact open algebraic quotient over Q; Groebner attempt only over F17(w). No characteristic-zero global factor claim.",
 "equations":[str(q) for q in eq],"moment_coefficients":[str(q) for q in mom]}
Path("saturation-equations.json").write_text(json.dumps(metadata,indent=2)+"\n")
emit("exact_generator_and_mark_verified",**metadata)
def alarm(signum,frame):raise TimeoutError("bounded 180 second Groebner budget")
signal.signal(signal.SIGALRM,alarm);signal.alarm(180)
try:
 emit("generic_family_saturation_started",**metadata)
 # w remains transcendental: saturation occurs before any w=0 specialization.
 domain=S.GF(17).frac_field(w)
 gb=S.groebner(eq+[z*factor-1],z,E,c,T,P,u,v,domain=domain,order="grevlex",method="f5b")
 signal.alarm(0)
 assert not (len(gb.polys)==1 and gb.polys[0].as_expr()==1),"Contradicts the etale marked horizontal branch."
 polynomials=[str(q.as_expr()) for q in gb.polys]
 Path("saturation-groebner.json").write_text(json.dumps({"polynomials":polynomials},indent=2)+"\n")
 emit("generic_family_saturation_complete",basis_size=len(polynomials),
      zero_dimensional=bool(gb.is_zero_dimensional),**metadata)
except TimeoutError as e:
 emit("bounded_groebner_timeout",message=str(e),**metadata)
