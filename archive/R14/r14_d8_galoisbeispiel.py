#!/usr/bin/env python3
"""Exactly 4 x 8 shifts for the degree-eight Galois counterexample.

No numerical period calculations and no search over character patterns.
The rationality conclusion is proved in r14_allgemeines_dwork_jetlemma.md.
"""

import json
from pathlib import Path

D = 8
P = 3
A = (1, 1, 3, 3, 5, 6, 6, 7)
UNITS = (1, 3, 5, 7)

assert len(A) == D and all(1 <= a < D for a in A)
assert sum(A) % D == 0

records = []
characters = set()
tested = 0
for unit in UNITS:
    character = tuple((unit * (a - A[0])) % D for a in A)
    assert character not in characters
    characters.add(character)
    shifts = []
    valid_q = []
    valid_k = []
    for k in range(D):
        b = tuple((unit * a + k) % D for a in A)
        tested += 1
        assert sum(b) % D == 0
        assert tuple((x - b[0]) % D for x in b) == character
        valid = all(b)
        entry = {"shift": k, "coordinates": b, "valid": valid}
        if valid:
            q = sum(b) // D
            assert 1 <= q <= D - 1
            entry["q"] = q
            entry["hodge_type"] = (D - 1 - q, q - 1)
            valid_q.append(q)
            valid_k.append(k)
        shifts.append(entry)
    assert len(valid_q) == 3
    is_pure = all(q == P + 1 for q in valid_q)
    assert is_pure == (unit in (1, 7))
    if not is_pure:
        assert sorted(valid_q) == [3, 4, 5]
    records.append({
        "galois_multiplier": unit,
        "normalized_G_character": character,
        "rank": len(valid_q),
        "valid_shifts": valid_k,
        "valid_q": valid_q,
        "pure_middle": is_pure,
        "all_eight_shifts": shifts,
    })

assert tested == 32 and len(characters) == 4
assert records[0]["valid_shifts"] == [0, 4, 6]
assert records[1]["valid_shifts"] == [0, 2, 4]
assert records[0]["valid_q"] == [4, 4, 4]
assert records[1]["valid_q"] == [3, 4, 5]

result = {
    "all_exact_checks_passed": True,
    "degree": D,
    "middle_hodge_index": P,
    "seed": A,
    "shifts_tested": tested,
    "distinct_galois_characters": len(characters),
    "full_orbit_complex_rank": sum(r["rank"] for r in records),
    "pure_subsum_complex_rank": sum(r["rank"] for r in records if r["pure_middle"]),
    "records": records,
    "scope": "Exact combinatorics only; rational intersection is proved by Galois projectors in the accompanying note.",
}
assert result["full_orbit_complex_rank"] == 12
assert result["pure_subsum_complex_rank"] == 6

output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({
    "all_exact_checks_passed": True,
    "shifts_tested": tested,
    "orbit": [{k: r[k] for k in ("galois_multiplier", "valid_shifts", "valid_q", "pure_middle")} for r in records],
    "output": str(output),
}, indent=2))
