# Recovered mathematical work from December 2026

**Historical, AI-assisted, unrefereed material.** The files document several parallel approaches and their limits. An early question may have a later answer. An early assertion may have been corrected. The archive is a curated mathematical reconstruction and does not purport to contain every original record. The main research conclusions are in the [current notes](../../README.md). Nothing here establishes a general Hodge proof.

## Reading order

1. [Earlier German notes](notes/) and [scripts, formal checks and examples](exhibits/) cover algebraic surfaces, contact strata, quadrics, determinants, periods and arithmetic. The historical shorthand *Notiz* followed by a number indicates a prior research note. Internal references have been replaced by titles or local links where possible. Unlinked numbers indicate archival references without a verified matching public file. They are not independent sources.
2. The marked conic problem starts with [the surface](notes/Asymmetrische-Kegelschnittflaeche-auf-X10.md) and [birational incidence](notes/Birationale-Kegelschnittinzidenz-und-Faser-d2.md). Continue with [the Chow form](notes/Chowform-und-Randkorrektur-auf-der-markierten-Kurve.md), [the moment quotient](notes/Markierter-Momentenquotient.md), [the lower bound](notes/Chow-600-Gradbeweis.md) and [the degree interval](notes/Gradintervall.md). The degree alone cannot establish nonzero primitive invariant projection.
3. [Arithmetic reduction](pole/trace-identity-reduction.md) isolates an unproved trace identity. The [Inose experiments](inose/) and the [initial pole charts](pole/) give auxiliary calculations. These are exploratory.
4. The cube calculation has [canceled](cube/CANCELED-DOUBLE-HIGH.md), [retained](cube/RETAINED-DOUBLE.md) and [generic retained](cube/RETAINED-GENERIC.md) cases. The separate [noncube calculation](noncube/TRIPLE-NONCUBE.md) addresses a triple pole. A [follow-up](../../papers/mixed.md) treats the mixed polynomial system with its own hypotheses. None excludes arbitrary cycles.
5. The [elliptic chart](elliptic/EIGHT.md), [restricted shear test](elliptic/QUOTIENT-SHEAR.md) and [lift at a critical parameter](elliptic/TARGET-NONHESSE.md) concern an auxiliary quintic. Two tuples over the prime field at 13 give a useful local control. The invertible Jacobians do not certify a fold or the required trace on the fourfold.

## Replays

Use a fresh scratch copy of the relevant directory. Some scripts emit result files in their working directory. Scripts using Python assertions require ordinary Python without optimization. These commands start inside the indicated directory.

**exhibits** — Two independent calculations return determinant 3 and determinant 14 modulo 17 after changing coordinates. The first reports rank 600, last selected row 928 and the minor hash in [the certificate](exhibits/Chow-600-Zertifikat.json).

```sh
OPENBLAS_NUM_THREADS=1 python3 Chow-600-Quadrikprodukte.py
gp -q -f -s 192M Unabhaengige-Chow-Jets-d-Karte.gp
python3 Momentenquotient-Ruecktest.py
for file in *.v; do coqc "$file" || exit 1; done
for file in *.lean; do lean "$file" || exit 1; done
```

**cube and noncube** — Run the respective commands separately. Exact standard basis computations can take longer than the small substitution checks.

```sh
# cube
for f in verify-*.py; do python3 "$f" || exit 1; done
# noncube
python3 generate-triple.py
python3 verify-triple-all.py
python3 verify-triple-minus1.py
for f in triple-n-1-0 triple-n0-exact triple-n1-reduced-exact; do
    Singular --cpus=1 -q "$f.sing" || exit 1
done
```

**elliptic** — The saved scan files and [audit](elliptic/finite-audit.txt) can be checked directly. The second block regenerates the scans and costs more time.

```sh
python3 audit_points.py scan13-8.txt scan7-1.txt scan7-2.txt scan7-3.txt scan7-4.txt
python3 target-hensel.py
python3 verify-quotient-shear.py
```

```sh
cc -O3 -std=c17 -Wall -Wextra -Werror scan.c -o scan7
cc -O3 -std=c17 -Wall -Wextra -Werror -DPRIME=13 scan.c -o scan13
for i in 1 2 3 4; do ./scan7 "$i" | cmp - "scan7-$i.txt" || exit 1; done
./scan13 8 | cmp - scan13-8.txt
```

The listed passes were reproduced for the release, including the 605,053,800 tuples surviving the early filters in the prime-13 chart. The counts apply to the stated field and gauge. The [check inventory](../../research/plan.md) separates these finite tests from the geometric claims. Other historical scripts are supplied as research material and have not all been revalidated.
