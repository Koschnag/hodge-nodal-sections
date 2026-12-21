from pathlib import Path
import re
import sys
from itertools import permutations, combinations_with_replacement
import sympy as s

x,u=s.symbols('x u')
def hesse_j(p,lam):
    parameter=s.Poly(u**2+(6+lam)*u-1,u,modulus=p)
    numerator=-(u**4-228*u**3+494*u**2+228*u+1)**3
    denominator=u*(u*u+11*u-1)**5
    assert s.gcd(parameter,s.Poly(denominator,u,modulus=p)).degree()==0
    return {j for j in range(p)
            if s.gcd(parameter,s.Poly(numerator-j*denominator,u,modulus=p)).degree()>0}

def rank_and_det(columns,size,p):
    a=[[int(s.Poly(f,x,modulus=p).nth(i))%p for f in columns] for i in range(size)]
    rank,det=0,1
    for j in range(len(columns)):
        k=next((k for k in range(rank,size) if a[k][j]),None)
        if k is None:
            continue
        if k!=rank:
            a[k],a[rank]=a[rank],a[k]
            det=-det
        pivot=a[rank][j]
        det=det*pivot%p
        inv=pow(pivot,-1,p)
        a[rank]=[(b*inv)%p for b in a[rank]]
        for k in range(rank+1,size):
            f=a[k][j]
            a[k]=[(b-f*c)%p for b,c in zip(a[k],a[rank])]
        rank+=1
    return rank,det%p if rank==size and len(columns)==size else 0

def investigate(shape,p,lam):
    p0,p1,r0,r1,r2,u0,u1,n=shape
    poly=lambda f:s.Poly(f,x,modulus=p)
    a=lambda f,j:int(poly(f).nth(j))%p
    inv=lambda k:pow(k%p,-1,p)
    P=x*x+p1*x+p0; R=r2*x*x+r1*x+r0; M=x; N=n*x+1
    U=(10*(1+r2*n**4)*inv(lam*n*n)%p)*x*x+u1*x+u0
    C0=10*(P*M**4+R*N**4)-lam*U*M**2*N**2
    C1=20*(P**3*M**2+R**3*N**2)+lam*U*(P**2*N**2+R**2*M**2)
    C2=2*(P**5+R**5)+U**5-lam*U*P**2*R**2
    F0=a(C0,5); FB=a(C1,8)
    assert a(C0,6)==0 and F0*FB!=0
    f3=(-FB*inv(F0))%p
    f=f3*x**3
    for power,h in ((10,2),(9,1),(8,0)):
        f+=((a(C0*f*f+C1*f+C2,power)*inv(FB))%p)*x**h
    assert poly(C0*f*f+C1*f+C2).is_zero
    assert int(s.det(s.Matrix([[a(g,i) for i in range(3)] for g in (P,R,U)])))%p
    disc=int(s.discriminant(f,x))%p
    assert disc
    j=256*(a(f,2)**2-3*f3*a(f,1))**3*inv(disc*f3*f3)%p

    dp=10*(P**4+6*P**2*f*M**2+f**2*M**4)-2*lam*U*P*(R**2-f*N**2)
    dr=10*(R**4+6*R**2*f*N**2+f**2*N**4)-2*lam*U*R*(P**2-f*M**2)
    du=5*U**4-lam*(P**2-f*M**2)*(R**2-f*N**2)
    dv=40*(P**3*M+P*f*M**3)+2*lam*U*M*(R**2-f*N**2)
    dw=40*(R**3*N+R*f*N**3)+2*lam*U*N*(P**2-f*M**2)
    df=2*C0*f+C1
    even=([x**i*dp for i in range(2)]+[x**i*dr for i in range(3)]
          +[x**i*du for i in range(3)]+[x*f*dw]+[x**i*df for i in range(4)])
    odd=[m*g for g in (dp,dr,du) for m in (M,N)]+[m*g for g in (dv,dw) for m in (P,R,U)]
    assert len(even)==13 and len(odd)==12
    assert all(poly(f).degree()<=12 for f in even)
    assert all(poly(f).degree()<=11 for f in odd)
    y=s.symbols('y')
    coordinates=(P+y*M,P-y*M,R+y*N,R-y*N,U)
    products={}
    for i,k in combinations_with_replacement(range(5),2):
        section=s.Poly(coordinates[i]*coordinates[k],y).rem(s.Poly(y*y-f,y))
        # Encode H^0(10O) by even coefficients 0..5 and odd coefficients 6..9.
        products[i,k]=section.nth(0)+x**6*section.nth(1)
    assert rank_and_det(list(products.values()),10,p)[0]==10
    sym=[]
    for tail in permutations((2,3,4)):
        weights=(0,1)+tail
        blocks=[[g for (i,k),g in products.items() if (weights[i]+weights[k])%5==j]
                for j in range(5)]
        assert all(len(block)==3 for block in blocks)
        if sum(rank_and_det(block,10,p)[0] for block in blocks)==10:
            sym.append(weights)
    return j,rank_and_det(even,13,p),rank_and_det(odd,12,p),sym

def audit(path):
    data=Path(path).read_text().splitlines()
    m=re.fullmatch(r'p=(\d+) lambda=(\d+) checked=(\d+) solutions=(\d+)',data[-1])
    p,lam,checked,count=map(int,m.groups())
    assert len(data)==count+1
    assert pow(lam,5,p)!=pow(5,5,p)  # all chosen raw quintics are smooth
    js=hesse_j(p,lam)
    print(f'p={p}, lambda={lam}, gate tuples={checked}, smooth curves={count}, Hesse j in Fp={sorted(js)}')
    for line in data[:-1]:
        fields=line.split()
        assert len(fields)==10 and fields[0]=='point' and fields[-1].startswith('j=')
        shape=tuple(map(int,fields[1:-1]))
        j,ev,od,sym=investigate(shape,p,lam)
        assert j==int(fields[-1][2:])
        print(f'{shape}: j={j}, even rank/det={ev}, odd rank/det={od}, phase groups={sym}')
if __name__=="__main__":
    for path in sys.argv[1:]:
        audit(path)
