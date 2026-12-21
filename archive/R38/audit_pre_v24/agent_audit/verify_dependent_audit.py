#!/usr/bin/env python3
"""Independent exact audit of the R38 equal-odd-vector exclusion.

No Groebner calculation is used: the supplied ideal membership witnesses are
verified as polynomial identities after reconstructing the required minors.
"""
import hashlib
import json
from pathlib import Path
import sympy as s

HERE = Path(__file__).resolve().parent
MEMBERSHIP = HERE.parent / "agent_odd" / "dependent_membership.json"
R37 = HERE.parent / "inputs" / "r37_next_even_fixed_system.json"
a, b, c, d, e, h, B, C, E, k, q, x, y = s.symbols("a b c d e h B C E k q x y")
symbols = {str(v): v for v in (a, b, c, d, e, h, B, C, E, k, q, x, y)}
checks = []


def check(name, expr):
    numerator = s.cancel(expr).as_numer_denom()[0]
    assert s.expand(numerator) == 0, (name, s.factor(numerator))
    checks.append(name)


def check_q(name, expr):
    check(name, s.rem(s.expand(expr), q**2 + 1, q))


def D(v, Z):
    return s.Matrix([1, 4*v + 2*Z, 6*v**2 + 4*v*Z + Z**2/5,
                     4*v**3 + 2*v**2*Z, v**4])


def even(v, Z):
    return s.Matrix([1, 5*v+10*Z, 10*v**2+30*v*Z+5*Z**2,
                     10*v**3+30*v**2*Z+5*v*Z**2,
                     5*v**4+10*v**3*Z, v**5])


def vector(poly, parity):
    expanded = s.Poly(s.expand(poly), x, y)
    return s.Matrix([expanded.coeff_monomial(x**(10-i)*y**i)
                     for i in range(parity, 11, 2)])


# Reconstruct the odd/even coefficient formulas directly.
power = (x**2+c*x*y+d*y**2)**5
for i, value in enumerate(vector(power, 1) - 5*c*D(d,c**2)):
    check(f"odd power coefficient {i}", value)
for i, value in enumerate(vector(power, 0) - even(d,c**2)):
    check(f"even power coefficient {i}", value)

# Classification of D(d,C)=D(h,E) with h != d, including d=0 cases.
diff = D(d,C)-D(h,E)
check("second coordinate solves E", diff[1].subs(E,C+2*d-2*h))
check("fourth coordinate factor", diff[3].subs(E,C+2*d-2*h)
      - (d**2-h**2)*(4*d+2*C))
check("third coordinate after common second coordinate zero",
      diff[2].subs({C:-2*d,E:-2*h}) + s.Rational(6,5)*(d**2-h**2))
check("third coordinate in h=-d branch", diff[2].subs({h:-d,E:C+4*d})
      - s.Rational(32,5)*d*(C+2*d))
for i, value in enumerate(D(d,-2*d)-D(-d,2*d)):
    check(f"classified odd equality {i}", value)

# Independence: equality with D(1,B) first forces B=-2, then d^2=1.
check("D1 versus Dd second coordinate", (D(1,B)-D(d,-2*d))[1]-2*(B+2))
check("D1 versus Dd third coordinate after B=-2",
      (D(1,-s.Integer(2))-D(d,-2*d))[2]-s.Rational(6,5)*(d**2-1))

A = s.Matrix([1,5*a,10*a**2,10*a**3,5*a**4,a**5])
F = s.Matrix([1,15*k,30*k**2,-30*k**3,-15*k**4,-k**5])
for i, value in enumerate(even(d,-2*d)+q*even(-d,2*d)-(1+q)*F.subs(k,q*d)):
    check_q(f"even combination modulo q^2+1 {i}", value)
check_q("division by 1+q permitted: inverse identity", (1+q)*(1-q)-2)
check_q("odd relation coefficient solution", 1+q*q)

