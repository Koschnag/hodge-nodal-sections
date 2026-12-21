#!/usr/bin/env python3
"""C6-equivariant cubic strength-three system for the Dwork sextic.
Author/provenance: AI-assisted calculation, 2026-12-06.
No dependencies. No file writes at runtime. Exact coefficient tensors live in
Z[z]/(z^2-z+1); modular checks use p=97, z=36. F97 is chosen because
both -1 and 6 have square roots, so the Fermat control needs no extension.

Usage:
  python3 THIS_FILE                       # deterministic certificate report
  python3 THIS_FILE --json                # ALL exact equations as JSON stdout
  python3 THIS_FILE --json --k 10         # same with k metadata

Equation convention: B^2-A^2+C1*C5+C2*C4-sum(x_i^6)+k*prod(x_i)=0.
T sends x_i to x_(i+1) (indices modulo 6). V_j has eigenvalue z^j.
The basis starts with U_j=sum_i z^(-j*i)*x_i^3 whenever defined.
An exact coefficient [a,b] means a+b*z. No floating point arithmetic.

The report verifies a restricted k!=0 obstruction only for C1=U1,C2=U2
and A,B in pure cubes plus squarefree cubics. It is not a nonexistence
claim for the full system. No X10 surface or nonzero projection is claimed.
Source for period certification: R. Villaflor Loyola, arXiv:1812.03964v5,
Theorems 1.1--1.2, pp.1--2, and Theorem 2.1, p.4.
"""
import argparse
import itertools
import json
from collections import Counter

ZERO=(0,0)
ONE=(1,0)
ZPOW=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def mul(a,b):
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1])
def scale(a,n): return (a[0]*n,a[1]*n)
def residue(a,p=97,z=36): return (a[0]+a[1]*z)%p
def exponents(d,n=6):
    if n==1:
        yield (d,)
        return
    for a in range(d+1):
        for b in exponents(d-a,n-1): yield (a,)+b
def rotate(e): return e[-1:]+e[:-1]
def orbit(e):
    ans=[e]
    f=rotate(e)
    while f!=e:
        ans.append(f)
        f=rotate(f)
    return ans
def orbits(d):
    unseen=set(exponents(d))
    ans=[]
    pure=(d,0,0,0,0,0)
    while unseen:
        e=pure if pure in unseen else min(unseen)
        o=orbit(e)
        ans.append(o)
        unseen.difference_update(o)
    return ans
def put(poly,m,c):
    c=add(poly.get(m,ZERO),c)
    if c!=ZERO: poly[m]=c
    elif m in poly: del poly[m]
def product(a,b):
    ans={}
    for e,c in a.items():
        for f,d in b.items():
            put(ans,tuple(x+y for x,y in zip(e,f)),mul(c,d))
    return ans
def evaluate(poly,r):
    ans=ZERO
    for e,c in poly.items():
        ans=add(ans,mul(c,ZPOW[(r*sum(i*a for i,a in enumerate(e)))%6]))
    return ans

O3=orbits(3)
O6=orbits(6)
ROWS=[o[0] for o in O6]
ROW_INDEX={e:i for i,e in enumerate(ROWS)}
BASIS={j:[{e:ZPOW[(-j*r)%6] for r,e in enumerate(o)}
          for o in O3 if j*len(o)%6==0] for j in range(6)}
GROUPS=(('A',0),('B',3),('C1',1),('C5',5),('C2',2),('C4',4))
NAMES=[]
INDEX={}
POLYS=[]
for label,j in GROUPS:
    INDEX[label]=list(range(len(NAMES),len(NAMES)+len(BASIS[j])))
    for n,b in enumerate(BASIS[j]):
        NAMES.append(label+str(n))
        POLYS.append(b)
N=len(NAMES)

# TENSOR[row][(i,j)] is the exact coefficient of variable_i*variable_j.
TENSOR=[{} for e in ROWS]
def insert_pair(i,j,sign):
    pr=product(POLYS[i],POLYS[j])
    # Every product used here is invariant: confirm all orbit coefficients.
    for row,o in enumerate(O6):
        c=pr.get(o[0],ZERO)
        assert all(pr.get(e,ZERO)==c for e in o)
        if c!=ZERO: put(TENSOR[row],(i,j),scale(c,sign))
for label,sign in [('A',-1),('B',1)]:
    for a,i in enumerate(INDEX[label]):
        for j in INDEX[label][a:]: insert_pair(i,j,sign*(1 if i==j else 2))
for left,right in [('C1','C5'),('C2','C4')]:
    for i in INDEX[left]:
        for j in INDEX[right]: insert_pair(i,j,1)
