from sympy import Poly, Rational, binomial, expand, factor, groebner, solve, symbols

x,C,V,T,Q,L,K,J,A,B = symbols('x C V T Q L K J A B')
U=x*(x-C)**2

def formal_terms(W,h):
    return expand(x*W*sum(binomial(Rational(1,2),j)*(-1)**j*x**(-j)
                          for j in range(7+3*h)))

# H=u^3-1, with T=b^(-3). The six negative coefficients are
# necessary before the correction -4 Q^3 (x-1) can affect the root.
p3=U*((x+V)**3-T)-3*Q*(x+V)
w3=Poly((x-C)*p3,x)
a=symbols('a:7')
free=x**7+sum(a[j]*x**j for j in range(7))
f=formal_terms(free,3)
predicted=solve([f.coeff(x,-k) for k in range(1,7)],a,dict=True)[0]
eq={j:expand(w3.nth(j)-predicted[a[j]].subs(a[6],w3.nth(6))) for j in range(6)}
solution=solve([eq[4],eq[2]],(T,Q),dict=True)[0]
rest=[expand(eq[j].subs(solution,simultaneous=True)) for j in (5,3,1,0)]
basis=groebner(rest,C,V)
assert len(basis.polys)==2
assert basis.reduce(solution[T])[1]==0
print('Canceled double, deg H=3: upper Laurent coefficients force T=b^(-3)=0')

# H=u^2+u+1, normalized to x^2+Lx+K. A is the x^5
# coefficient of W. Q and J stand for Q and QV.
p2=U*(x*x+L*x+K)-3*Q*x-3*J
w2=Poly((x-C)*p2,x)
a=symbols('c:6')
free=x**6+sum(a[j]*x**j for j in range(6))
f=formal_terms(free,2)
predicted=solve([f.coeff(x,-k) for k in range(1,5)],a,dict=True)[0]
family=expand(free.subs(predicted).subs({a[5]:A,a[4]:B}))
series=formal_terms(family,2)
root=sum(series.coeff(x,j)*x**j for j in range(8))
b_value=solve(root.subs(x,1),B)[0]
assert b_value==-Rational(11,4)*A-Rational(39,8)
square_residual=Poly(expand((root*root-x*(x-1)*family*family).subs(B,b_value)),x)
assert square_residual.degree()==2
t2=factor(-square_residual.nth(2)/4)
t0=factor(square_residual.nth(0)/4)
assert t2==(4*A+13)/16777216 and t0==expand((A+3)**2)/4194304 or (
    expand(t2-(4*A+13)/16777216)==0 and expand(t0-(A+3)**2/4194304)==0
)
model=Poly(family.subs(B,b_value),x)
delta=lambda j:expand(w2.nth(j)-model.nth(j))
linear=solve([delta(j) for j in (5,4,2,1)],(L,K,Q,J),dict=True)[0]
lower=[delta(3),delta(0),Q**3-t2,(3*J-L*Q)*t2-Q*t0,(K-L*L)*Q**2+3*L*J*Q-3*J**2]
basis=groebner([expand(f.subs(linear,simultaneous=True)) for f in lower],C,A)
assert len(basis.polys)==2
assert basis.reduce(expand((A+Rational(7,2))**3))[1]==0
special=basis.polys[0].as_expr().subs(A,-Rational(7,2))
assert special==C-Rational(1,2)
values={k:f.subs({A:-Rational(7,2),C:Rational(1,2)}) for k,f in linear.items()}
assert values[Q]!=0
assert values[L]-2*values[J]/values[Q]==0
print('Canceled double, deg H=2: necessary equations force B=b^(-1)=0')
print('CANCELED_DOUBLE_HIGH_H_EXCLUDED')
