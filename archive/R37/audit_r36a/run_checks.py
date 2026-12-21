#!/usr/bin/env python3
"""Reproduce the exact, bounded R36 certificates and next-system preparation."""
from pathlib import Path
import hashlib
import json
import platform
import subprocess
import sys
import sympy

base=Path(__file__).resolve().parent
scripts=[
    'agent_theory/verify_boundary_patch.py',
    'agent_elimination/e_minus_c_certificate.py',
    'agent_elimination/primitive_fifth_certificate.py',
    'agent_audit/audit_chart.py',
    'agent_theory/verify_primitive_fifth_audit.py',
    'agent_theory/verify_next_chart_scope.py',
    'prepare_next_test.py',
]
logs=base/'execution_logs'
logs.mkdir(exist_ok=True)
records=[]
for script in scripts:
    path=base/script
    result=subprocess.run([sys.executable,str(path)],cwd=base,
                          capture_output=True,text=True,timeout=60)
    log_name=script.replace('/','__').replace('.py','.log')
    (logs/log_name).write_text(result.stdout+result.stderr,encoding='utf-8')
    records.append({'script':script,'exit_code':result.returncode,
                    'script_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
                    'log':'execution_logs/'+log_name,
                    'stdout':result.stdout,'stderr':result.stderr})
    print(('PASS' if result.returncode==0 else 'FAIL')+': '+script,flush=True)
    if result.returncode:
        break
receipt={'research_date':'2026-12-05','timezone':'Europe/Berlin',
         'python':platform.python_version(),'sympy':sympy.__version__,
         'all_passed':len(records)==len(scripts) and all(r['exit_code']==0 for r in records),
         'runs':records,
         'limits':'No numerical search, no full-system Groebner computation, no Hodge proof; next six-variable system prepared only.'}
(base/'execution_receipt.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
if not receipt['all_passed']:
    raise SystemExit(1)
print('PASS: all seven local exact programs completed. See execution_receipt.json.')
