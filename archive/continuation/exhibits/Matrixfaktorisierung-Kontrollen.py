#!/usr/bin/env python3
"""Exact finite-field controls for a 6x6 determinantal matrix factorization.
Provenance: AI-assisted calculation, 2026-12-06. Standard library only.
This program writes no files. Run: python3 THIS_FILE

F = sum(x_i^6), i=0,...,5. All controls are at the Fermat parameter k=0.
In each coordinate pair choose roots r,s of t^6=-1 and put
Q=(x-r*y)(x-s*y), H=(x^6+y^6)/Q. With Q0=q,H0=A,
a=x2-r1*x3, b=x2-s1*x3, c=x4-r2*x5, d=x4-s2*x5, set
R=[[a,c,0],[0,b,d]], D=[R; H2,0,H1].
Then det(D)=a*b*H1+c*d*H2 and F=q*A+det(D).
U=[[D,-q*I],[A*I,adj(D)]], V=[[adj(D),q*I],[-A*I,D]].

The reported coefficient is exactly
 [x0^2*x1^2*x2^2*x3^2*x4^2*x5^2]
 tr(d0U*d1V*d2U*d3V*d4U*d5V-d0V*d1U*d2V*d3U*d4V*d5U).
No sign or scalar normalization is imposed. Matrix identities are checked
WITHOUT truncation. For this one coefficient we differentiate first and
then discard monomials with any exponent >2; subsequent exponents only add.
At the Fermat point J_F=(x_i^5) for these primes, so this coefficient is
unchanged by reduction modulo J_F. No claim concerns a surface on X10.
"""
import json
from functools import lru_cache

ZERO_EXP=(0,)*6
TARGET=(2,)*6

def constant(v,p): return {ZERO_EXP:v%p} if v%p else {}
def variable(i): return {tuple(int(j==i) for j in range(6)):1}
def add(a,b,p,sgn=1):
    out=dict(a)
    for e,c in b.items():
        value=(out.get(e,0)+sgn*c)%p
        if value: out[e]=value
        elif e in out: del out[e]
    return out

def scalar(a,v,p): return {e:c*v%p for e,c in a.items() if c*v%p}

@lru_cache(maxsize=600000)
def capped_exponent(e,f):
    g=tuple(a+b for a,b in zip(e,f))
    return g if max(g)<=2 else None

def product(a,b,p,cap=False):
    out={}
    for e,c in a.items():
        for f,d in b.items():
            g=capped_exponent(e,f) if cap else tuple(x+y for x,y in zip(e,f))
            if g is None: continue
            out[g]=(out.get(g,0)+c*d)%p
    return {e:c for e,c in out.items() if c}

def power(a,n,p):
    out=constant(1,p)
    for _ in range(n): out=product(out,a,p)
    return out

def derivative(a,i,p,cap=False):
    out={}
    for e,c in a.items():
        if e[i]:
            f=list(e)
            f[i]-=1
            f=tuple(f)
            if not cap or max(f)<=2:
                value=c*e[i]%p
                if value: out[f]=value
    return out

def matmul(a,b,p,cap=False):
    out=[[{} for _ in b[0]] for _ in a]
    for i in range(len(a)):
        for k in range(len(b)):
            if not a[i][k]: continue
            for j in range(len(b[0])):
                if b[k][j]: out[i][j]=add(out[i][j],product(a[i][k],b[k][j],p,cap),p)
    return out

def identity(n,p):
    return [[constant(int(i==j),p) for j in range(n)] for i in range(n)]

def matderivative(a,i,p,cap=True):
    return [[derivative(v,i,p,cap=cap) for v in row] for row in a]

