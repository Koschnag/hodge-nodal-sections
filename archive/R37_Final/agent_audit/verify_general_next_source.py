#!/usr/bin/env python3
"""Read-only exact audit of next_general_system.json. No solver or file mutation.
The output certificate describes preparation correctness, never an admissible point.
"""
from pathlib import Path
from itertools import combinations,permutations
import ast,sys,json,hashlib,math
import sympy as s
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
ROOT=Path(__file__).parent;BASE=ROOT.parent
source=BASE/'next_general_system.json';source_bytes=source.read_bytes();data=json.loads(source_bytes)
R,ell,b2,d2,b3,d3,b4,d4=ring('ell,b2,d2,b3,d3,b4,d4',QQ)
names=dict(zip(['ell','b2','d2','b3','d3','b4','d4'],R.gens));sys.setrecursionlimit(30000)
def parse(text):
 def walk(n):
  if isinstance(n,ast.Constant) and isinstance(n.value,int):return R.ground_new(QQ(n.value))
  if isinstance(n,ast.Name):return names[n.id]
  if isinstance(n,ast.UnaryOp):
   v=walk(n.operand)
   if isinstance(n.op,ast.USub):return -v
   if isinstance(n.op,ast.UAdd):return v
  if isinstance(n,ast.BinOp):
   x=walk(n.left)
   if isinstance(n.op,ast.Pow):
    assert isinstance(n.right,ast.Constant)and isinstance(n.right.value,int)and n.right.value>=0
    return x**n.right.value
   y=walk(n.right)
   if isinstance(n.op,ast.Add):return x+y
   if isinstance(n.op,ast.Sub):return x-y
   if isinstance(n.op,ast.Mult):return x*y
   if isinstance(n.op,ast.Div):
    assert len(y)==1 and (0,)*7 in y
    return x/y[(0,)*7]
  raise ValueError('unsupported polynomial syntax')
 return walk(ast.parse(text,mode='eval').body)
O=R.zero;I=R.one
abc=[[O,I,O],[I,-ell-I,ell],[I,b2,d2],[I,b3,d3],[I,b4,d4]]
def conv(a,b):
 out=[R.zero for _ in range(len(a)+len(b)-1)]
 for i,u in enumerate(a):
  for j,v in enumerate(b):out[i+j]+=u*v
 return out
def powpoly(f,n):
 out=[I]
 for _ in range(n):out=conv(out,f)
 return out
columns=[powpoly(f,5)for f in abc];M=[[columns[i][j]for i in range(5)]for j in range(11)]
P=[I]
for f in abc:P=conv(P,f)
def det(A):
 n=len(A);out=0
 for perm in permutations(range(n)):
  sign=(-1)**sum(perm[i]>perm[j]for i in range(n)for j in range(i+1,n))
  value=sign
  for i in range(n):value*=A[i][perm[i]]
  out+=value
 return out
def adj3(A):
 aa,bb,cc=A[0];dd,ee,ff=A[1];gg,hh,ii=A[2]
 return [[ee*ii-ff*hh,cc*hh-bb*ii,bb*ff-cc*ee],
         [ff*gg-dd*ii,aa*ii-cc*gg,cc*dd-aa*ff],
         [dd*hh-ee*gg,bb*gg-aa*hh,aa*ee-bb*dd]]
