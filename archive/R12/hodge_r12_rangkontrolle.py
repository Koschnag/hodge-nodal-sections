"""Independent exact rank check over F_13 of the Fourier orbit at the Fermat point.
No reliance on SymPy or on the support enumeration in hodge_r12_pruefung.py.
The normalized determinant is a product of two Vandermonde polynomials.
"""
from itertools import permutations, combinations, product
from collections import Counter
p=13
zeta=4
assert pow(zeta,6,p)==1 and pow(zeta,3,p)!=1 and pow(zeta,2,p)!=1
exps=sorted(set(permutations((0,0,2,2,4,4))))
index={e:i for i,e in enumerate(exps)}
base={}
partitions=[]
for first in combinations(range(6),3):
    if 0 not in first: continue
    second=tuple(i for i in range(6) if i not in first)
    coeffs={}
    for a,b in product(permutations(range(3)),repeat=2):
        e=[0]*6
        for i,k in zip(first,a): e[i]=2*k
        for i,k in zip(second,b): e[i]=2*k
        sign=(-1)**(sum(a[i]>a[j] for i in range(3) for j in range(i+1,3))+sum(b[i]>b[j] for i in range(3) for j in range(i+1,3)))
        coeffs[index[tuple(e)]]=sign
    partitions.append((first,coeffs))
assert len(partitions)==10
basis={}; witness=[]; tested=0
for first,coeffs in partitions:
    for phase in product(range(3),repeat=5):
        phase=phase+(0,)
        row=[0]*len(exps)
        for j,c in coeffs.items():
            row[j]=c*pow(zeta,sum(e*k for e,k in zip(exps[j],phase)),p)%p
        tested+=1
        for j,v in sorted(basis.items()):
            if row[j]:
                c=row[j]; row=[(a-c*b)%p for a,b in zip(row,v)]
        j=next((j for j,v in enumerate(row) if v),None)
        if j is None: continue
        inv=pow(row[j],-1,p); basis[j]=[v*inv%p for v in row]
        witness.append((first,phase,j))
        if len(basis)==90: break
    if len(basis)==90: break
assert len(basis)==90
print(f'F_13 exact rank {len(basis)} after {tested} orbit rows; 90 pivot rows:')
for w in witness: print(*w)
print('PASS')
