#!/usr/bin/env python3
"""Prepare all 425 fixed-locus descriptors and an exact equation generator.

This does not compute a saturation or classify the complement.
Import fixed_equations(descriptor) to construct any chosen fixed ideal.
"""
from itertools import product, permutations
from pathlib import Path
import json
import sympy as s

def canonical(v):
    return tuple((x-v[-1])%5 for x in v)

def act(p,v):
    out=[0]*5
    for i in range(5):out[p[i]]=v[i]
    return canonical(out)

H=[(a,b,c,(-a-b-c)%5,0) for a,b,c in product(range(5),repeat=3)]
identity=tuple(range(5))
descriptors=[]
for p in permutations(range(5)):
    if p==identity or tuple(p[p[i]] for i in range(5))!=identity:continue
    for h in H:
        if canonical(tuple(a+b for a,b in zip(h,act(p,h))))!=(0,)*5:continue
        descriptors.append({'phase_exponents':list(h),'permutation':list(p)})
assert len(descriptors)==425

u,v,w,zeta=s.symbols('u v w zeta')
a,b,c,d,e,f,q0,q1,q2,q3,q4=s.symbols('a b c d e f q0 q1 q2 q3 q4')
variables=[a,b,c,d,e,f,q0,q1,q2,q3,q4]
frame=s.Matrix([[1,0,0],[0,1,0],[0,0,1],[a,b,c],[d,e,f]])
Q=w*w+q0*u*u+q1*u*v+q2*v*v+q3*u*w+q4*v*w
qmonomials=[u*u,u*v,v*v,u*w,v*w]

def fixed_equations(descriptor):
    """Eleven generators in Q(zeta)[a,...,q4], with Phi_5(zeta)=0."""
    p=descriptor['permutation'];h=descriptor['phase_exponents']
    G=s.zeros(5,5)
    for i in range(5):G[p[i],i]=zeta**h[p[i]]
    image=G*frame
    T=image[:3,:]
    equations=list(image[3:,:]-frame[3:,:]*T)
    transformed=Q.subs(dict(zip([u,v,w],T*s.Matrix([u,v,w]))),simultaneous=True)
    poly=s.Poly(s.expand(transformed),u,v,w)
    multiplier=poly.coeff_monomial(w*w)
    diff=s.Poly(s.expand(transformed-multiplier*Q),u,v,w)
    equations.extend(diff.coeff_monomial(mon) for mon in qmonomials)
    cyclotomic=zeta**4+zeta**3+zeta**2+zeta+1
    return [s.rem(s.expand(eq),cyclotomic,zeta) for eq in equations]

if __name__=='__main__':
    # Confirm the generator's convention using the exact full-Hilbert sample.
    tau={'phase_exponents':[0]*5,'permutation':[1,0,3,2,4]}
    pt=dict(zip(variables,[13,4,1,16,6,6,-5,8,-8,8,-1]))
    assert all(int(eq.subs(pt))%17==0 for eq in fixed_equations(tau))
    odd={'phase_exponents':[0]*5,'permutation':[1,0,2,3,4]}
    assert any(int(eq.subs(pt))%17 for eq in fixed_equations(odd))
    data={'status':'425 descriptors prepared; equation generator checked; complement NOT classified',
          'zeta_relation':'zeta^4+zeta^3+zeta^2+zeta+1=0',
          'matrix_convention':'G[permutation[i],i]=zeta^phase_exponents[permutation[i]]',
          'chart':'z=(u,v,w,a*u+b*v+c*w,d*u+e*v+f*w); Q=w^2+q0*u^2+q1*u*v+q2*v^2+q3*u*w+q4*v*w',
          'fixed_equations':'Let T be first three rows of G*frame. Impose lower two rows G*frame-frame*T=0 and the five non-w^2 coefficients of Q(T*x)-coeff_w^2(Q(T*x))*Q(x)=0.',
          'next_operation':'Remove the union of the 425 fixed loci from the smooth generic conic scheme. No saturation has been computed.',
          'involutions':descriptors}
    Path(__file__).with_name('involution_fixed_loci.json').write_text(json.dumps(data,indent=2)+'\n')
    print('425 involution descriptors generated; universal fixed-equation formula checked at the full-Hilbert sample; no saturation performed.')