def matvec(A,v):return [sum((u*w for u,w in zip(row,v)),R.zero)for row in A]
assert data['variables']==list(names)
allowed=[j for j in range(11)if j!=5];rows=data['pivot_rows']
assert rows==[0,1,2]
assert data['pivot_columns']==[1,2,3]
patches=list(map(list,combinations(allowed,3)))
assert data['all_120_pivot_row_choices']==patches and len(patches)==120
J=[[M[j][i]for i in [1,2,3]]for j in rows];delta=det(J);adj=adj3(J)
assert delta and parse(data['delta'])==delta
u=matvec(adj,[M[j][4]for j in rows]);v=matvec(adj,[P[j]for j in rows])
C=[row[1:4]for row in M]
power=[delta*M[j][4]-matvec(C,u)[j]for j in range(11)]
product=[delta*P[j]-matvec(C,v)[j]for j in range(11)]
assert all(power[j]==product[j]==0 for j in rows)
remaining=[j for j in allowed if j not in rows]
assert data['remaining_rows']==remaining and len(remaining)==7
assert list(map(parse,data['seven_power_equations']))==[power[j]for j in remaining]
assert list(map(parse,data['seven_product_equations']))==[product[j]for j in remaining]
relation=[-power[5],-u[0],-u[1],-u[2],delta]
weights=[product[5],v[0],v[1],v[2],O]
assert list(map(parse,data['pure_relation_coefficients']))==relation
assert list(map(parse,data['particular_product_coefficients_numerators']))==weights
assert parse(data['particular_product_coefficients_denominator'])==delta
rr=matvec(M,relation);ww=matvec(M,weights)
for j in range(11):
 assert rr[j]==(power[j]if j!=5 else O)
 assert delta*P[j]-ww[j]==(product[j]if j!=5 else O)
# Discriminants, homogeneous resultants, and every new R37 invariant.
discs=[bb*bb-4*aa*cc for aa,bb,cc in abc]
assert list(map(parse,data['discriminants']))==discs
pair=lambda i,j:abc[i][1]*abc[j][1]-2*(abc[i][0]*abc[j][2]+abc[j][0]*abc[i][2])
res={}
for i,j in combinations(range(5),2):
 aa,bb,cc=abc[i];dd,ee,ff=abc[j]
 rr=det([[aa,bb,cc,O],[O,aa,bb,cc],[dd,ee,ff,O],[O,dd,ee,ff]])
 assert 4*rr==pair(i,j)**2-discs[i]*discs[j]
 res[f'{i}{j}']=rr
assert {k:parse(vv)for k,vv in data['homogeneous_resultants'].items()}==res
invariants={}
for i in range(5):
 for j,k in combinations([q for q in range(5)if q!=i],2):
  inv=pair(i,j)**2*discs[k]-pair(i,k)**2*discs[j]
  assert inv
  invariants[f'{i};{j}{k}']=inv
assert len(invariants)==30
assert {k:parse(vv)for k,vv in data['r37_involution_invariants'].items()}==invariants
assert list(map(parse,data['nonzero_factors']))==relation+discs+list(res.values())+list(invariants.values())
assert len(data['nonzero_factors'])==50
# Ambient witness only: proves all 120 minor polynomials are nonzero.
values=[2,3,5,7,11,13,17]
def ev(poly):return sum(co*math.prod(v**e for v,e in zip(values,mon))for mon,co in poly.items())
Cnum=[[ev(vv)for vv in row]for row in C]
nonzero=[det([Cnum[j]for j in rowset])!=0 for rowset in patches]
assert all(nonzero)
assert source.read_bytes()==source_bytes
out={'status':'PASS: read-only reconstruction audit; system remains PREPARED ONLY',
 'source_sha256':hashlib.sha256(source_bytes).hexdigest(),
 'generator_sha256':hashlib.sha256((BASE/'prepare_general_next_test.py').read_bytes()).hexdigest(),
 'parameters':7,'row_patches':120,'equations':14,'open_factor_entries':50,
 'open_factor_counts':{'full_relation_including_pivot':5,'discriminants':5,'resultants':10,'R37_invariants':30},
 'ambient_minor_witness':dict(zip(names,values)),
 'ambient_witness_caution':'Only proves that all 120 minor polynomials are nonzero polynomials; not a solution of the power/product equations and not an admissible point.',
 'no_input_mutation':True,'no_saturation_or_solution_computed':True}
(ROOT/'general_next_source_verification.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: 14 stored equations and both reconstructions match independent exact convolution.')
print('PASS: all 50 open-factor entries, including 30 invariants, match their definitions.')
print('PASS: all 120 row-minor polynomials nonzero at the recorded ambient witness.')
print('PREPARED ONLY: no saturation, target-locus emptiness decision, or admissible point.')
