#!/usr/bin/env python3
"""Literature-directed numerical Hodge candidates, NOT proofs of rationality.

Sources and exact marking: r10_periods_viererausschluss.md, R13, and DPVZ
1906.07384, rows 11--13. The checks use 80/120 digit arithmetic, and an
independent Taylor integration of the Picard--Fuchs equation for row 12.
No interval error enclosure or exact vanishing theorem is asserted.
"""
from __future__ import annotations

from fractions import Fraction
from math import comb, factorial, gcd, lcm
from pathlib import Path
import json
import time

import mpmath as mp

G18 = [
    [3,-29,-29,-29,-29], [-29,3,131,419,579],
    [-29,131,3,131,419], [-29,419,131,3,131], [-29,579,419,131,3],
]
EXPECTED = {
    "11": ([23,5,7,-2,2], 193, 27),
    "12": ([157,28,20,-7,10], 19, 216),
    "13": ([109,7,-9,-9,7], 129, 15),
}


def norm(v):
    return sum(Fraction(v[i]*G18[i][j]*v[j],18)
               for i in range(5) for j in range(5))


def betti_coefficients():
    tau=3*mp.gamma(mp.mpf(1)/3)**6/(4*mp.pi**3)
    d=[tau**2/18,tau,mp.mpf(16)/3,8/tau,4/(3*tau**2)]
    c=[(1 if m==2 else 0)-2*(-1)**m*d[m] for m in range(5)]
    zeta=mp.exp(mp.pi*mp.j/3)
    # Rows are the Taylor solutions f_m; columns are alpha,beta_0,...,beta_3.
    return mp.matrix([[int(m==2)]+[c[m]*zeta**((2-m)*j) for j in range(4)]
                      for m in range(5)])


def parameters(row):
    if row=="11":
        return mp.mpf(4)/3*mp.exp(mp.pi*mp.j/6), -(mp.mpf(4)/3)**6
    if row=="12":
        return mp.mpf(5)/3, (mp.mpf(5)/3)**6
    return 4*mp.j*mp.sqrt(5), -mp.mpf(80)**3


def period_jets(row):
    psi,arg=parameters(row)
    f=[];df=[]
    for m in range(5):
        a=mp.mpf(m+1)/6
        b=[a+mp.mpf(k)/6 for k in range(1,6) if m+1+k!=6]
        h=mp.hyper([a]*5,b,arg)
        dh=a**5/mp.fprod(b)*mp.hyper([a+1]*5,[x+1 for x in b],arg)
        if row=="12":
            # At positive real arg>1 mpmath returns the lower boundary value.
            # Conjugating these real-coefficient functions selects the upper path.
            h=mp.conj(h);dh=mp.conj(dh)
        f.append(psi**m*h)
        df.append((m*psi**(m-1)*h if m else 0)+6*psi**(m+5)*dh)
    B=betti_coefficients()
    P=mp.matrix([f])*B
    D=mp.matrix([df])*B
    return list(P),list(D)