FERMAT=[ONE if any(e[i]==6 for i in range(6)) else ZERO for e in ROWS]
MROW=ROW_INDEX[(1,1,1,1,1,1)]

# Six branch equations for k=10: eval A at r=0,2,4, eval B at r=1,3,5.
EVAL_LABELS=[('A',0),('A',2),('A',4),('B',1),('B',3),('B',5)]
EVAL=[]
for label,r in EVAL_LABELS:
    row=[ZERO]*N
    for i in INDEX[label]: row[i]=evaluate(POLYS[i],r)
    EVAL.append(row)
# Evaluation of invariant sextics given their orbit coefficients.
W=[[sum((residue(evaluate({e:ONE},r)) for e in o),0)%97 for o in O6]
   for r in [0,2,4,1,3,5]]

def rref(matrix,p=97):
    a=[[x%p for x in row] for row in matrix]
    pivots=[]
    rr=0
    for col in range(len(a[0]) if a else 0):
        k=next((k for k in range(rr,len(a)) if a[k][col]),None)
        if k is None: continue
        a[rr],a[k]=a[k],a[rr]
        inv=pow(a[rr][col],-1,p)
        a[rr]=[x*inv%p for x in a[rr]]
        for k in range(len(a)):
            if k!=rr and a[k][col]:
                c=a[k][col]
                a[k]=[(x-c*y)%p for x,y in zip(a[k],a[rr])]
        pivots.append(col)
        rr+=1
        if rr==len(a): break
    return a,pivots

def rank(matrix,p=97): return len(rref(matrix,p)[1])
def det(matrix,p=97):
    a=[[x%p for x in row] for row in matrix]
    value=1
    for col in range(len(a)):
        k=next((k for k in range(col,len(a)) if a[k][col]),None)
        if k is None: return 0
        if k!=col:
            a[col],a[k]=a[k],a[col]
            value=-value
        v=a[col][col]
        value=value*v%p
        inv=pow(v,-1,p)
        for k in range(col+1,len(a)):
            q=a[k][col]*inv%p
            for j in range(col,len(a)):
                a[k][j]=(a[k][j]-q*a[col][j])%p
    return value%p

def residual(values,k,p=97,z=36):
    ans=[]
    for r,terms in enumerate(TENSOR):
        v=-residue(FERMAT[r],p,z)+(k if r==MROW else 0)
        v+=sum(residue(c,p,z)*values[i]*values[j] for (i,j),c in terms.items())
        ans.append(v%p)
    return ans

def linear_matrix(c1,c2):
    """EXACT 80x18 matrix for C1*V5 + C2*V4; inputs are Eisenstein pairs."""
    ans=[[ZERO for _ in range(18)] for _ in ROWS]
    for cvec,left,right,offset in [(c1,'C1','C5',0),(c2,'C2','C4',9)]:
        for a,i in enumerate(INDEX[left]):
            for b,j in enumerate(INDEX[right]):
                pr=product(POLYS[i],POLYS[j])
                for r,e in enumerate(ROWS):
                    ans[r][offset+b]=add(ans[r][offset+b],mul(cvec[a],pr.get(e,ZERO)))
    return ans

def branches():
    # A(v0)=2 and B(v3)=4 normalize independent global signs of A and B.
    for s2,s4,s1,s5 in itertools.product([-1,1],repeat=4):
        yield [2,2*s2,2*s4,4*s1,4,4*s5]

def particular(rhs):
    a,piv=rref([[residue(x) for x in row]+[b] for row,b in zip(EVAL,rhs)])
    assert len(piv)==6 and all(c<N for c in piv)
    x=[0]*N
    for row,col in zip(a,piv): x[col]=row[-1]
    return x

def exact_reconstruction_check(values,k):
    """Independently assemble the full polynomials, including all 462 terms."""
    forms={}
    for label,j in GROUPS:
        form={}
        for i in INDEX[label]:
            for e,c in POLYS[i].items(): put(form,e,scale(c,values[i]))
        forms[label]=form
    full={}
    for left,right,sgn in [('B','B',1),('A','A',-1),('C1','C5',1),('C2','C4',1)]:
        for e,c in product(forms[left],forms[right]).items(): put(full,e,scale(c,sgn))
    for i in range(6): put(full,tuple(6 if j==i else 0 for j in range(6)),(-1,0))
    put(full,(1,1,1,1,1,1),(k,0))
    for row,o in enumerate(O6):
        value=neg(FERMAT[row])
        if row==MROW: value=add(value,(k,0))
        for (i,j),c in TENSOR[row].items(): value=add(value,scale(c,values[i]*values[j]))
        assert all(full.get(e,ZERO)==value for e in o)


