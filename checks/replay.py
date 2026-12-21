"""Replay a bounded set of exact checks. Run with plain Python 3.11+."""
from argparse import ArgumentParser
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
HISTORY = ROOT / "archive" / "continuation"


def run(*cmd, cwd=ROOT, markers=()):
    print("+", *map(str, cmd), flush=True)
    done = subprocess.run(cmd, check=True, text=True, cwd=cwd,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    for marker in markers:
        if marker not in done.stdout:
            raise RuntimeError(f"Missing {marker!r}\n{done.stdout[-1500:]}")
    print(done.stdout.strip().splitlines()[-1], flush=True)
    return done.stdout


def python(path, *args, markers=()):
    return run(sys.executable, "-B", path.name, *args, cwd=path.parent, markers=markers)


def archive():
    exhibits = HISTORY / "exhibits"
    source = exhibits / "Chow-600-Quadrikprodukte.py"
    cert = json.loads((exhibits / "Chow-600-Zertifikat.json").read_text())
    if hashlib.sha256(source.read_bytes()).hexdigest() != cert["source_sha256"]:
        raise ArithmeticError("Chow source hash mismatch")
    python(source, markers=("rank 600 last row 928", cert["minor_sha256"], "det 3"))
    run("gp", "-q", "-f", "-s", "192M", "Unabhaengige-Chow-Jets-d-Karte.gp",
        cwd=exhibits, markers=("CHOW_SQUARE_INDEPENDENT_D_CHART_OK 14",))
    run("gp", "-q", "-f", "-s", "256M", "Fano-Globalkurve.gp",
        cwd=exhibits, markers=("FANO_GLOBAL_OK",))
    run("gp", "-q", "-f", "-s", "256M", "Fano-Kreuzverhaeltnis-3.gp",
        cwd=exhibits, markers=("FANO_QQBAR_OK",))
    elliptic = HISTORY / "elliptic"
    files = sorted(p.name for p in elliptic.glob("scan*.txt"))
    if len(files) != 5:
        raise ArithmeticError("Expected five saved prime-field scans")
    audit = python(elliptic / "audit_points.py", *files)
    if audit != (elliptic / "finite-audit.txt").read_text():
        raise ArithmeticError("Prime-field audit differs from saved output")
    python(elliptic / "target-hensel.py", markers=("NON_PHASE_TARGET_CURVE_HENSEL_CERTIFIED",))


def conic():
    with TemporaryDirectory() as work:
        binary = Path(work)/"conic_rank"
        subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3",
                        "-Wall", "-Wextra", str(HERE/"conic_rank.cpp"),
                        "-lflint", "-lgmp", "-o", str(binary)], check=True)
        run("./conic_rank", cwd=work, markers=("Four conic character spaces verified.",))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="include contact orbits, Notes I–IV, full matrix and C17 check")
    parser.add_argument("--archive", action="store_true", help="add selected archived checks, needs PARI/GP")
    parser.add_argument("--family", action="store_true", help="include the full polynomial family check (C17, GMP)")
    parser.add_argument("--conic", action="store_true", help="add four jet ranks (C++17, FLINT 3)")
    parser.add_argument("--dihedral", action="store_true", help="add AA (Singular and PARI/GP)")
    parser.add_argument("--surface", action="store_true", help="explicit sextic surfaces and plane tests (Singular)")
    parser.add_argument("--catalog", action="store_true", help="regenerate the 42 cubic nets in AD")
    parser.add_argument("--lean", action="store_true", help="also use the selected Lean 4 toolchain")
    args = parser.parse_args()
    for name in ("residual", "residual_counts", "invariant", "fermat", "mixed",
                 "quartic", "frobenius_obstruction", "tensor_reduction", "odd_tensors",
                 "fermat_five", "five_period", "conic_sign", "four_symmetry", "plane_periods",
                 "pair_periods", "central_guard", "plane_contacts", "critical_periods",
                 "horizontal", "split_planes", "hodge_germ", "split_lines", "line_exclusion",
                 "gram_witness", "dihedral_start", "split_preflight", "split_minimum", "split_incidence",
                 "split_verify", "bundle_test", "extension_bounds",
                 "orbit_euler", "split_transfer", "fermat_transfer", "line_jets",
                 "plane_motion", "plane_obstruction", "rational_primitive",
                 "sextic_primitive", "marked_residue", "nodal_pole_bound",
                 "coupled_nodes", "coupled_jets", "collision_model",
                 "nodal_quadric", "nodal_rank", "cover_defect", "hodge_inverse",
                 "moving_class", "marked_bundle", "genus_two_pencil", "marked_circuits",
                 "elliptic_rank", "marked_obstruction", "period_square",
                 "three_summands", "fermat_sum", "nodal_sums",
                 "nodal_separator", "coordinate_section", "ci_projection", "ci_trace",
                 "invariant_lattice", "averaged_triples", "smoothing_twists", "split_conic"):
        python(HERE / (name+".py"))
    if args.full:
        python(HERE / "contact_orbits.py", markers=("13 normal subgroups verified.",))
        python(HERE / "dwork.py")
        python(HERE / "relations.py", markers=("2048 cases",))
        python(HERE / "Hodge_Rangtest.py")
        python(HERE / "Hodge_X10_Pruefung.py", "--alle-bloecke",
               markers=("15504 von 15504",))
        with TemporaryDirectory() as work:
            binary = Path(work)/"unitary_pairs"
            subprocess.run(["cc", "-std=c17", "-O3", "-Wall", "-Wextra", "-Werror",
                            str(HERE/"unitary_pairs.c"), "-o", str(binary)], check=True)
            run("./unitary_pairs", cwd=work, markers=("Unitary column-pair obstruction verified.",))
    if args.archive:
        archive()
    if args.family:
        python(HERE / "three_parameters.py", markers=("307 polynomial identities", "915366 coefficient positions"))
    if args.conic:
        conic()
    if args.dihedral:
        python(HERE / "dihedral_exclusion.py", markers=("Prime 839,", "Prime 3329,",
                                                        "cross determinants verified."))
    if args.surface:
        python(HERE / "split_surface.py", markers=("Both degree-84 signs", "D_5 = 216.", "Projected square 456"))
        python(HERE / "half_surface.py", markers=("Both degree-54 signs", "D_5 = 108", "605352 eta^2 verified."))
    if args.catalog:
        python(HERE / "split_catalog.py", markers=("All 42 split cubic complete-intersection orbits reproduced.",))
    if args.lean:
        for name in ("Patterns.lean", "Residual.lean", "TwoPrimes.lean", "FiveBounds.lean"):
            output = run("lean", name, cwd=HERE)
            if "sorryAx" in output or "declaration uses 'sorry'" in output:
                raise ArithmeticError("Incomplete Lean proof")
    print("Selected finite checks passed. Geometric proofs require separate review.")


if __name__ == "__main__":
    main()
