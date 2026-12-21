import sympy as s
from functools import reduce
import json
from pathlib import Path
u,v,x,y=s.symbols('u v x y')
# Walcher (3.31), rows indexed by v exponent; ascending u exponents
rows=[
[-140544,1312896,-6157536,20560128,-55739073,126082635,-240562314,389983296,-517794816,526312752,-386382096,195989568,-64755264,12180480,-890112],
[3526016,-35327360,164085512,-490389848,1119877362,-2054126078,2822178044,-2674914608,1703155648,-783769296,331207776,-160872256,74273920,-20820224,1915392],
[-12887824,156888240,-794842896,1924669488,-1861954446,-560979783,2742716878,-2532259552,1357646032,-522831968,146600816,-62851072,15982784,5083904,-966912],
[-110365024,1349538976,-5573477584,9890213496,-8559117395,4959540898,-3410214400,1529015152,33207472,-335159488,398796352,-199492096,27038976,206336,-181248],
[-1058031072,7328123536,-16155350056,17717423024,-18250232092,21436831296,-16619578848,8429844448,-3758257792,1108256896,-254268672,129069056,-52310016,4696064,135168],
[-1271515824,-3515100512,23558245664,-33532680832,15994006832,1748284832,-6786182656,5719888128,-2496033024,544198656,-76355584,61018112,3694592,-1777664],
[8485369664,-39975494784,76393384256,-82428927744,64625199040,-46320419072,28977470976,-13398732800,5270946816,-1532405760,165781504,-21012480,2473984],
[3324777728,-4295229696,-21543773440,57614347264,-56924167424,37388443136,-22467149824,7877509120,-2088861696,451772416,-78036992,6029312],
[-8267872256,34670743552,-42630860800,7651102720,12061375488,-7382695936,6715727872,-2138890240,730972160,-79429632],
[8498114560,-35617423360,49886576640,-22319595520,-1981624320,2571264000,-2668953600,344719360],
[-2792865792,10876387328,-12904677376,2578120704,3163045888,-473956352],
[320798720,-891617280,732364800,-87818240]]
Q=s.Poly.from_dict({(i,j):c for j,row in enumerate(rows) for i,c in enumerate(row)},(u,v),domain=s.ZZ)
P=s.Poly(Q.as_expr().subs({u:x+y,v:x*y}),x,y,domain=s.ZZ)

def find_cert(F):
    X,Y=F.gens; n=F.degree(X); d=F.total_degree(); print('degrees',n,F.degree(Y),d,flush=True)
    terms=F.terms(); fcoeff=[s.Poly.from_dict({(j,):c for (i,j),c in terms if i==k},Y) for k in range(n+1)]
    for p0 in s.primerange(7,150):
        p=int(p0)
        G=s.Poly(F,modulus=p)
        if G.total_degree()!=d or G.degree(X)!=n: continue
        coeff=[s.Poly(c,modulus=p) for c in fcoeff]
        if reduce(s.gcd,coeff).degree()!=0:continue
        for a in range(p):
            cs=[int(c.eval(a))%p for c in coeff]
            if not cs[-1]:continue
            f=s.Poly.from_dict({(k,):c for k,c in enumerate(cs)},X,modulus=p)
            if not f.is_irreducible:continue
            # smooth Fp point
            gx=G.diff(X); gy=G.diff(Y)
            pt=None
            for b in range(p):
                g=G.eval(Y,b); dx=gx.eval(Y,b); dy=gy.eval(Y,b)
                for c in range(p):
                    if g.eval(c)%p==0 and (dx.eval(c)%p or dy.eval(c)%p):
                        pt=[c,b,int(dx.eval(c))%p,int(dy.eval(c))%p];break
                if pt:break
            if pt:
                print('certificate',p,a,pt,flush=True)
                # independent Rabin test using modular binary exponentiation
                def powmod(z,k):
                    r=s.Poly(1,X,modulus=p)
                    while k:
                        if k&1:r=(r*z)%f
                        z=z*z%f;k//=2
                    return r
                z=s.Poly(X,X,modulus=p); z0=z
                checks={}; targets={n//int(q) for q in s.factorint(n)}
                for i in range(1,n+1):
                    z=powmod(z,p)
                    if i in targets:
                        checks[i]=s.gcd(z-z0,f).degree();assert checks[i]==0
                assert z==z0
                return dict(p=p,specialization=a,coefficients=cs,smooth_point_and_partials=pt,degree=n,total_degree=d,rabin=checks)
    return None
if __name__=='__main__':
    cert={'Q':find_cert(Q),'pullback':find_cert(P)}
    print(cert)
    Path(__file__).with_name('hodge_r27_zertifikat.json').write_text(json.dumps(cert,indent=2))
