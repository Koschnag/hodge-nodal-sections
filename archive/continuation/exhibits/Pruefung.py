"""Exact checks for the Dwork sextic. Python 3; traces additionally use PARI/GP."""
import argparse
import ast
import itertools
import json
import subprocess
from collections import Counter


def cycles_of(perm):
    seen = set()
    cycles = []
    for first in range(6):
        if first in seen:
            continue
        cycle = []
        i = first
        while i not in seen:
            seen.add(i)
            cycle.append(i)
            i = perm[i]
        cycles.append(cycle)
    return cycles


def fixed_subspaces():
    # Projectivize by setting d_5=0. Four independent exponents and product one.
    phases = [v + ((-sum(v)) % 6, 0) for v in itertools.product(range(6), repeat=4)]
    spaces = {4: set(), 5: set()}
    involution_spaces = {4: set(), 5: set()}
    for perm in itertools.permutations(range(6)):
        cycles = cycles_of(perm)
        if len(cycles) < 4:
            continue
        perm_square_is_id = all(perm[perm[i]] == i for i in range(6))
        for d in phases:
            sums = [sum(d[i] for i in c) % 6 for c in cycles]
            is_involution = perm_square_is_id and len({(d[i] + d[perm[i]]) % 6 for i in range(6)}) == 1
            for exponent in range(6):
                support = [c for c, s in zip(cycles, sums) if exponent * len(c) % 6 == s]
                if len(support) not in spaces:
                    continue
                blocks = []
                for cycle in support:
                    phase = 0
                    coordinates = []
                    for i in cycle:
                        coordinates.append((i, phase))
                        phase = (phase + exponent - d[i]) % 6
                    assert phase == 0
                    blocks.append(tuple(sorted(coordinates)))
                key = tuple(sorted(blocks))
                spaces[len(support)].add(key)
                if is_involution:
                    involution_spaces[len(support)].add(key)
    def shapes(s):
        return dict(sorted(Counter("+".join(map(str, sorted(map(len, blocks), reverse=True))) for blocks in s).items()))
    assert shapes(spaces[4]) == {"1+1+1+1": 15, "2+2+1+1": 1620, "3+1+1+1": 720}
    assert shapes(involution_spaces[4]) == {"1+1+1+1": 15, "2+2+1+1": 1620}
    assert len(spaces[5]) == len(involution_spaces[5]) == 90
    return {"field": "C", "group_order_projective": 720 * 6**4,
            "all_P3_by_nonzero_coordinate_blocks": shapes(spaces[4]),
            "involution_P3_by_nonzero_coordinate_blocks": shapes(involution_spaces[4]),
            "all_P4": len(spaces[5]), "involution_P4": len(involution_spaces[5])}


def direct_count(p, degree, k):
    # F_p or F_p[u]/(u^2-d), represented by a+p*b. Independent of PARI.
    q = p**degree
    d = next(n for n in range(2, p) if pow(n, (p-1)//2, p) == p-1)
    def field_sum(x, y):
        return (x % p + y % p) % p + p * ((x // p + y // p) % p)
    def field_product(x, y):
        a, b = x % p, x // p
        c, e = y % p, y // p
        return (a*c + d*b*e) % p + p * ((a*e+b*c) % p)
    sums = [[field_sum(x, y) for y in range(q)] for x in range(q)]
    products = [[field_product(x, y) for y in range(q)] for x in range(q)]
    hist = [[0] * q for _ in range(q)]
    nonzero = range(1, q)
    for x in nonzero:
        for y in nonzero:
            add_row = sums[sums[x][y]]
            product_row = products[products[x][y]]
            for z in nonzero:
                hist[add_row[z]][product_row[z]] += 1
    assert sum(map(sum, hist)) == (q-1)**3
    inverse = [0] + [products[x].index(1) for x in nonzero]
    count = 0
    for s, row in enumerate(hist):
        complement = hist[sums[s].index(k % p)]
        count += sum(row[b] * complement[inverse[b]] for b in nonzero)
    return {"p": p, "f": degree, "q": q, "k": k, "N_q": str(count),
            "T_q": str(count - ((q-1)**5 + 1)//q)}


def mul_polys(a, b):
    product = [0] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            product[i+j] += x*y
    return product


def hasse(p, k):
    factorial = [1]
    for j in range(1, p):
        factorial.append(factorial[-1]*j % p)
    z = pow(pow(k, -1, p), 6, p)
    return sum(factorial[6*j] * pow(factorial[j], -6, p) * pow(z, j, p)
               for j in range((p-1)//6+1)) % p


def pari_traces(gp):
    primes = [11, 13, 17, 23, 53, 83, 101, 103, 107, 109, 113, 149, 1913]
    cases = [(p, 10, "(5/3)^6") for p in primes] + [(11, 10, "(3/5)^6"), (137, 13, "(13/6)^6")]
    prelude = "default(parisizemax,850000000);\nH=hgminit([1/6,1/3,1/2,2/3,5/6]);\n"
    commands = [f'print(Vecrev(hgmeulerfactor(H,{t},{p})));' for p,k,t in cases]
    proc = subprocess.run([gp, "-q", "-f", "-s", "250000000"],
                          input=prelude+"\n".join(commands)+"\nquit\n", text=True,
                          capture_output=True, timeout=220, check=True)
    records = [ast.literal_eval(line.strip()) for line in proc.stdout.splitlines() if line.strip()]
    if len(records) != len(cases):
        raise RuntimeError("Incomplete PARI output: "+proc.stderr[-900:])
    rows = []
    for (p, k, parameter), coeff in zip(cases, records):
        assert len(coeff) == 6 and coeff[0] == 1
        a = -coeff[1]
        b2 = a*a-2*coeff[2]
        s = p*p
        expected = mul_polys(mul_polys([1,-s],[1,-s]), mul_polys([1,s],[1,-(a-s),s*s]))
        row = {"p": p, "k": k, "pari_t": parameter, "T1": str(a), "T2": str(b2),
               "P_ascending": list(map(str, coeff)), "C": str(coeff[2] - s*a + s*s),
               "whole_predicted_shape": coeff == expected}
        if parameter != "(3/5)^6":
            disc_char = pow((k**6-6**6) % p, (p-1)//2, p)
            assert disc_char in (1, p-1)
            row["det_character"] = 1 if disc_char == 1 else -1
            assert coeff[5] == -row["det_character"] * p**10
            row["hasse_witt"] = hasse(p,k)
            assert row["hasse_witt"] == a % p
        rows.append(row)
    for row in rows:
        if row.get("det_character") == -1:
            assert row["whole_predicted_shape"] == (int(row["C"]) == 0)
    return {"pari_version": subprocess.check_output([gp,"--version-short"], text=True).strip(),
            "format": "Polynomial coefficients in increasing order; large integers stored as decimal strings.",
            "cases": rows}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("part", choices=["geometry", "count", "traces"])
    parser.add_argument("--gp", default="gp")
    args = parser.parse_args()
    if args.part == "geometry":
        result = fixed_subspaces()
    elif args.part == "count":
        result = [direct_count(p, f, 10) for p in (11, 17) for f in (1, 2)]
    else:
        result = pari_traces(args.gp)
    print(json.dumps(result, indent=2, sort_keys=True))
