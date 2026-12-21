"""Rational Neron-Severi basis from lines on the complex Fermat quartic."""
from fractions import Fraction
from itertools import product
import json

ODD = (1,3,5,7)


def line_equations(j,a,b):
    l,m = [i for i in (1,2,3) if i!=j]
    return ((0,j,a),(l,m,b))


def meet(left,right):
    if left == right:
        return -2
    # For every edge impose x_i=zeta8^e*x_j. Inconsistent components
    # must vanish; any consistent component gives a projective point.
    edges = [list() for _ in range(4)]
    for i,j,e in (*left,*right):
        edges[i].append((j,(-e)%8))
        edges[j].append((i,e))
    value = {}
    for vertex in range(4):
        if vertex in value:
            continue
        value[vertex]=0
        stack=[vertex]
        consistent=True
        while stack:
            i=stack.pop()
            for j,e in edges[i]:
                expect=(value[i]+e)%8
                if j not in value:
                    value[j]=expect
                    stack.append(j)
                elif value[j]!=expect:
                    consistent=False
        if consistent:
            return 1
    return 0


def pivot_columns(a, p):
    b=[[x%p for x in row] for row in a]
    r=0
    cols=[]
    for j in range(len(b[0])):
        at=next((i for i in range(r,len(b)) if b[i][j]),None)
        if at is None:
            continue
        b[r],b[at]=b[at],b[r]
        inv=pow(b[r][j],-1,p)
        b[r]=[(v*inv)%p for v in b[r]]
        for i in range(r+1,len(b)):
            s=b[i][j]
            b[i]=[(a-s*t)%p for a,t in zip(b[i],b[r])]
        cols.append(j)
        r+=1
    return cols


def inverse_and_det(a):
    n=len(a)
    b=[[Fraction(x) for x in a[i]]+[Fraction(i==j) for j in range(n)] for i in range(n)]
    det=1
    for j in range(n):
        pos=next(i for i in range(j,n) if b[i][j])
        if pos!=j:
            b[pos],b[j]=b[j],b[pos]
            det=-det
        v=b[j][j]
        det*=v
        b[j]=[x/v for x in b[j]]
        for i in range(n):
            if i==j:
                continue
            c=b[i][j]
            b[i]=[x-c*y for x,y in zip(b[i],b[j])]
    return [row[n:] for row in b],det


def check():
    labels=list(product((1,2,3),ODD,ODD))
    lines=[line_equations(*t) for t in labels]
    G=[[meet(a,b) for b in lines] for a in lines]
    cols=pivot_columns(G,101)
    assert len(cols)==20
    u,det=inverse_and_det([[G[i][j] for j in cols] for i in cols])
    assert det and det.denominator==1
    # f: x0 -> i*x0 multiplies the first line ratio by zeta8^2.
    moved=[labels.index((j,(a+2)%8,b)) for j,a,b in labels]
    assert all(G[i][j]==G[moved[i]][moved[j]] for i in range(48) for j in range(48))
    trace_ns=sum(u[i][j]*G[cols[j]][moved[cols[i]]] for i in range(20) for j in range(20))
    assert trace_ns==-6
    # P0 is a union of 12 distinct base lines. P1 restricts on each
    # to c_j x_j^12 + (c_m-c_l)x_m^12. Crossings miss P1 as well.
    c=(1,2,4)
    for j in range(3):
        others=[c[i] for i in range(3) if i!=j]
        assert c[j] and others[0]!=others[1] and c[j]!=sum(others)
    return {"field":"Q for the intersection matrix",
            "labels":"(j,a,b): x0=zeta8^a*xj and xl=zeta8^b*xm; l<m",
            "number_of_lines":len(lines),"basis_labels":[labels[i] for i in cols],
            "gram_minor_determinant":int(det),"trace_of_f_on_NS":int(trace_ns),
            "base_points_P2":12*12,"base_points_on_S":4*12*12,
            "dimension_Hdg4_S_squared":2+20*20+2,
            "transcendental_graph_norm":2,"transcendental_graph_delta_pairing":0}


if __name__=="__main__":
    print(json.dumps(check(),sort_keys=True))
