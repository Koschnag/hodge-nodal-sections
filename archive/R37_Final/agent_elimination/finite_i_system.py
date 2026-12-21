"""Reconstruct four necessary polynomials for d=-1,h=j,j^2=-1.

The algebraic root is represented by SymPy I during source construction only.
The final stored certificate is over QQ[a,B,j], with j^2+1 as fifth generator.
"""
import sympy as s

def necessary_system():
 a,B,c,C=s.symbols('a B c C');I=s.I;e=1-I
 H1=s.Matrix([5,10*(B+2),B**2+20*B+30,10*(B+2),5])
 Hd=s.Matrix([5,10*(C-2),C**2-20*C+30,10*(C-2),5])
 He=s.Matrix([5,0,6,0,5])
 pure=s.Matrix.hstack(H1,Hd,He).extract([0,1,2],[0,1,2]).det()
 L=c+e;K=I*c-e
 P0=L;P1=K+(a+2-B)*L;P2=(a+2-B)*K+(1+a*(2-B))*L
 product=s.Matrix([[H1[0],Hd[0],P0],[H1[1],Hd[1],P1],[H1[2],Hd[2],P2]]).det()
 plus0=s.Matrix([1+a**5,5*(a+a**4),10*(a*a+a**3)])
 plus1=s.Matrix([2,10*(1+2*B),10*(B*B+6*B+2)])
 plus4=s.Matrix([1,-15,30])
 symmetric=s.Matrix.hstack(plus0,plus1,plus4).det()
 def E(k,z):return s.Matrix([1,5*(k+2*z),5*(z*z+6*z*k+2*k*k),5*k*(z*z+6*z*k+2*k*k),5*k**3*(k+2*z),k**5])
 Ea=s.Matrix([1,5*a,10*a*a,10*a**3,5*a**4,a**5]);E1=E(1,B)
 gap=C-B-4
 T=-e*(B+2)*E(-1,C)-c*gap*E(I,-2*I)
 M=s.Matrix.hstack(Ea,E1);J=M[:2,:];det=J.det();v=J.adjugate()*T[:2,:]
 residual=det*T-M*v
 crep=e*(a+1)/(I*a-1)
 def normalize(p):
  # Only the denominator of the proved rational substitution is cleared.
  # Monic normalization divides by a nonzero constant in QQ(I).
  numerator=s.cancel(p.subs(C,c*c).subs(c,crep)).as_numer_denom()[0]
  return s.Poly(numerator,a,B,extension=I).monic().as_expr()
 polynomials=list(map(normalize,[pure,product,symmetric,residual[4]]))
 return a,B,polynomials
