"""Supplement AF. Three invariant polynomial directions and two transverse ones."""
from itertools import combinations, permutations, product

import sympy as sp

from fermat_five import check
from split_preflight import compositions, trace_table


def extension_inputs():
    from collections import Counter
    from fermat_five import bar, sub
    from plane_periods import SEED, intersection
    from split_incidence import Table
    from split_verify import tests as periods

    table = Table()
    check(all(table.adj[a][b] == 0 for a in range(3) for b in range(3, 7)),
          "no line across positive blocks")
    check([periods(t)[0] for t in SEED[:3]] == [0, 2, 2], "U derivative on seeds")

    def moves(g):
        for p in [(1, 0, 2), (0, 2, 1)]:
            yield tuple(g[3*p[j]+k] for j, k in product(range(3), repeat=2))
            yield tuple(g[3*j+p[k]] for j, k in product(range(3), repeat=2))
        yield tuple(sub[0][bar[g[i+3*j]]] for i, j in product(range(3), repeat=2))

    check(all(table.label[u] == (j+7) % 14 for t, j in table.label.items() for u in moves(t)),
          "odd generators reverse the type")
    # Positive labels 0..6 in AB order. Add 7 to negate.
    counts = {2: 1, 3: 2, 4: 1, 5: 1, 6: 1, 13: 1}
    vectors = [sp.eye(5)[:, j] for j in range(5)]
    vectors += [vectors[0]+vectors[i]-vectors[i+2] for i in (1, 2)]
    vectors += [-u for u in vectors]
    check(sum((m*vectors[j] for j, m in counts.items()), sp.zeros(5, 1)) == sp.ones(5, 1),
          "sum of average coordinates")
    check(all(len(table.by_type[j]) == 81 for j in counts) and 81*sum(counts.values()) == 567,
          "bundle multiplicities")
    selected = {t for t, j in table.label.items() if j in counts}
    check(len(selected) == 486, "distinct plane count")
    reached = {min(selected)}
    todo = list(reached)
    while todo:
        t = todo.pop()
        new = {u for u in selected-reached if intersection(t, u) == -4}
        reached.update(new)
        todo.extend(new)
    check(reached == selected, "line graph connectivity")
    edges = Counter(tuple(sorted((table.label[t], table.label[u])))
                    for t, u in combinations(sorted(selected), 2) if intersection(t, u) == -4)
    check(edges == {(2, 13): 486, (3, 4): 486, (3, 5): 486, (4, 6): 486, (6, 13): 729},
          "line counts on six types")
    print("Positive separation, two seed tests and the connected 567-term input verified.")


def main():
    extension_inputs()
    directions = [[], [], [(1,)*6]]
    for i, j in combinations(range(6), 2):
        directions[int(i//3 != j//3)].append(tuple(3*int(k in (i, j)) for k in range(6)))
    fixed = {e for e in compositions(6) if max(e) <= 4 and len({i % 3 for i in e}) == 1}
    check(fixed == set(sum(directions, [])) and len(fixed) == 16, "cube-root invariants")
    group = []
    for a, b in product(permutations(range(3)), repeat=2):
        for swap in (0, 1):
            p = tuple(i+3*swap for i in a)+tuple(j+3*(1-swap) for j in b)
            if sum(p[i] > p[j] for i, j in combinations(range(6), 2)) % 2 == 0:
                group.append(p)
    check(len(set(group)) == 36, "even subgroup")
    for d in directions:
        check({tuple(d[0][i] for i in p) for p in group} == set(d), "orbit")
    trace = trace_table()
    matrix = sp.Matrix([[sum(trace[tuple(x+y for x, y in zip(e, f))]
                             for e in a for f in b) for b in directions] for a in directions])
    i = sp.I
    check(matrix == sp.Matrix([[-9*i, 54, -3], [54, -648*i, -18*i], [-3, -18*i, i]]),
          "invariant period matrix")
    check(matrix[1:, 1:].det() == 972 and matrix.rank() == 2 and
          matrix*sp.Matrix([6*i, 0, 18]) == sp.zeros(3, 1), "transverse minor and tangent")
    print("Three invariant directions, rank two and transverse determinant 972 verified.")


if __name__ == "__main__":
    main()
