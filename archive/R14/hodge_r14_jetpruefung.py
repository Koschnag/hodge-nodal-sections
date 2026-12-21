#!/usr/bin/env python3
"""Exact Fermat-jet certificate for the generic Dwork Hodge theorem (R14).

Standard library only. Two monomial reduction orders are compared with an
independent closed coefficient formula. The certificate records a nonzero
jet or conjugate-jet witness for every mixed Fermat eigenline.
Geometric interpretation and the countability argument are separate proofs.
"""

import argparse
import hashlib
import itertools
import json
from collections import Counter, defaultdict
from fractions import Fraction
from math import factorial
from pathlib import Path


def character(a):
    return tuple((v-a[0]) % 6 for v in a)


def pattern(a):
    return min(tuple(sorted((v+j) % 6 for v in a)) for j in range(6))


def conjugate(a):
    return tuple(6-v for v in a)


def reduce_jet(a, k, reverse=False):
    q = sum(a)//6
    exponents = [v-1+k for v in a]
    pole = q+k
    coefficient = Fraction(6)**k*Fraction(factorial(q+k-1),factorial(q-1))
    indices = list(range(6))
    if reverse:
        indices.reverse()
    while max(exponents) >= 5:
        i = next(i for i in indices if exponents[i] >= 5)
        assert pole >= 2
        if exponents[i] == 5:
            return None, Fraction(0)
        coefficient *= Fraction(exponents[i]-5,6*(pole-1))
        exponents[i] -= 6
        pole -= 1
    target = tuple(v+1 for v in exponents)
    assert sum(target) == 6*pole
    return target, coefficient


def closed_jet(a,k):
    assert 0 <= k <= 5
    shifted = [v+k for v in a]
    if 6 in shifted:
        return None,Fraction(0)
    reductions = sum(v > 6 for v in shifted)
    q = sum(a)//6
    coefficient = Fraction(6)**(k-reductions)*Fraction(
        factorial(q+k-reductions-1),factorial(q-1))
    for v in shifted:
        if v > 6:
            coefficient *= v-6
    target = tuple(v-6 if v > 6 else v for v in shifted)
    return target,coefficient


def main(certificate_path):
    groups = defaultdict(list)
    for a in itertools.product(range(1,6),repeat=6):
        if sum(a) % 6 == 0:
            groups[character(a)].append(a)
    all_lifts = set().union(*(set(v) for v in groups.values()))
    pure = {g for g,aa in groups.items() if all(sum(a) == 18 for a in aa)}
    mixed = all_lifts-set().union(*(set(groups[g]) for g in pure))
    assert len(groups) == 1296 and len(all_lifts) == 2605
    assert len(pure) == 750 and len(mixed) == 1435
    assert {conjugate(a) for a in mixed} == mixed
    seeds = sorted(a for a in all_lifts if sum(a) <= 12)
    assert len(seeds) == 427
    jet_rows = []
    best = {}
    zero_count = 0
    for a in seeds:
        assert character(a) not in pure
        for k in range(6):
            target,coefficient = reduce_jet(a,k)
            assert (target,coefficient) == reduce_jet(a,k,reverse=True)
            assert (target,coefficient) == closed_jet(a,k)
            if coefficient == 0:
                zero_count += 1
                continue
            assert coefficient > 0 and target in mixed
            assert character(target) == character(a)
            row={'source':a,'pole_order':sum(a)//6,'derivative_order':k,
                 'target_before_conjugation':target,
                 'coefficient':[coefficient.numerator,coefficient.denominator]}
            jet_rows.append(row)
            if target not in best or k < best[target]['derivative_order']:
                best[target]=row
    direct = set(best)
    assert len(direct) == 1195
    missing = mixed-direct
    assert len(missing)==240
    assert {pattern(a) for a in missing} == {(0,0,0,3,4,5)}
    assert direct | {conjugate(a) for a in direct} == mixed
    assert max(r['derivative_order'] for r in best.values()) == 4

    witnesses=[]
    for a in sorted(mixed):
        choices=[]
        if a in best:
            choices.append((best[a]['derivative_order'],False,best[a]))
        if conjugate(a) in best:
            choices.append((best[conjugate(a)]['derivative_order'],True,best[conjugate(a)]))
        order,is_conjugated,row=min(choices,key=lambda x:(x[0],x[1]))
        witnesses.append({'target_eigenline':a,'conjugated':is_conjugated,**row})
    assert len({tuple(w['target_eigenline']) for w in witnesses})==1435

    profile_counts=Counter()
    for g,aa in groups.items():
        if g in pure:
            continue
        profile=tuple(sum(sum(a)//6-1==j for a in aa) for j in range(5))
        profile_counts[(pattern(g),profile)]+=1
    assert sum(n*sum(h) for (p,h),n in profile_counts.items())==1435
    filtration=[]
    for k in range(6):
        d={t for t,row in best.items() if row['derivative_order']<=k}
        u=d | {conjugate(t) for t in d}
        filtration.append({'through_order':k,'direct_rank':len(d),
                           'rank_with_conjugates':len(u),
                           'middle_rank_with_conjugates':sum(sum(a)==18 for a in u)})
    assert filtration[4]['rank_with_conjugates']==1435
    assert filtration[4]['middle_rank_with_conjugates']==581
    summary={
        'primitive_rank':2605,'pure_rank':1170,'mixed_rank':1435,
        'F3_seed_count':427,'jet_tests':len(seeds)*6,'zero_jets':zero_count,
        'direct_jet_rank':1195,'direct_missing_rank':240,
        'direct_missing_pattern':'000345','rank_with_conjugates':1435,
        'maximum_order_needed':4,'mixed_middle_rank':581,
        'mixed_profiles':[{'pattern':''.join(map(str,p)),'hodge_profile':h,
                           'characters':n,'rank':n*sum(h)}
                          for (p,h),n in sorted(profile_counts.items())],
        'jet_filtration':filtration,
        'limits':'The conjugation coefficient on each Fermat line is only used as nonzero. No invented rational Betti coordinates and no numerical periods. The all-parameter Hodge conjecture is not proved.'
    }
    cert={**summary,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          'mixed_eigenline_witnesses':witnesses}
    Path(certificate_path).write_text(json.dumps(cert,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--certificate',default='hodge_r14_jetzertifikat.json')
    main(parser.parse_args().certificate)
