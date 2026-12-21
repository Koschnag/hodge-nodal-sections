from subprocess import run
from sympy import Poly, cancel, expand, symbols

z,p,q,b,lam,aux=symbols('z p q b lambda a')
P=p+b*z
R=q*z*z
U=z
A=10*(P+R*z**4)-lam*U*z*z
B=20*(P**3+R**3*z*z)+lam*U*(P*P*z*z+R*R)
C=2*(P**5+R**5)+U**5-lam*U*P*P*R*R
delta=Poly(expand((B*B-4*A*C)/320),z)
assert delta.degree()==16
assert delta.nth(16)==q**6 and delta.nth(0)==p**6
for sign in (1,-1):
    root=sign*q**3*z**8
    for degree in range(7,-1,-1):
        err=delta.nth(8+degree)-Poly(expand(root**2),z).nth(8+degree)
        root+=cancel(err/(2*sign*q**3))*z**degree
    remainder=Poly(expand(root**2-delta.as_expr()),z)
    assert remainder.degree()<8
    rp=Poly(root,z)
    low=[rp.nth(0)-p**3,rp.nth(1)-3*b*p*p,rp.nth(2)-3*b*b*p]
    # The first three lowest coefficients can also be fixed from the local
    # square root at z=0. These equations only accelerate standard basis.
    coeffs=[]
    for f in [*low,*remainder.all_coeffs()]:
        if f==0:
            continue
        num=cancel(f).as_numer_denom()[0]
        coeffs.append(Poly(num,b,p,q,lam).clear_denoms()[1].as_expr())
    coeffs.append(aux*b*p*q*lam-1)
    terms=','.join(str(t).replace('**','^') for t in coeffs)
    source='ring r=0,(a,b,p,q,lambda),dp;\nideal I='+terms+';\noption(redSB);\nideal G=std(I);\nprint(dim(G));\nprint(G);\nquit;\n'
    result=run(['Singular','-q'],input=source,text=True,capture_output=True,check=True,timeout=75)
    assert not result.stderr.strip(), result.stderr
    assert result.stdout.split()==['-1','1'],result.stdout
    print(f'sign {sign}: exact saturated standard basis [1] over Q')
print('NONZERO_QUOTIENT_SHEAR_EXCLUDED')
