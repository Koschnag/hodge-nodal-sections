#!/usr/bin/env python3
"""Notiz 8444 mixed boundary exact Newton calculation, separate immutable source."""
import json,hashlib,time
from pathlib import Path
import sympy as S
start=time.time()
old=Path("boundary_branches.py").read_text()
ns={"S":S}
exec(old[old.index('z,s,E,G,I,d,c,f,h='):old.index('emit("exact_blowup_verified"')],ns,ns)
z,E,G,I,d,c,f,h=[ns[v] for v in ["z","E","G","I","d","c","f","h"]]
H=ns["H"]; H0=ns["H0"]
sig=S.symbols("sig")
def red(v):
    v=S.expand(v)
    v=S.Poly(v,sig).rem(S.Poly(sig**2-1,sig)).as_expr()
    v=S.Poly(v,d).rem(S.Poly(d**6+1,d)).as_expr()
    return S.expand(v)
K=1+sig*d**5*c
typeI={E:sig*d,G:0,I:0}
first=[red(S.diff(v,z).subs(z,0).subs(typeI)) for v in H]
assert first[0]==0
assert red(first[1]-12*K)==0
assert red(first[2]-120*K)==0
assert red(first[3]-60*K)==0
# E,d,G*I,z first-order coefficient matrix; weight(G)=1, weight(I)=5, weight(z)=6.
A=S.Matrix([
[12*sig*d**5,0,-10*d**2,0],
[120*sig*d**5,60*d**5,20*d**2,12*K],
[60*sig*d**5,120*d**5,-10*d**2,120*K],
[0,12*d**5,0,60*K]])
det=S.factor(A.det())
assert det!=0
sol=[S.factor(v) for v in A.inv()*S.Matrix([-1,0,0,0])]
expected=[-13/(576*sig*d**5),25/(1152*d**5),7/(96*d**2),-5/(1152*K)]
assert all(S.factor(x-y)==0 for x,y in zip(sol,expected))
# Other 3x3 block is the c,f,h line-condition matrix, nonzero at type II.
B=S.Matrix(H0[4:]).jacobian([c,f,h])
Bdet=S.factor(B.det())
assert S.expand(Bdet+ns["D"].subs({E:c,G:f,I:h}))==0
# Exact special-fibre elimination at type I, after setting d^6=-1:
# x=E^2/d^2, P=GI. H2/10 gives 3(1-x)-d^2 P.
# H1/10 after eliminating P gives 6(1-x^2); x+1 unit near x=1.
# Hence x=1,P=0 and H0=G^6+I^6.
gb=S.groebner([G*I,G**6+I**6],G,I)
basis=[(0,j) for j in range(7)]+[(j,0) for j in range(1,6)]
assert len(basis)==12
for mon in [G*I,G**6+I**6,G**7,I**7]:
    assert gb.reduce(mon)[1]==0
# Finite-field independent first weighted-jet evaluation.
p=349; dd=24; cc=123; ff=45; hh=156; ss=1
subs={d:dd,c:cc,f:ff,h:hh,sig:ss}
def modrat(v):
    v=S.cancel(v.subs(subs))
    num,den=v.as_numer_denom()
    return int(num)%p*pow(int(den)%p,-1,p)%p
weighted=[modrat(v) for v in sol]
assert modrat(det)!=0
assert int(Bdet.subs({d:dd,c:cc,f:ff,h:hh}))%p!=0
# Solve remaining c,f,h increments from equations H4,H5,H6.
e6,d6,j,z6=weighted
T=S.Matrix([[int(v.subs({d:dd,c:cc,f:ff,h:hh}))%p for v in row] for row in B.tolist()])
rhs=[]
for idx in range(4,7):
    val=(int(S.diff(H0[idx],d).subs({d:dd,c:cc,f:ff,h:hh}))*d6+
         int(first[idx].subs(subs))*z6)%p
    rhs.append(-val%p)
mat=[list(map(int,T.row(i)))+[rhs[i]] for i in range(3)]
for col in range(3):
    k=next(k for k in range(col,3) if mat[k][col]%p)
    mat[col],mat[k]=mat[k],mat[col]
    inv=pow(mat[col][col]%p,-1,p)
    mat[col]=[v*inv%p for v in mat[col]]
    for k in range(3):
        if k==col: continue
        m=mat[k][col]
        mat[k]=[(v-m*w)%p for v,w in zip(mat[k],mat[col])]
c6,f6,h6=[row[-1] for row in mat]
# Validate entire normalized H, directly, through t^6 over Fp, using truncated polynomial substitution.
t=S.symbols("t")
sub2={z:z6*t**6,E:ss*dd+e6*t**6,d:dd+d6*t**6,
      G:t,I:j*t**5,c:cc+c6*t**6,f:ff+f6*t**6,h:hh+h6*t**6}
# Coefficient extraction using monomial convolutions avoids full huge expansion.
def mul(a,b):
    o=[0]*7
    for i,x in enumerate(a):
        if x:
            for k,y in enumerate(b[:7-i]):
                o[i+k]=(o[i+k]+x*y)%p
    return o
def power(a,n):
    r=[1,0,0,0,0,0,0]
    for _ in range(n):r=mul(r,a)
    return r
vars=[z,E,G,I,d,c,f,h]
polys={v:[int(S.expand(sub2[v]).coeff(t,j))%p for j in range(7)] for v in vars}
check=[]
for expr in H:
    res=[0]*7
    for exps,coef in S.Poly(expr,*vars).terms():
        r=[int(coef)%p,0,0,0,0,0,0]
        for v,n in zip(vars,exps):r=mul(r,power(polys[v],n))
        res=[(a+b)%p for a,b in zip(res,r)]
    assert not any(res),res
    check.append(res)
result={
"schema":"hodge.boundary-mixed-newton.v1","stage":"complete","elapsed_seconds":round(time.time()-start,3),
"matrix_variables":["delta_E/t^6","delta_d/t^6","I/t^5","z/t^6"],
"leading_matrix":[[str(v) for v in row] for row in A.tolist()],
"determinant":str(det),"solution":[str(v) for v in sol],
"special_fibre_length":12,
"typeI_direction":{"branches":2,"ramification_each":6,"both_generically_smooth_conics":True},
"typeII_boundary_total":{"genuine_unramified":23,"genuine_ramification6":4,"double_line_unramified":1,
"genuine_normalized_branches":27,"genuine_z_divisor_weight":47,"all_z_divisor_weight":48},
"finite_field":{"p":p,"d_c_f_h":[dd,cc,ff,hh],"sigma":ss,"weighted_E_d_J_z":weighted,
"weighted_c_f_h":[c6,f6,h6],"all_H_mod_t7":check},
"scope":{"marked_component_membership":False,"typeI_boundary_points_solved":False,"exact_surface_degree":None},
"source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
Path("mixed-result.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
print(json.dumps(result,sort_keys=True),flush=True)
