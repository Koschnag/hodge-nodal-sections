"""Exact lower bound for the projective degree of the marked conic surface, modulo 17."""
import hashlib
import itertools
import json
import numpy as np

P, ORDER, DEGREE = 17, 54, 14
JET = [[9,2,2,1,12,3,15,6],[8,8,1,6,13,7,16,13],[12,11,0,5,16,16,13,0],[15,6,0,12,6,7,8,3],[10,6,0,12,13,9,11,5],[15,4,0,5,8,7,9,5],[15,7,0,7,9,0,15,8],[15,11,0,15,11,2,8,2],[3,8,0,14,6,14,4,9],[5,11,0,10,7,2,5,9],[1,3,0,4,1,13,1,14],[16,3,0,1,10,16,2,8],[16,3,0,6,14,3,0,14],[13,6,0,12,15,10,0,7],[16,6,0,3,3,14,5,14],[13,0,0,14,3,7,7,14],[10,7,0,7,10,12,4,16],[8,12,0,4,2,4,10,13],[4,7,0,2,4,4,13,3],[3,0,0,16,14,4,4,5],[10,4,0,14,16,5,12,8],[3,8,0,13,6,7,0,8],[15,14,0,12,3,14,13,1],[7,2,0,14,8,9,7,10],[12,12,0,10,5,0,0,15],[13,15,0,9,5,8,10,11],[0,13,0,8,0,3,9,14],[6,12,0,15,13,1,5,2],[8,15,0,6,11,16,0,11],[1,9,0,13,10,14,7,7],[12,15,0,0,13,1,14,15],[14,15,0,4,8,6,4,8],[0,15,0,8,16,6,15,13],[10,0,0,4,7,5,8,2],[4,15,0,0,3,4,10,3],[2,15,0,12,0,5,7,7],[12,8,0,9,13,11,4,12],[9,10,0,6,16,6,14,6],[4,6,0,5,14,8,9,2],[14,11,0,15,0,9,16,9],[8,10,0,14,13,2,12,10],[15,11,0,3,10,0,9,7],[10,8,0,11,5,1,10,11],[2,6,0,7,14,14,14,3],[8,0,0,12,2,9,14,11],[4,16,0,11,6,11,16,14],[2,3,0,6,10,12,8,6],[9,16,0,4,12,13,5,1],[6,3,0,11,16,14,16,3],[10,10,0,14,3,14,7,0],[1,9,0,13,0,4,1,9],[5,3,0,15,6,9,13,9],[4,5,0,5,4,1,13,8],[12,12,0,6,5,15,1,3]]
U = np.array(JET, dtype=np.int64).T
one = np.zeros(ORDER, dtype=np.int64)
one[0] = 1

def product(f, g):
    return np.convolve(f, g)[:ORDER] % P

def powers(f):
    seq = [one]
    for _ in range(DEGREE):
        seq.append(product(seq[-1], f))
    return seq

def conic(s):
    a,e,d,c,g,f,i,h = U
    return [(a+(s+s*s)*one)%P, (a+(-s+s*s)*one)%P,
            (e+s*d+s*s*c)%P, (e-s*d+s*s*c)%P,
            (g+s*s*f)%P, (i+s*s*h)%P]

def check_jet():
    assert JET[0] == [9,2,2,1,12,3,15,6]
    assert list(U[2]) == [2,1]+[0]*(ORDER-2)
    for s in range(7):
        q = conic(s)
        prod = one
        for f in q:
            prod = product(prod, f)
        acc = sum((powers(f)[6] for f in q), start=0*one)
        assert not np.any((acc - 10*prod) % P)

def check_tangent(s):
    q = conic(s)
    a,e,d,c,g,f,i,h = U[:,0]
    ds = [1+2*s, -1+2*s, d+2*c*s, -d+2*c*s, 2*f*s, 2*h*s]
    js = [2,4,5]
    tangent = [[int(q[0][0]*v[j]-q[j][0]*v[0])%P for j in js]
               for v in ([f[1] for f in q], ds)]
    minors = [(tangent[0][j]*tangent[1][k]-tangent[0][k]*tangent[1][j])%P
              for j,k in itertools.combinations(range(3),2)]
    assert q[0][0] and any(minors)
    return minors

def section_matrix():
    blocks = []
    for s in range(P):
        q = conic(s)
        a,b,c,d = [powers(q[j]) for j in [0,2,4,5]]
        columns = []
        for i in range(DEGREE+1):
            for j in range(DEGREE-i+1):
                left = product(a[i], b[j])
                for k in range(DEGREE-i-j+1):
                    columns.append(product(left, product(c[k], d[DEGREE-i-j-k])))
        blocks.append(np.stack(columns,axis=1))
    return np.vstack(blocks).astype(np.int16)

def rank_minor(m):
    a = m.copy()
    rows = np.arange(len(a))
    rank = 0
    determinant_in_pivot_order = 1
    for j in range(a.shape[1]):
        choices = np.flatnonzero(a[rank:,j])
        if not len(choices):
            continue
        i = rank + int(choices[0])
        a[[rank,i]] = a[[i,rank]]
        rows[[rank,i]] = rows[[i,rank]]
        pivot = int(a[rank,j])
        determinant_in_pivot_order = determinant_in_pivot_order*pivot % P
        a[rank,j:] = a[rank,j:]*pow(pivot,-1,P)%P
        if rank+1 < len(a):
            a[rank+1:,j:] = (a[rank+1:,j:] - a[rank+1:,j,None]*a[rank,j:])%P
        rank+=1
        if rank == len(a):
            break
    return rank,rows[:rank],determinant_in_pivot_order

if __name__ == "__main__":
    check_jet()
    tangent = check_tangent(1)
    mat = section_matrix()
    rank,rows,det = rank_minor(mat)
    assert rank == mat.shape[1]
    sub = mat[rows]
    r2, rr2, det2 = rank_minor(sub)
    assert r2==rank and list(rr2)==list(range(rank)) and det2==det
    print(json.dumps(dict(schema="hodge.projected_surface_degree.v1",
        prime=P,jet_order=ORDER,homogeneous_degree=DEGREE,
        projection=[0,2,4,5],tangent_minors_at_s1=tangent,
        rows=int(mat.shape[0]),columns=int(mat.shape[1]),rank=rank,
        minor_determinant=det,minor_rows_sha256=hashlib.sha256(
          ",".join(str(int(r)) for r in rows).encode("ascii")).hexdigest(),
        degree_lower_bound=DEGREE+1)))