def reconstruct(P,D):
    M=mp.matrix([[mp.re(x) for x in P],[mp.im(x) for x in P],
                 [mp.re(x) for x in D],[mp.im(x) for x in D]])
    values=[mp.mpf(1)]+list(mp.lu_solve(M[:,1:],-M[:,0]))
    fractions=[Fraction(str(x)).limit_denominator(10**8) for x in values]
    denominator=lcm(*(x.denominator for x in fractions))
    vector=[int(x*denominator) for x in fractions]
    divisor=gcd(*vector)
    vector=[x//divisor for x in vector]
    mismatch=max(abs(x-mp.mpf(q.numerator)/q.denominator)
                 for x,q in zip(values,fractions))
    return vector,mismatch


def numeric_case(row,dps):
    with mp.workdps(dps):
        P,D=period_jets(row)
        v,mismatch=reconstruct(P,D)
        assert v==EXPECTED[row][0], (row,dps,v)
        W=mp.fsum(v[i]*P[i] for i in range(5))
        DW=mp.fsum(v[i]*D[i] for i in range(5))
        scale0=mp.fsum(abs(v[i]*P[i]) for i in range(5))
        scale1=mp.fsum(abs(v[i]*D[i]) for i in range(5))
        # These are checks on the numerical computation, not exact zero tests.
        assert max(abs(W)/scale0,abs(DW)/scale1)<mp.power(10,-dps+12)
        return {"row":row,"dps":dps,"candidate_vector":v,
                "rational_reconstruction_difference":mp.nstr(mismatch,12),
                "computed_abs_period":mp.nstr(abs(W),12),
                "computed_abs_derivative":mp.nstr(abs(DW),12),
                "computed_relative_period":mp.nstr(abs(W)/scale0,12),
                "computed_relative_derivative":mp.nstr(abs(DW)/scale1,12)}


# Coefficients p_k(x) in sum p_k(x)y^(k)=0, exact sparse polynomials.
# (1-x^6)y5-15x^5 y4-65x^4 y3-90x^3 y2-31x^2 y1-x y=0.
POLYNOMIALS=[{1:-1},{2:-31},{3:-90},{4:-65},{5:-15},{0:1,6:-1}]


def taylor_step(center,jets,step,degree):
    polynomials=[]
    for polynomial in POLYNOMIALS:
        local=[mp.mpc(0)]*(max(polynomial)+1)
        for power,coefficient in polynomial.items():
            for j in range(power+1):
                local[j]+=coefficient*comb(power,j)*center**(power-j)
        polynomials.append(local)
    coefficients=list(jets)+[mp.mpc(0)]*(degree+1-len(jets))
    for n in range(degree-4):
        total=mp.mpc(0)
        for k,polynomial in enumerate(polynomials):
            for j,p in enumerate(polynomial[:n+1]):
                if (k==5 and j==0) or not p:
                    continue
                index=n-j+k
                derivative_factor=factorial(index)//factorial(n-j)
                total+=p*derivative_factor*coefficients[index]
        coefficients[n+5]=-total/(polynomials[5][0]*
                                (factorial(n+5)//factorial(n)))
    out=[]
    for k in range(5):
        acc=mp.mpc(0)
        for n in range(degree,k-1,-1):
            acc=acc*step+comb(n,k)*coefficients[n]
        out.append(acc)
    return out


def independent_ode(dps=90,degree=180):
    with mp.workdps(dps):
        v=mp.matrix(EXPECTED["12"][0])
        # Exact initial Taylor pattern: f_m(x)=x^m+O(x^(m+6)).
        jets=list(betti_coefficients()*v)
        center=mp.mpc(0)
        roots=[mp.exp(mp.j*mp.pi*k/3) for k in range(6)]
        waypoints=[mp.mpf(7)/10,mp.mpc('0.7','0.3'),
                   mp.mpc('1.4','0.3'),mp.mpc(mp.mpf(5)/3,'0.1'),mp.mpf(5)/3]
        steps=0
        for target in waypoints:
            while abs(target-center)>mp.power(10,-dps+5):
                distance=abs(target-center)
                radius=min(abs(center-root) for root in roots)
                length=min(distance,radius/4)
                step=(target-center)*(length/distance)
                jets=taylor_step(center,jets,step,degree)
                center+=step
                steps+=1
        residual=max(abs(jets[0]),abs(jets[1]))
        assert residual<mp.mpf('1e-70'), mp.nstr(residual,20)
        return {"dps":dps,"series_degree":degree,"steps":steps,
                "path":"0 to 0.7 to 0.7+0.3i to 1.4+0.3i to 5/3+0.1i to 5/3",
                "computed_abs_period":mp.nstr(abs(jets[0]),14),
                "computed_abs_derivative":mp.nstr(abs(jets[1]),14),
                "derivative_two_not_required_to_vanish":mp.nstr(2*jets[2],20),
                "certified_interval_enclosure":False}


def main():
    started=time.perf_counter()
    computations=[]
    for dps in (80,120):
        for row in ("11","12","13"):
            result=numeric_case(row,dps)
            computations.append(result)
            print(json.dumps(result),flush=True)
    exact=[]
    for row,(v,field,scale) in EXPECTED.items():
        q=norm(v)
        assert gcd(*v)==1
        assert 486*q==scale**2*field
        exact.append({"row":row,"vector":v,"primitive":True,"Q":str(q),
                      "Clifford_q_486Q":str(486*q),"squarefree_field_radicand":field,
                      "Clifford_scale":scale})
    ode=independent_ode()
    print(json.dumps({"independent_ode":ode}),flush=True)
    result={"round":"R18","status":"Numerical candidates; no exact Hodge-point proof",
            "mpmath_version":mp.__version__,"numerical_checks":computations,
            "exact_norm_checks":exact,"independent_ode":ode,
            "all_program_checks_passed":True,"elapsed_seconds":time.perf_counter()-started,
            "limitations":["Floating point residuals do not prove exact vanishing.",
                "Rational reconstruction is a candidate selection, not a rationality theorem.",
                "No algebraic cycle or counterexample is constructed.",
                "Paths and marking are essential; the interval (0,1) exclusions do not apply."]}
    Path(__file__).with_name('r18_betti_kandidaten_ergebnis.json').write_text(
        json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('ALL_PROGRAM_CHECKS_PASSED: candidates remain unproved',flush=True)


if __name__=='__main__':
    main()
