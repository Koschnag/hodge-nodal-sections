from pathlib import Path
exec(Path(__file__).with_name('second_involution.py').read_text().split('for k in')[0])
B,E,H=sp.symbols('B E H')
for k in [1,3,7,9]:
 ss=red(r**k); a=[red(q) for q in Sr(r,b)]; c=[red(q) for q in Sr(ss,e)]
 R=sp.Poly(red(A(r,b)*A(ss,e)),z)
 expr=[red((c[2]*a[4]-a[2]*c[4])/(50*b*e)),red((a[4]*R.nth(2)-r*ss*a[2])/(5*b)),red((a[4]*R.nth(3)-r*ss*a[3])/5)]
 expr=[sp.Poly(q,b,e) for q in expr]
 linear=[q.coeff_monomial(b*b)*B+q.coeff_monomial(e*e)*E+q.coeff_monomial(b*e)*H+q.coeff_monomial(1) for q in expr]
 print('CASE',k)
 for q in linear: print('EQ',q)
 M,v=sp.linear_eq_to_matrix(linear,[B,E,H]);det=red(M.det());print('DET',sp.factor(det))
 if det==0:print('singular');continue
 inv=sp.invert(det,phi,r)
 sol=[red(q*inv) for q in M.adjugate()*v]
 print('SOL',sol)
 print('DEFECT H2-BE',sp.factor(red(sol[2]**2-sol[0]*sol[1])))
 # Substitute in remaining j3 relation multiplied by b, hence b²,e*b variables.
 extra=red((c[3]*a[4]-a[3]*c[4])*b/25)
 extra=extra.subs(b**4,B**2).subs(b**3*e,B*H).subs(b**2*e**2,B*E).subs(b**2,B).subs(e**2,E).subs(b*e,H)
 print('REL3 b',sp.factor(red(extra.subs(dict(zip([B,E,H],sol))))))
