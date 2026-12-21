"""Jacobian on Gr(2,6) and the quadratic obstruction on the special F11 fiber."""
from itertools import combinations
from math import prod
from sympy import Matrix, Poly, symbols

S, T = symbols("S T")


def coefficients(expr, p):
    f = Poly(expr, S, T, modulus=p)
    return [int(f.coeff_monomial(S**(6-j)*T**j)) % p for j in range(7)]


def jacobian(p, forms):
    ell = [S, *(a*S+b*T for a,b in forms), T]
    assert not any(coefficients(sum(z**6 for z in ell)-10*prod(ell), p))
    columns = []
    for i in range(1,5):
        d = 6*ell[i]**5 - 10*prod(z for j,z in enumerate(ell) if j != i)
        columns += [coefficients(S*d,p), coefficients(T*d,p)]
    J = Matrix(7, 8, lambda i,j: columns[j][i])
    minors = [int(J[:,[i for i in range(8) if i != j]].det()) % p for j in range(8)]
    return ell, J, minors


def check():
    _, _, good = jacobian(179, [(130,170),(70,115),(59,21),(86,165)])
    assert good == [52,90,77,46,105,37,68,93]
    ell, J, bad = jacobian(11, [(9,10),(9,1),(9,3),(6,6)])
    assert bad == [0]*8
    L = Matrix([[1,3,9,10,4,2,1]])
    v = Matrix([4,2,6,10,2,3,1,0])
    w = Matrix([6,9,2,2,3,8,0,1])
    assert all(int(x)%11 == 0 for x in list(L*J)+list(J*v)+list(J*w))
    parameter = Matrix(coefficients(-prod(ell),11))
    pivot = int(J[:,:6].row_join(parameter).det())%11
    assert pivot == 2 and int((L*parameter)[0])%11 == 6

    def quadratic(tangent):
        d = [0] + [tangent[2*i]*S+tangent[2*i+1]*T for i in range(4)] + [0]
        q = 15*sum(z**4*e**2 for z,e in zip(ell,d))
        for i,j in combinations(range(1,5), 2):
            q -= 10*d[i]*d[j]*prod(z for k,z in enumerate(ell) if k not in (i,j))
        return int((L*Matrix(coefficients(q,11)))[0])%11

    a, c = quadratic(v), quadratic(w)
    b = (quadratic(v+w)-a-c)%11
    assert (a,b,c) == (7,5,4)
    t = symbols("t")
    octic = 1575*t**8-7860*t**7+2764828*t**6-5042380*t**5+7926906*t**4-5042380*t**3+2764828*t**2-7860*t+1575
    poly = Poly(octic,t,modulus=179)
    assert poly.eval(44)%179 == 0 and poly.diff().eval(44)%179 == 67
    boundary = Poly(t*(t+1)*(11*t**2-10*t+11)*(3*t**2-26*t+3),t,modulus=179)
    assert poly.gcd(poly.diff()).degree()==0 and poly.gcd(boundary).degree()==0
    return good, bad, pivot, (a,b,c)


if __name__ == "__main__":
    print(check())
