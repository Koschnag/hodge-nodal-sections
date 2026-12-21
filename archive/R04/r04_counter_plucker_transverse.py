"""Exact transversality of the Pluecker deformation to scroll incidence.

For tau=1/100 the ambient quartic is smooth by the explicit estimate supplied
in the parent calculation.  This file certifies the Pluecker identity and the
normal-space transversality, not the flat-limit cycle identification.
"""
from fractions import Fraction as Q
import json
import r04_counter_fermatscroll_Q as m

tau=Q(1,100)
u=[tuple(int(i==j) for i in range(6)) for j in range(6)]
def mon(i,j,c=1):return {m.addex(u[i],u[j]):Q(c)}
def quad(a,b,c,d):return m.add(mon(a,b),mon(c,d),scale=-1)
def scale(P,a):return {e:a*c for e,c in P.items() if a*c}

# Pluecker coordinates of [[y0,y1,y3,y4],[y1,y2,y4,y5]].
q12=quad(0,2,1,1); q13=quad(0,4,1,3); q14=quad(0,5,1,4)
q23=quad(1,4,2,3); q24=quad(1,5,2,4); q34=quad(3,5,4,4)
q=[q12,q13,q14,q23,q24,q34]
def plucker(q):
    return m.add(m.add(m.mul(q[0],q[5]),m.mul(q[1],q[4]),scale=-1),m.mul(q[2],q[3]))
assert not plucker(q)

A=m.add(mon(0,0),mon(4,4,tau**2))
B=m.add(mon(2,2,tau**4),mon(3,3))
C=m.add(mon(1,1),mon(5,5,tau**8))
F=m.add(m.add(m.mul(q13,A),m.mul(q23,B),scale=-tau),m.mul(q24,C),scale=tau**3)
delta=[{},scale(C,-tau**3),scale(B,-tau),{},scale(A,-1),{}]
G=plucker(delta)
assert G==scale(m.mul(A,C),-tau**3)
# Polynomial identity P(q+eps*delta)=eps*F+eps^2*G, by coefficients.
assert m.add(plucker([m.add(a,b) for a,b in zip(q,delta)]),G,scale=-1)==F

def restriction(P):
    out=[Q(0)]*45
    for e,c in P.items():
        out[9*sum(e[3:])+e[1]+2*e[2]+e[4]+2*e[5]]+=c
    return out
assert not any(restriction(F))

M=[[] for _ in range(45)]
for i in range(6):
    for j in range(6):
        v=restriction(m.mul(m.deriv(F,i),{u[j]:Q(1)}))
        for row,c in zip(M,v):row.append(c)
v=restriction(G)
_,piv=m.rref(M)
_,augpiv=m.rref([row+[a] for row,a in zip(M,v)])
assert len(piv)==29 and len(augpiv)==30

# Produce an explicit rational functional annihilating every normal image
# but not G|S.  This is a compact independent certificate of the rank jump.
Rt,pt=m.rref(list(map(list,zip(*M))))
witness=None
for j in range(45):
    if j in pt: continue
    ell=[Q(0)]*45; ell[j]=Q(1)
    for i,k in enumerate(pt):ell[k]=-Rt[i][j]
    value=sum((a*b for a,b in zip(ell,v)),Q(0))
    if value:
        assert all(sum((ell[i]*M[i][k] for i in range(45)),Q(0))==0 for k in range(36))
        witness=(ell,value);break
assert witness is not None

if __name__=='__main__':
    ell,value=witness
    print(json.dumps({'field':'Q','tau':str(tau),
      'normal_matrix_shape':[45,36],'rank_normal':len(piv),'rank_adjoin_G':len(augpiv),
      'G_restriction':[[i,str(a)] for i,a in enumerate(v) if a],
      'annihilating_functional':[[i,str(a)] for i,a in enumerate(ell) if a],
      'functional_on_G':str(value),
      'scope':'transversality and Pluecker identity; flat-limit class requires geometric argument'},indent=2))
