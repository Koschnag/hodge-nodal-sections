#!/usr/bin/env python3
"""Generate rational Euclidean certificates for the five low-degree p cases.

Arithmetic is exact in QQ[theta]/(q), where q is one of the specified
irreducible degree-one, degree-two, or degree-four polynomials.  The separate
verifier checks polynomial identities and does not repeat Euclidean/GB work.
"""
from pathlib import Path
import json, hashlib, time
import sympy as s
ROOT=Path(__file__).parent
BASE=ROOT.parent
S,p,a,t=s.symbols('S p a t')
LOC={'S':S,'p':p,'a':a,'t':t}

class FieldPolys:
    def __init__(self, x, theta, modulus):
        self.x=x;self.theta=theta
        self.q=s.Poly(modulus,theta,domain=s.QQ).monic()
        self.zero=s.Poly(0,theta,domain=s.QQ)
        self.one=s.Poly(1,theta,domain=s.QQ)
    def trim(self,f):
        while f and f[-1].is_zero:f.pop()
        return f
    def parse(self,expr):
        poly=s.Poly(expr,self.x,self.theta,domain=s.QQ)
        out=[]
        for (i,j),co in poly.terms():
            while len(out)<=i:out.append(self.zero)
            out[i]=(out[i]+s.Poly(co*self.theta**j,self.theta,domain=s.QQ)).rem(self.q)
        return self.trim(out)
    def expression(self,f):
        return s.expand(sum(co.as_expr()*self.x**i for i,co in enumerate(f)))
    def add(self,f,g,sign=1):
        return self.trim([(f[i] if i<len(f) else self.zero)
                          +sign*(g[i] if i<len(g) else self.zero)
                          for i in range(max(len(f),len(g)))])
    def scale(self,f,c):return self.trim([(x*c).rem(self.q) for x in f])
    def mul(self,f,g):
        if not f or not g:return []
        out=[self.zero]*(len(f)+len(g)-1)
        for i,x in enumerate(f):
            for j,y in enumerate(g):out[i+j]=(out[i+j]+x*y).rem(self.q)
        return self.trim(out)
    def divide(self,f,g):
        assert g
        rem=f.copy();quo=[self.zero]*max(0,len(f)-len(g)+1)
        inv=g[-1].invert(self.q)
        while rem and len(rem)>=len(g):
            shift=len(rem)-len(g);fac=(rem[-1]*inv).rem(self.q)
            quo[shift]=fac
            for j,co in enumerate(g):rem[shift+j]=(rem[shift+j]-fac*co).rem(self.q)
            self.trim(rem)
        return self.trim(quo),rem
    def gcdex(self,f,g):
        oldr,r=f,g;oldu,u=[self.one],[];oldv,v=[],[self.one]
        while r:
            quotient,newr=self.divide(oldr,r)
            oldr,r=r,newr
            oldu,u=u,self.add(oldu,self.mul(quotient,u),-1)
            oldv,v=v,self.add(oldv,self.mul(quotient,v),-1)
        inv=oldr[-1].invert(self.q)
        return self.scale(oldu,inv),self.scale(oldv,inv),self.scale(oldr,inv)

def primitive(expr,*vars):
    return s.Poly(expr,*vars,domain=s.QQ).primitive()[1].as_expr()

plane_path=BASE/'agent_elimination/generic_plane_elimination.json'
plane=json.loads(plane_path.read_text())
G=s.sympify(plane['G'],locals=LOC)
R=s.sympify(plane['R21'],locals=LOC)
moduli=[p,p-1,35*p*p+66*p+35,p*p-6*p+1,p*p+1]
plane_certs=[]
for modulus in moduli:
    st=time.time()
    F=FieldPolys(S,p,modulus)
    gens=[primitive(F.expression(F.parse(expr)),S,p) for expr in (G,R)]
    u,v,gcd=F.gcdex(*map(F.parse,gens))
    target=F.expression(gcd)
    zero=F.add(F.add(F.mul(u,F.parse(gens[0])),F.mul(v,F.parse(gens[1]))),gcd,-1)
    assert not zero
    plane_certs.append({'modulus':str(modulus),'generators':list(map(str,gens)),
                        'multipliers':list(map(str,[F.expression(u),F.expression(v)])),
                        'target':str(target)})
    print('PLANE',modulus,'target',s.factor(target),'seconds',round(time.time()-st,3),flush=True)
plane_out={'source':str(plane_path.relative_to(BASE)),
           'source_sha256':hashlib.sha256(plane_path.read_bytes()).hexdigest(),
           'status':'rational polynomial identities modulo the listed branch polynomial',
           'cases':plane_certs}
(ROOT/'lowdegree_plane_certificates.json').write_text(json.dumps(plane_out,indent=2)+'\n')

even_path=BASE/'agent_audit/generic_even_system.json'
quad_path=BASE/'root_analysis/generic_symmetric_system.json'
even=json.loads(even_path.read_text());quad=json.loads(quad_path.read_text())
even_expr=[s.sympify(v,locals=LOC) for v in even['four_reduced_even_equations']]
Qa=s.together(s.sympify(quad['quotient_quad'],locals=LOC).subs(t,-a)).as_numer_denom()[0]
H4=61*S**4+52*S**3-128*S*S-80*S+48
unit_certs=[]
cases=[('q35',p,35*p*p+66*p+35,{S:5*p+5}),
       ('p1_quartic',S,H4,{p:1})]
for name,theta,modulus,sub in cases:
    st=time.time()
    F=FieldPolys(a,theta,modulus)
    gens=[primitive(F.expression(F.parse(expr.subs(sub))),a,theta) for expr in [Qa]+even_expr]
    polynomials=list(map(F.parse,gens))
    acc=polynomials[0]
    vec=[[F.one]]+[[] for _ in range(len(polynomials)-1)]
    used=1
    for j in range(1,len(polynomials)):
        u,v,gcd=F.gcdex(acc,polynomials[j])
        vec=[F.mul(u,w) for w in vec]
        vec[j]=F.add(vec[j],v)
        acc=gcd;used=j+1
        if len(acc)==1:break
    assert len(acc)==1 and acc[0]==F.one
    total=[]
    for w,g in zip(vec,polynomials):total=F.add(total,F.mul(w,g))
    assert total==[F.one]
    unit_certs.append({'name':name,'field_variable':str(theta),'modulus':str(modulus),
                       'substitution':{str(k):str(v) for k,v in sub.items()},
                       'generators':list(map(str,gens)),
                       'multipliers':[str(F.expression(w)) for w in vec],
                       'target':'1','generators_used':used})
    print('UNIT',name,'generators_used',used,'seconds',round(time.time()-st,3),flush=True)
unit_out={'sources':{str(path.relative_to(BASE)):hashlib.sha256(path.read_bytes()).hexdigest()
                     for path in [even_path,quad_path]},
          'status':'direct rational unit identities modulo the listed branch polynomial',
          'cases':unit_certs}
(ROOT/'lowdegree_even_certificates.json').write_text(json.dumps(unit_out,indent=2)+'\n')
print('All five low-degree branch certificates generated.',flush=True)