def checks():
    p=97
    for n in range(3):
        exact_reconstruction_check([((i+1)**(n+1))%11-5 for i in range(N)],10)
    assert pow(36,6,p)==1 and pow(36,3,p)==p-1 and (36*36-36+1)%p==0
    assert (pow(10,6,p)-pow(6,6,p))%p!=0
    assert [len(BASIS[j]) for j in range(6)]==[10,9,9,10,9,9]
    assert len(ROWS)==80 and N==56
    assert rank([[residue(c) for c in row] for row in EVAL])==6
    assert rank(W)==6
    # Verify the evaluation of every coefficient equation as a polynomial,
    # not merely at sample values. All six C-products evaluate to zero.
    for rr,(label,r) in enumerate(EVAL_LABELS):
        expected={}
        sign=-1 if label=='A' else 1
        indices=INDEX[label]
        ev=[residue(evaluate(POLYS[i],r)) for i in range(N)]
        for aa,i in enumerate(indices):
            for j in indices[aa:]:
                expected[(i,j)]=sign*(1 if i==j else 2)*ev[i]*ev[j]%p
        actual={}
        for row,tensor in enumerate(TENSOR):
            for ij,c in tensor.items():
                actual[ij]=(actual.get(ij,0)+W[rr][row]*residue(c))%p
        assert {k:v for k,v in actual.items() if v}=={k:v for k,v in expected.items() if v}
        assert sum(W[rr][i]*residue(FERMAT[i]) for i in range(80))%p==6
        assert W[rr][MROW]==(1 if r%2==0 else p-1)
    for rhs in branches():
        vals=particular(rhs)
        res=residual(vals,10)
        assert all(sum(a*b for a,b in zip(row,res))%p==0 for row in W)
    c=[ONE]+[ZERO]*8
    lexact=linear_matrix(c,c)
    lm=[[residue(x) for x in row] for row in lexact]
    assert rank(lm)==18
    rows=rref([list(x) for x in zip(*lm)])[1]
    minor=det([lm[r] for r in rows])
    assert minor!=0
    # Positivity here means a genuine nonzero target period control, NOT
    # positivity as a real polynomial: sum x_i^6 has a complex decomposition.
    sqrt6=43
    imag=22
    assert sqrt6*sqrt6%p==6 and imag*imag%p==p-1
    values=[0]*N
    for label,v in [('A',imag*pow(sqrt6,-1,p)),('B',pow(sqrt6,-1,p)),
                    ('C1',1),('C5',pow(3,-1,p)),('C2',1),('C4',pow(3,-1,p))]:
        values[INDEX[label][0]]=v%p
    assert residual(values,0)==[0]*80
    r10=residual(values,10)
    assert [(i,v) for i,v in enumerate(r10) if v]==[(MROW,10)]
    pure=[(0,)*i+(3,)+(0,)*(5-i) for i in range(6)]
    forms=[]
    for label in ['A','B','C1','C5','C2','C4']:
        ix=INDEX[label][0]
        forms.append([values[ix]*residue(POLYS[ix].get(e,ZERO))%p for e in pure])
    assert rank(forms)==6
    # Fourier identity over Q(z), with no square-root extension:
    # sum x_i^6 = (U0^2+U3^2)/6 + U1*U5/3 + U2*U4/3.
    exact={}
    for j,k,c0 in [(0,0,1),(3,3,1),(1,5,2),(2,4,2)]:
        for e,cx in product(BASIS[j][0],BASIS[k][0]).items(): put(exact,e,scale(cx,c0))
    target={tuple(6 if i==j else 0 for i in range(6)):(6,0) for j in range(6)}
    assert exact==target
    # Restricted nonlinear obstruction. A,B exclude every x_i^2*x_j.
    sf=lambda poly: all(max(e)==1 for e in poly)
    allowed={label:[i for i in INDEX[label] if i==INDEX[label][0] or sf(POLYS[i])]
             for label in ['A','B']}
    assert [len(allowed[x]) for x in ['A','B']]==[5,5]
    # Pure Fourier modes U0,U3 stay independent modulo U1,U2.
    fourier4=[[residue(BASIS[j][0].get(e,ZERO)) for e in pure] for j in [1,2,0,3]]
    assert rank(fourier4)==4
    # U1*C5 and U2*C4 cannot contain M: a pure cube occurs in each monomial.
    assert all(x==ZERO for x in lexact[MROW])
    # In the restricted A,B products, degree mod 3 zero comes only from
    # pure*pure. Degree equal to a squarefree cubic comes only from
    # pure*squarefree. Verify this combinatorial separation exhaustively.
    sfexp=[e for e in exponents(3) if max(e)==1]
    zero=(0,)*6
    for e in sfexp:
        for f in sfexp:
            grade=tuple((a+b)%3 for a,b in zip(e,f))
            assert grade!=zero and grade not in sfexp
    return {
      'status':'PASS: exact generator and controls; no X10 solution claimed',
      'coefficient_ring':'Z[z]/(z^2-z+1), embeds in Q(zeta6)',
      'check_field':{'p':97,'zeta6':36,'sqrt6':43,'sqrt_minus1':22},
      'smooth_X10_mod97_discriminant_residue':(pow(10,6,p)-pow(6,6,p))%p,
      'cubic_orbits':dict(sorted(Counter(map(len,O3)).items())),
      'sextic_orbits':dict(sorted(Counter(map(len,O6)).items())),
      'eigenspace_dimensions':[len(BASIS[j]) for j in range(6)],
      'variables':N,'quadratic_coefficient_equations':len(ROWS),
      'nonzero_quadratic_tensor_entries':sum(map(len,TENSOR)),
      'exact_full_462_monomial_reconstruction_tests':3,
      'six_evaluations_rank':6,'invariant_sextic_evaluation_rank':6,
      'normalized_sign_branches':list(branches()),
      'branch_unknowns_after_linear_constraints':50,
      'remaining_equation_space_dimension':74,
      'L_U1_U2_shape':[80,18],'L_U1_U2_rank_mod97':18,
      'L_nonzero_minor_rows_zero_based':rows,'L_minor_det_mod97':minor,
      'linear_elimination_chart_counts':{'remaining_variables':32,'compatibility_equations':56},
      'Fermat_exact_Fourier_identity':True,'Fermat_F97_all_80_equations':True,
      'Fermat_cubic_span_rank':6,'Fermat_ideal':'(x0^3,...,x5^3)',
      'Fermat_target':'M^2=x0^2*...*x5^2 survives as the standard socle monomial',
      'Fermat_values_at_k10_nonzero_residuals':[[MROW,10]],
      'restricted_X10_candidate':{
        'fixed_C1_C2':['U1','U2'],'A_B_allowed_dimensions':[5,5],
        'pure_coefficients':['a^2=-1/6','b^2=1/6'],
        'mixed_grade_constraints':'a*a_S=0 and b*b_S=0 for each squarefree cubic x_S',
        'consequence':'all squarefree coefficients vanish, then k=0',
        'status':'NO SOLUTION for k=10 in this restricted subansatz over characteristic zero'},
      'limitations':[
        'Finite-field rank certificates prove the stated exact matrix ranks but do not produce a characteristic-zero X10 solution.',
        'The full 56-variable system retains x_i^2*x_j and has not been solved.',
        'The 56 compatibility equations live on a chosen nonzero 18x18 minor chart; they are not asserted independent.',
        'The residual-pair symmetry does not establish a nonzero diagonal projection.'
      ]}

