#!/usr/bin/env python3
"""R14: exact lattice, polarization and infinite-orbit exclusion checks.

Default execution uses SymPy exact arithmetic only. --numerics adds an explicitly
exploratory mpmath evaluation at psi^6=1/4; it proves no rationality statement.
"""
from pathlib import Path
import argparse
import json
import sympy as sp

ROOT=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument("--numerics",action="store_true")
args=parser.parse_args()

# Gamma reflection identities are imposed symbolically, not numerically.
G1,G2,pi=sp.symbols("Gamma1over6 Gamma1over3 pi",positive=True)
G3=sp.sqrt(pi)
G4=2*pi/(sp.sqrt(3)*G2)
G5=2*pi/G1
calC=sp.simplify(G1*G2*G3*G4*G5/(18*pi**2))
assert sp.simplify(calC-2*sp.sqrt(pi)/(9*sp.sqrt(3)))==0
d0=calC*G1*G2*G3*G4/G5**5
d1=6*calC*G5*G1*G2*G3/G4**5
d2=sp.Rational(16,3)
d3=36*calC*G3*G4*G5*G1/G2**5
d4=54*calC*G2*G3*G4*G5/G1**5
assert sp.simplify(d0*d4)==sp.Rational(2,27)
assert sp.simplify(d1*d3)==8
assert 1-2*d2==-sp.Rational(29,3)

# Fermat polarization of the normalized f_m solutions:
# Q(u_m,u_n)=0 unless m+n=4.
H=sp.zeros(5)
for m in range(5):
    H[m,4-m]=sp.Rational((-1)**m*sp.factorial(m)*sp.factorial(4-m),24)
assert H[2,2]==sp.Rational(1,6)
K,c0=sp.symbols("K c0",nonzero=True)
W=sp.zeros(5)
for m in range(5):
    W[m,4-m]=(-1)**m*K
jets=c0*sp.diag(*[sp.factorial(m) for m in range(5)])
raw_pairing=jets*W.inv()*jets.T
assert raw_pairing.applyfunc(lambda y:sp.simplify(y*K/c0**2/24))==H
zeta=(1+sp.sqrt(3)*sp.I)/2
b=[-2*d0,2*d1,1-2*d2,2*d3,-2*d4]
beta_coeffs=[]
for j in range(6):
    beta_coeffs.append(sp.Matrix([sp.expand(b[m]*zeta**((2-m)*j)) for m in range(5)]))
alpha_coeff=sp.eye(5)[:,2]
assert all(sp.simplify(t)==0 for t in sum((beta_coeffs[j] for j in (0,2,4)),sp.zeros(5,1))+29*alpha_coeff)
assert all(sp.simplify(t)==0 for t in sum((beta_coeffs[j] for j in (1,3,5)),sp.zeros(5,1))+29*alpha_coeff)

# Compute the Gram entries from the product formulas and the true R11 phases.
distance_gram=[]
for j in range(6):
    val=sp.Rational(8,27)*(zeta**(2*j)+zeta**(-2*j))-8*(zeta**j+zeta**(-j))+sp.Rational(841,54)
    distance_gram.append(sp.simplify(val))
assert distance_gram==[sp.Rational(t,18) for t in (3,131,419,579,419,131)]
G=sp.Matrix([
 [3,-29,-29,-29,-29],
 [-29,3,131,419,579],
 [-29,131,3,131,419],
 [-29,419,131,3,131],
 [-29,579,419,131,3],
])/18
assert G.det()!=0 and G[0,0]==sp.Rational(1,6)

# Rational geometric lattice L: coordinates in (alpha,beta0,beta1,beta2,beta3).
e=[sp.eye(5)[:,j] for j in range(5)]
alpha=e[0]
beta=e[1:]+[-29*alpha-e[1]-e[3],-29*alpha-e[2]-e[4]]
assert len(beta)==6
reflections=[]
multipliers=(1,5,14,19,14,5)
for j in range(6):
    delta=alpha-beta[j]
    norm=(delta.T*G*delta)[0]
    assert norm==sp.Rational(32,9)
    T=sp.eye(5)-sp.Rational(2,1)/norm*delta*(delta.T*G)
    assert all(t.q==1 for t in T)
    assert T*T==sp.eye(5) and T.det()==-1
    assert T.T*G*T==G and T*alpha==beta[j]
    for k in range(6):
        assert T*beta[k]==beta[k]+multipliers[(k-j)%6]*(alpha-beta[j])
    reflections.append(T)

