"""Supplement AD. Cross-check all group transforms without the 96-case shortcut."""
from collections import Counter
import json
from pathlib import Path

import numpy as np

from fermat_five import check, mul
from split_catalog import G, group_table
from split_verify import tests


def main():
    index, product, inverse, conjugate = group_table()
    rows = json.loads(Path(__file__).with_name("split_cubics.json").read_text())
    # Physical graph matrices are i*g. The place of AD has i = 2.
    values = np.array([tests(tuple(mul[2][v] for v in g)) for g in G], dtype=np.int16)
    digits = np.column_stack([values % 5, values//5])
    hist = Counter()
    total = 0
    for record in rows:
        vi = np.array([index[tuple(t)] for t in record["graphs"]])
        normalized = product[inverse[vi, None], vi]
        table = np.sort(conjugate[:, normalized].reshape(-1, 27), axis=1)
        stabilizer = int(np.count_nonzero(np.all(table == np.sort(vi), axis=1)))
        check(stabilizer and (1296*216) % stabilizer == 0, "effective stabilizer")
        hist[stabilizer] += 1
        for start in range(0, len(G), 72):
            batch = product[start:start+72, conjugate[:, vi]]
            check(batch.shape == (72, 216, 27), "action batch")
            # Sum each prime-field component separately. The maximum is 27*4.
            sums = digits[batch].sum(axis=2, dtype=np.int16) % 5
            check(not np.any(np.all(sums == 0, axis=2)), "zero triple")
            total += sums.shape[0]*sums.shape[1]
    check(hist == {1: 3, 3: 11, 6: 4, 9: 17, 18: 2, 27: 2, 54: 2, 1458: 1},
          "orbit stabilizer counts")
    check(total == 11757312 and sum(c*1296*216//s for s, c in hist.items()) == 2644032,
          "total group transforms and distinct unions")
    print("All 11757312 group transforms and the count of 2644032 distinct unions verified.")


if __name__ == "__main__":
    main()