def export(k):
    # Export canonical orbit coefficients, enough to reconstruct all 462
    # monomial equations: coefficients on each invariant orbit are equal.
    data={'coefficient_ring':'Z[z]/(z^2-z+1)','parameter_k':k,
          'variables':NAMES,'row_monomials':ROWS,'sextic_orbits':O6,
          'basis':[[[list(e),list(c)] for e,c in sorted(poly.items())] for poly in POLYS],
          'equations':[{'quadratic_terms':[[i,j,list(c)] for (i,j),c in sorted(t.items())],
                        'constant':list(neg(FERMAT[r])),'k_coefficient':1 if r==MROW else 0}
                       for r,t in enumerate(TENSOR)],
          'evaluation_rows':EVAL,'evaluation_row_labels':EVAL_LABELS,
          'evaluation_branches_apply_at_k':10,
          'normalized_sign_branches':list(branches()),
          'linear_matrix_tensor':[]}
    for r,t in enumerate(TENSOR):
        for (i,j),c in sorted(t.items()):
            if i in INDEX['C1'] and j in INDEX['C5']:
                data['linear_matrix_tensor'].append([r,INDEX['C5'].index(j),i,list(c)])
            if i in INDEX['C2'] and j in INDEX['C4']:
                data['linear_matrix_tensor'].append([r,9+INDEX['C4'].index(j),i,list(c)])
    return data

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json',action='store_true',help='emit the complete exact polynomial system')
    parser.add_argument('--k',type=int,default=10)
    args=parser.parse_args()
    report=checks()
    print(json.dumps(export(args.k) if args.json else report,indent=2,sort_keys=True))