Q=(x**2+y**2)**2-b**2*x**2*y**2
P=(x**2+a*y**2)*Q*(x**2+c*x*y+d*y**2)*(x**2+q*c*x*y-d*y**2)
Podd=s.expand((P-P.subs(x,-x))/2)
predicted=c*(1+q)*x*y*(x**2+a*y**2)*Q*(x**2+q*d*y**2)
check_q("odd product factorization", Podd-predicted)
W=s.Matrix([1,a+k+2-B,a*k+(a+k)*(2-B)+1,a*k*(2-B)+a+k,a*k])
for i,value in enumerate(vector(x*y*(x**2+a*y**2)*((x**2+y**2)**2-B*x**2*y**2)*(x**2+k*y**2),1)-W):
    check(f"normalized odd product coefficient {i}",value)
check("D1 middle coordinate equality", D(1,B)[1]-D(1,B)[3])
check("Dd middle coordinate equality", D(d,-2*d)[1]-D(d,-2*d)[3])
check("necessary odd product factor", W[1]-W[3]-(2-B)*(1-a*k))

# Reconstruct every minor and independently expand every ideal certificate.
data=json.loads(MEMBERSHIP.read_text())
matrix=s.Matrix.hstack(A,even(s.Integer(1),B),F)
case_results=[]
for case in data["cases"]:
    substitutions={symbols[v]:s.sympify(val,locals=symbols)
                   for v,val in case["substitution"].items()}
    generators=[s.sympify(v,locals=symbols) for v in case["generators"]]
    multipliers=[s.sympify(v,locals=symbols) for v in case["multipliers"]]
    assert len(generators)==len(multipliers)==len(case["minor_rows"])
    for i, rows in enumerate(case["minor_rows"]):
        minor=matrix.extract(rows,[0,1,2]).det().subs(substitutions)
        denominator=s.sympify(case["denominators_after_substitution"][i],locals=symbols)
        content=s.sympify(case["rational_contents"][i],locals=symbols)
        check(f"{case['case']}: reconstructed minor {rows}",minor*denominator-content*generators[i])
        assert content.is_Rational and content != 0
        # All removed nonconstant denominator factors are powers of k;
        # k != 0 is proved before either case is considered.
        assert denominator == 1 or (denominator.is_Pow and denominator.base == k
                                    and denominator.exp.is_Integer and denominator.exp > 0)
    target=s.sympify(case["target"],locals=symbols)
    check(f"{case['case']}: exact membership target {target}",
          sum(m*g for m,g in zip(multipliers,generators))-target)
    case_results.append({"case":case["case"],"minors":case["minor_rows"],
                         "target":str(target),"verified":True,
                         "denominator_factors":["k"] if substitutions.get(a)==1/k else []})

# Separate patch corollary: audit the stated gamma identity against R37 input.
source=json.loads(R37.read_text())
relation=s.Matrix([s.sympify(v,locals=symbols) for v in source["power_relation_coefficients"]])
forms=[x*x+a*y*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,
       x*x+c*x*y+d*y*y,x*x+e*x*y+h*y*y]
full=s.Matrix([[s.Poly(g**5,x,y).coeff_monomial(x**(10-i)*y**i)
                for g in forms] for i in range(11)])
J=full.extract(source["pivot_rows"],source["pivot_columns"])
delta=s.sympify(source["delta"],locals=symbols)
check("R37 pivot determinant",J.det()-delta)
check("R37 relation normalization",relation[4]-delta)
for i,value in enumerate(full.extract(source["pivot_rows"],list(range(5)))*relation):
    check(f"R37 pivot relation row {i}",value)
gamma=c*c+2*d-e*e-2*h
check("R37 relation gamma factor",relation[1]-relation[2]
      -500*c*e*(a-2*b*b-1)*gamma)

result={"date":"2026-12-06","status":"PASS",
        "method":"Independent reconstruction and exact polynomial expansion over QQ; no Groebner basis used",
        "sympy_version":s.__version__,"assertion_count":len(checks),"checks":checks,
        "cases":case_results,"input_hashes":{
            str(p.relative_to(HERE.parent)):hashlib.sha256(p.read_bytes()).hexdigest()
            for p in (MEMBERSHIP,R37)},
        "scope":"Excludes D(d,c^2)=D(h,e^2) with h!=d under distinct form lines, c*e*(c+e)!=0, full last relation and product membership; gamma patch implication separately audited",
        "proof_caveat":"Arithmetic identities support the accompanying human-readable logical case proof; no assertion about the general Hodge conjecture."}
(HERE/"dependent_audit_certificate.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:result[k] for k in ("date","status","assertion_count","method")},indent=2))

