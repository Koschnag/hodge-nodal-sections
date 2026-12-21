#!/usr/bin/env python3
"""Run the four exact R36 proof checks and reproduce the prepared next test."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import platform
import subprocess
import sys
import time
import sympy

ROOT = Path(__file__).resolve().parent
LOGS = ROOT/'execution_logs'
LOGS.mkdir(exist_ok=True)
checks = [
    ('01_structure', 'root_audit/verify_structure.py', 'proof'),
    ('02_parity', 'agent_parity/verify_parity_reduction.py', 'proof'),
    ('03_cyclotomic', 'agent_elimination/verify_cyclotomic_certificates.py', 'proof'),
    ('04_independent_audit', 'agent_literature/independent_audit.py', 'proof'),
    ('05_prepare_next_test', 'prepare_even_fixed_next_test.py', 'preparation only'),
]

def run(item):
    name, file, kind = item
    start = time.monotonic()
    p = subprocess.run([sys.executable, str(ROOT/file)], cwd=ROOT,
                       text=True, capture_output=True, timeout=180)
    log = LOGS/(name+'.txt')
    log.write_text(p.stdout+p.stderr)
    return {'name': name, 'script': file, 'kind': kind,
            'returncode': p.returncode, 'seconds': round(time.monotonic()-start, 3),
            'log': str(log.relative_to(ROOT))}

with ThreadPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(run, checks))
summary = {'status': 'PASS' if all(r['returncode']==0 for r in results) else 'FAIL',
           'python': platform.python_version(), 'sympy': sympy.__version__,
           'proof_checks': 4, 'preparation_checks': 1, 'checks': results,
           'limits': 'Exact polynomial certificate checks plus written case proofs; no formal proof assistant or external peer review. The six-variable next test is prepared only.'}
(ROOT/'validation_summary.json').write_text(json.dumps(summary, indent=2)+'\n')
print(json.dumps(summary, indent=2))
sys.exit(0 if summary['status']=='PASS' else 1)