def adjugate3(d,p):
    # adj(D)_ij = (-1)^(i+j) det D[omit row j, omit col i].
    out=[[{} for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            rr=[a for a in range(3) if a!=j]
            cc=[a for a in range(3) if a!=i]
            co=add(product(d[rr[0]][cc[0]],d[rr[1]][cc[1]],p),
                   product(d[rr[0]][cc[1]],d[rr[1]][cc[0]],p),p,-1)
            out[i][j]=scalar(co,(-1)**(i+j),p)
    return out

def pair_data(pair,r,s,p):
    assert pow(r,6,p)==p-1 and pow(s,6,p)==p-1 and r!=s
    x,y=variable(2*pair),variable(2*pair+1)
    f=add(x,scalar(y,r,p),p,-1)
    g=add(x,scalar(y,s,p),p,-1)
    q=product(f,g,p)
    # Polynomial division in x, with homogeneous binary coefficients.
    # q=x^2-(r+s)xy+rs*y^2, H=sum_j h_j*x^(4-j)*y^j.
    h=[1]
    for j in range(1,5):
        h.append(((r+s)*h[j-1]-(r*s*h[j-2] if j>=2 else 0))%p)
    rest={}
    for j,c in enumerate(h):
        e=[0]*6
        e[2*pair],e[2*pair+1]=4-j,j
        if c: rest[tuple(e)]=c
    target=add(power(x,6,p),power(y,6,p),p)
    assert product(q,rest,p)==target
    return f,g,q,rest,target

def trace_coefficient(u,v,p,cap=True):
    du=[matderivative(u,i,p,cap) for i in range(6)]
    dv=[matderivative(v,i,p,cap) for i in range(6)]
    traces=[]
    sizes=[]
    for parity in [0,1]:
        acc=identity(6,p)
        chain=[]
        for i in range(6):
            use_u=(i+parity)%2==0
            acc=matmul(acc,du[i] if use_u else dv[i],p,cap=cap)
            chain.append(sum(len(x) for row in acc for x in row))
        traces.append(sum(acc[i][i].get(TARGET,0) for i in range(6))%p)
        sizes.append(chain)
    return (traces[0]-traces[1])%p,traces,sizes

def run_case(p,imag,zeta,kind):
    assert imag*imag%p==p-1
    assert (zeta*zeta-zeta+1)%p==0 and pow(zeta,3,p)==p-1
    omega=zeta*zeta%p
    roots=[(imag,imag*omega%p)]*3
    if kind=='negative_first_pair': roots[0]=(imag,(-imag)%p)
    if kind=='negative_all_pairs': roots=[(imag,(-imag)%p)]*3
    data=[pair_data(j,r,s,p) for j,(r,s) in enumerate(roots)]
    q,aa=data[0][2],data[0][3]
    a,b=data[1][0],data[1][1]
    c,d=data[2][0],data[2][1]
    D=[[a,c,{}],[{},b,d],[data[2][3],{},data[1][3]]]
    adj=adjugate3(D,p)
    f={}
    for item in data: f=add(f,item[4],p)
    determinant=add(product(product(a,b,p),data[1][3],p),
                    product(product(c,d,p),data[2][3],p),p)
    assert add(product(q,aa,p),determinant,p)==f
    assert matmul(D,adj,p)==[[determinant if i==j else {} for j in range(3)] for i in range(3)]
    assert matmul(adj,D,p)==[[determinant if i==j else {} for j in range(3)] for i in range(3)]
    u=[[{} for _ in range(6)] for _ in range(6)]
    v=[[{} for _ in range(6)] for _ in range(6)]
    for i in range(3):
        for j in range(3):
            u[i][j]=D[i][j]
            u[i+3][j+3]=adj[i][j]
            v[i][j]=adj[i][j]
            v[i+3][j+3]=D[i][j]
            if i==j:
                u[i][j+3]=scalar(q,-1,p)
                u[i+3][j]=aa
                v[i][j+3]=q
                v[i+3][j]=scalar(aa,-1,p)
    expected=[[f if i==j else {} for j in range(6)] for i in range(6)]
    assert matmul(u,v,p)==expected and matmul(v,u,p)==expected
    coeff,traces,sizes=trace_coefficient(u,v,p)
    assert (coeff!=0)==(kind=='positive')
    full_coeff,full_traces,_=trace_coefficient(u,v,p,cap=False)
    assert full_coeff==coeff and full_traces==traces
    # Independent cycle-combinatorics control: I2(R)=(ab,ad,cd) has the
    # three components (a,c),(a,d),(b,d), times the two roots of q.
    plane_roots=[(r0,r1,r2) for r0 in roots[0]
                 for r1,r2 in [(roots[1][0],roots[2][0]),
                               (roots[1][0],roots[2][1]),
                               (roots[1][1],roots[2][1])]]
    weights=[pow(r0*r1*r2,3,p) for r0,r1,r2 in plane_roots]
    cycle_weight=sum(weights)%p
    assert coeff==216*cycle_weight%p
    assert (cycle_weight!=0)==(kind=='positive')
    return {'case':kind,'p':p,'i':imag,'zeta6':zeta,'omega':omega,
            'roots_by_pair':roots,'UV_and_VU_equal_F_identity':True,
            'untruncated_trace_crosscheck':True,
            'coefficient_equals_216_times_sum_plane_weights':True,
            'first_trace_coefficient':traces[0],'second_trace_coefficient':traces[1],
            'difference_coefficient':coeff,'coefficient_divided_by_i':coeff*pow(imag,-1,p)%p,
            'six_plane_period_weights':weights,'sum_plane_weights':cycle_weight,
            'ratio_to_plane_weight':coeff*pow(cycle_weight,-1,p)%p if cycle_weight else None,
            'truncated_matrix_total_monomial_counts_by_step':sizes}

if __name__=='__main__':
    cases=[]
    for p,imag,zeta in [(97,22,36),(193,81,85)]:
        for kind in ['positive','negative_first_pair','negative_all_pairs']:
            cases.append(run_case(p,imag,zeta,kind))
    print(json.dumps({'status':'PASS','parameter_k':0,
                      'target_monomial_exponents':TARGET,'controls':cases,
                      'scope':'Exact finite-field identities and coefficients; these controls do not construct an X10 surface.'},
                     indent=2,sort_keys=True))