# Restrict the true form to the only remaining real Hodge-candidate space.
indices=(0,1,4)
GS=G.extract(indices,indices)
assert GS==sp.Matrix([[3,-29,-29],[-29,3,579],[-29,579,3]])/18
a,beta0,d,k,t,u,v=sp.symbols("a b d k t u v")
vector=sp.Matrix([a,beta0,d])
norm=sp.expand((vector.T*GS*vector)[0])
N=sp.expand(18*norm.subs({a:k+t,beta0:-t}))
expected=3*k*k+64*k*t-58*k*d+64*t*t-1216*t*d+3*d*d
assert sp.expand(N-expected)==0
positive=sp.expand(N.subs({k:sp.Rational(61,3)*d+u,t:d+v}))
expected_positive=sp.Rational(640,3)*d*d+128*d*u+sp.Rational(640,3)*d*v+3*u*u+64*u*v+64*v*v
assert sp.expand(positive-expected_positive)==0
assert all(c>0 for mon,c in sp.Poly(positive,d,u,v).terms())
# For d=1 the integer cone gives u>=2/3, v>=1.
minimum=sp.simplify(positive.subs({d:1,u:sp.Rational(2,3),v:1})/18)
assert minimum==sp.Rational(310,9)
# For d>=2, dropping all u terms gives a strictly larger bound already.
large_d_bound=sp.Rational(1,18)*(sp.Rational(640,3)*4+sp.Rational(640,3)*2+64)
assert large_d_bound==sp.Rational(224,3)>minimum
assert G[0,0]<minimum

# A concrete infinite family remains inside the three-dimensional candidate space.
T0S=reflections[0].extract(indices,indices)
T3S=reflections[3].extract(indices,indices)
assert T0S==sp.Matrix([[0,1,19],[1,0,-19],[0,0,1]])
assert T3S==sp.Matrix([[0,19,1],[0,1,0],[1,-19,0]])
R=T0S*T3S
lam=sp.symbols("lambda")
assert sp.expand(R.charpoly(lam).as_expr()-(lam-1)*(lam*lam-398*lam+1))==0
seed=sp.Matrix([1,0,0])
assert R*seed!=seed
examples=[]
for n in range(5):
    point=R**n*seed
    assert (point.T*GS*point)[0]==sp.Rational(1,6)
    assert sp.igcd(*list(point))==1
    examples.append([int(z) for z in point])

certificate={
 "all_exact_assertions_passed":True,
 "gamma_products":{"d0*d4":"2/27","d1*d3":"8"},
 "Fermat_polarization":[[str(t) for t in row] for row in H.tolist()],
 "geometric_Gram":[[str(t) for t in row] for row in G.tolist()],
 "Fourier_relations":["beta4=-29*alpha-beta0-beta2","beta5=-29*alpha-beta1-beta3"],
 "all_six_geometric_reflection_matrices":[[[int(t) for t in row] for row in T.tolist()] for T in reflections],
 "reflection_multipliers_by_distance":list(multipliers),
 "invariant_lattice":"Z-span(alpha,beta0,beta1,beta2,beta3)",
 "Hodge_cone_norm_polynomial":str(positive),
 "lattice_Hodge_norm_lower_bound":"310/9",
 "Fermat_monodromy_orbit_norm":"1/6",
 "infinite_three_space_orbit_matrix":R.tolist(),
 "orbit_characteristic_polynomial":"(lambda-1)*(lambda^2-398*lambda+1)",
 "infinite_orbit_examples":examples,
 "scope":"No nonzero rational multiple of any monodromy translate of alpha is Hodge on 0<psi<1. Other rational lines remain open."
}
if args.numerics:
    import mpmath as mp
    mp.mp.dps=100
    ps=mp.power(mp.mpf(1)/4,mp.mpf(1)/6)
    common=mp.fprod(mp.gamma(mp.mpf(j)/6) for j in range(1,6))/(18*mp.pi**2)
    ds=[(-1)**m*common*mp.fprod(mp.gamma(mp.mpf(j-m)/6) for j in range(5) if j!=m)/mp.gamma(mp.mpf(5-m)/6)**5 for m in range(5)]
    def f(m,z):
        aa=mp.mpf(m+1)/6
        den=[aa+mp.mpf(j)/6 for j in range(1,6) if aa+mp.mpf(j)/6!=1]
        return z**m*mp.hyper([aa]*5,den,z**6)
    def P(z): return f(2,z)
    def B(z): return P(z)-2*sum((-1)**m*ds[m]*f(m,z) for m in range(5))
    def N(z): return B(-z)
    pp,bb,nn=[g(ps) for g in (P,B,N)]
    p1,b1,n1=[mp.diff(g,ps) for g in (P,B,N)]
    w=pp*b1-p1*bb
    aval=(bb*n1-b1*nn)/w
    cval=(nn*p1-n1*pp)/w
    certificate["exploration_only_at_psi6_one_quarter"]={
      "psi":mp.nstr(ps,70),"A":mp.nstr(aval,70),"C":mp.nstr(cval,70),
      "warning":"Approximate evaluation only; neither rationality nor irrationality is proved."
    }
output=ROOT/"r14_perioden_spezialpunkt_zertifikat.json"
output.write_text(json.dumps(certificate,indent=2,default=str)+"\n")
summary={k:v for k,v in certificate.items() if k not in ("all_six_geometric_reflection_matrices","geometric_Gram","Fermat_polarization")}
print(json.dumps(summary,indent=2,default=str))

