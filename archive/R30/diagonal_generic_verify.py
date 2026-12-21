"""Independent exact check of the dominant x=y stratum, not all exceptional points."""
import sympy as s

x,p,r,b,e1,e2=s.symbols('x p r b e1 e2')
d=1+x-x*x
c2=5*(p+16*x-32)/d
c1=-80-x*c2
A=16+x*c1
H=s.factor(2*A*(1-x)+p*(1-2*x))
E=[c1*b+x*e1-10*A*r+5*p,
   c2*b+e1+x*e2+5*p,
   c2*b+x*e1+e2+5*p*r,
   c1*b+x*e2-10*A+5*p*r]
# Eliminating e1-e2 between (E0-E3) and (E1-E2) gives the product.
assert s.factor((1-x)*(E[0]-E[3])-x*(E[1]-E[2])+5*H*(r-1))==0
P=32*(x-1)*(2*x-1)**2/(12*x**3-13*x**2-x+1)
assert s.factor(H.subs(p,P))==0
Es=[s.factor(f.subs(p,P)) for f in E]
aa=s.factor(A.subs(p,P))
sol=s.solve(Es[:3],(b,e1,e2),simplify=False)
assert all(s.factor(f.subs(sol))==0 for f in Es)
f=s.factor((b*e1-5*aa*r*r-5*P*r).subs(sol))
g=s.factor((b*e2-5*aa-5*P*r).subs(sol))
res=s.factor(s.resultant(s.fraction(f)[0],s.fraction(g)[0],r))
expected=40960000*(2*x-1)**11*(2*x+1)**2*(4*x-3)**4*(4*x*x-6*x+1)**4*(32*x**3+8*x*x-66*x+19)
assert s.expand(res-expected)==0
assert res!=0
print('Generic diagonal: H=0 impossible over C(x); hence r=1.')
print('H =',H)
print('Resultant =',res)
print('Limits: excludes generic H=0 only; all denominator-zero and constant-x cases need R29/R30.')
