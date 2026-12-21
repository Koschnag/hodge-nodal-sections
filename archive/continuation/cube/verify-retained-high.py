from subprocess import run
from sympy import Poly, cancel, expand, symbols

u,v,z,w,q,a=symbols('u v z w q a')
U=u-v
S=u-z
for h,H in ((2,u*u+u+1),(3,u**3-1)):
    J=cancel((u**3-1)/H)
    K=U*(U*H-3*q*u*S)**2-4*q**3*J*S**3
    target=Poly(expand((u-w)*K),u)
    degree=h+2
    assert target.degree()==2*degree and target.LC()==1
    root=u**degree
    for j in range(1,degree+1):
        next_term=target.nth(2*degree-j)-Poly(expand(root**2),u).nth(2*degree-j)
        root += next_term*u**(degree-j)/2
    difference=Poly(expand(root**2-target.as_expr()),u)
    assert difference.degree()==degree-1
    gate=q*(v-w)*(v-z)*(w-z)*(v+w)*H.subs(u,z)*J.subs(u,v)
    coeffs=[Poly(t,a,q,v,z,w).clear_denoms()[1].as_expr()
            for t in difference.all_coeffs()]
    coeffs.append(a*gate-1)
    terms=','.join(str(p).replace('**','^') for p in coeffs)
    algorithm='LIB "modstd.lib"; ideal G=modStd(I,1);' if h==2 else 'ideal G=std(I);'
    source='ring r=0,(a,q,v,z,w),dp;\nideal I='+terms+';\n'+algorithm+'\nprint(dim(G));\nquit;\n'
    result=run(['Singular','-q','--cpus=1'],input=source,text=True,capture_output=True,check=True,timeout=85)
    expected=0 if h==2 else -1
    assert not result.stderr.strip(), result.stderr
    assert result.stdout.split()==[str(expected)], result.stdout
    print(f'Retained double, deg H={h}: exact saturated ideal dimension {expected} over Q')
print('RETAINED_HIGH_H_EXCLUDED_OVER_NONCONSTANT_FIELDS')
