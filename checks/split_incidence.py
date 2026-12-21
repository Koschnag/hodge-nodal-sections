"""Supplement AC. Incidence constraints for reduced plane complete intersections."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product

from fermat_five import A, check
from plane_periods import SEED, intersection, orbit
from split_minimum import frames, projection


def populations(n, minus):
    # Signed numbers of the last two positive types range from -minus
    # to n+minus by the e1 and e2 equations.
    for a, b in product(range(-minus, n+minus+1), repeat=2):
        net = [n-a-b, n-a, n-b, n+a, n+b, a, b]
        for choices in combinations_with_replacement(range(7), minus):
            neg = [choices.count(j) for j in range(7)]
            pos = [i+j for i, j in zip(net, neg)]
            if min(pos) >= 0:
                yield tuple(pos+neg)


class Table:
    def __init__(self):
        graphs = set(frames())
        roots = SEED+(A[3:]+A[:3], A[6:]+A[:6])
        blocks = [orbit(t) for t in roots]
        coords, types = projection(graphs, blocks)
        vectors = [tuple(s*col) for s in (1, -1) for col in types]
        self.label = {t: vectors.index(col) for t, col in coords.items()}
        self.by_type = [sorted(t for t, j in self.label.items() if j == k) for k in range(14)]
        self.adj = [None]*14
        for block in blocks:
            t = min(block)
            j = self.label[t]
            hist = Counter(self.label[u] for u in self.near(t))
            row = tuple(hist[k] for k in range(14))
            check(self.adj[j] in (None, row) and sum(row) == 33, "uniform neighbor row")
            self.adj[j] = row
            if j % 7:
                check(sorted(block) == self.by_type[j] and row[j] == 0,
                      "one orbit, no internal edge")

    @lru_cache(None)
    def near(self, t):
        return {u for u in self.label if intersection(t, u) == -4}

    def enough(self, v, s):
        return all(not num or sum(min(bound, v[k]-int(k == j))
                                   for k, bound in enumerate(self.adj[j])) >= s
                   for j, num in enumerate(v))

    @lru_cache(None)
    def common(self, j):
        t, *others = self.by_type[j]
        return [Counter(self.label[x] for x in self.near(t) if intersection(x, u) == -4)
                for u in others]

    def overlap(self, v, s):
        for j, num in enumerate(v):
            if num < 2 or not j % 7:
                continue
            available = sum(c for c, bound in zip(v, self.adj[j]) if bound)
            best = max(sum(min(v[k], h[k]) for k in h) for h in self.common(j))
            if available+best < 2*s:
                return False
        return True

    def collision_bound(self, v, j):
        m = v[j]
        slots = sum(c for c, bound in zip(v, self.adj[j]) if bound)
        q, r = divmod(6*m, slots)
        return slots*q*(q-1)//2+r*q

    def multiple(self, v):
        for j, m in enumerate(v):
            if m < 2 or not j % 7:
                continue
            best = max(sum(min(v[k], h[k]) for k in h) for h in self.common(j))
            if self.collision_bound(v, j) > m*(m-1)//2*best:
                return False
        return True

    def six_neighbors(self, v):
        # The three surviving populations have a distinguished repeated type.
        j = 1 if v[1] == 6 else v.index(4)
        m = v[j]
        check(j % 7 != 0 and m in (4, 6), "chosen type")
        near = [{x for x in self.near(t) if v[self.label[x]]} for t in self.by_type[j]]
        weight = [[len(a & b) for b in near] for a in near]
        check(len(near) == 81 and max(weight[i][k] for i, k in combinations(range(81), 2)) == 2,
              "unrestricted overlap on eligible types")
        counts = Counter()

        def extend(fixed, candidates, budget):
            if len(fixed) == m:
                hits = Counter(x for i in fixed for x in near[i])
                cap = 0
                for k, num in enumerate(v):
                    if num and self.adj[j][k]:
                        scores = sorted((w for x, w in hits.items() if self.label[x] == k),
                                        reverse=True)
                        cap += sum(scores[:num])
                check(cap < 6*m, "multi-plane upper bound leaves a case")
                counts[cap] += 1
                return
            # The cost of a new index is its total missing overlap with fixed.
            # Future costs can only increase, so discard those above the budget.
            for i, cost in candidates:
                if cost > budget:
                    continue
                left = budget-cost
                nxt = [(k, c+2-weight[i][k]) for k, c in candidates
                       if k > i and c+2-weight[i][k] <= left]
                if len(fixed)+1+len(nxt) >= m:
                    extend(fixed+[i], nxt, left)

        extend([0], [(i, 2-weight[0][i]) for i in range(1, 81)],
               m*(m-1)-self.collision_bound(v, j))
        return sorted(counts.items())

    def four(self, v):
        # One nonmonomial type occurs four times. Fix one plane by H3.
        j = v.index(4)
        t, *others = self.by_type[j]
        check(j % 7 != 0 and len(others) == 80, "four-plane orbit")
        slots = [k for k in range(14) if v[k] and self.adj[j][k]]
        check(sum(v[k] for k in slots) == 10, "ten possible neighbors")
        near = {u: {x for x in self.near(u) if self.label[x] in slots}
                for u in self.by_type[j]}
        sizes = {(u, w): len(near[u] & near[w]) for u in near for w in near}
        stage = Counter()
        for triple in combinations(others, 3):
            fixed = (t,)+triple
            stage["all"] += 1
            if sum(sizes[u, w] for u, w in combinations(fixed, 2)) < 10:
                continue
            stage["overlap"] += 1
            hits = Counter(x for u in fixed for x in near[u])
            buckets = [[x for x in hits if self.label[x] == k] for k in slots]
            limits = [sum(sorted((hits[x] for x in bucket), reverse=True)[:v[k]])
                      for k, bucket in zip(slots, buckets)]
            check(sum(limits) <= 20, "larger upper bound needs an additional search")
            if sum(limits) < 20:
                continue
            stage["capacity"] += 1
            check(all(len(z) >= v[k] for z, k in zip(buckets, slots)), "zero-hit slot")
            families = [[c for c in combinations(z, v[k]) if sum(hits[x] for x in c) == cap]
                        for z, k, cap in zip(buckets, slots, limits)]
            for choice in product(*families):
                picked = set(sum(choice, ()))
                if not all(len(near[u] & picked) == 5 for u in fixed):
                    continue
                stage["local"] += 1
                known = picked | set(fixed)
                check(len(known) == 14, "partial configuration size")
                check(any(sum(intersection(x, u) == 0 for u in known) > 4 for x in known),
                      "disjointness bound leaves a case")
        return tuple(stage[k] for k in ("all", "overlap", "capacity", "local"))


def main():
    table = Table()
    for degree, n, s, counts in [(9, 1, 4, (124, 1, 0)), (12, 2, 4, (50, 0, 0)),
                                 (18, 2, 5, (2325, 95, 3)), (27, 5, 6, (164, 1, 0)),
                                 (27, 3, 6, (19223, 4770, 11))]:
        candidates = list(populations(n, (degree-5*n)//2))
        one = [v for v in candidates if table.enough(v, s)]
        two = [v for v in one if table.overlap(v, s)]
        check((len(candidates), len(one), len(two)) == counts, "population counts")
        print("Degree", degree, "n", n, "populations", counts)
        if degree == 27 and n == 3:
            several = [v for v in two if table.multiple(v)]
            check(len(several) == 3, "collision count")
            check(sorted(table.six_neighbors(v) for v in several) ==
                  [[(16, 60), (21, 60)], [(16, 60), (21, 60)], [(27, 6), (29, 6)]],
                  "capacity histograms")
        if degree == 18:
            check(sorted(table.four(v) for v in two) ==
                  [(82160, 2460, 0, 0), (82160, 2460, 24, 72), (82160, 2460, 24, 72)],
                  "partial configuration counts")
    print("Selected reduced plane complete-intersection exclusions verified.")


if __name__ == "__main__":
    main()
