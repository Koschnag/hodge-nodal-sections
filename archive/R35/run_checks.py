#!/usr/bin/env python3
"""Reproduce the six R35 mathematical certificates and next-system preparation."""
from pathlib import Path
import hashlib
import json
import platform
import subprocess
import sys
from time import perf_counter
import sympy

root=Path(__file__).resolve().parent
logs=root/'execution_logs'
logs.mkdir(exist_ok=True)
jobs=[
 ('root_transposition/verify_transposition.py','mathematical_certificate'),
 ('agent_examples/involution_certificate.py','mathematical_certificate'),
 ('agent_audit/line_plane_exclusion.py','mathematical_certificate'),
 ('theory_audit/verify_reflection_fixed_zero.py','independent_certificate'),
 ('theory_audit/verify_transposition_group.py','independent_audit'),
 ('theory_audit/verify_swapped_zero_involution.py','independent_audit'),
 ('prepare_next_test.py','preparation_only_not_solved')]
results=[]
for i,(relative,kind) in enumerate(jobs,1):
    script=root/relative
    begin=perf_counter()
    r=subprocess.run([sys.executable,str(script)],cwd=root,text=True,capture_output=True)
    elapsed=perf_counter()-begin
    log=logs/f'{i:02d}_{script.stem}.txt'
    log.write_text(r.stdout+('\nSTDERR\n'+r.stderr if r.stderr else ''))
    if relative=='agent_audit/line_plane_exclusion.py' and r.returncode==0:
        value=json.loads(r.stdout)
        (root/'agent_audit/line_plane_certificate.json').write_text(json.dumps(value,indent=2)+'\n')
    results.append({'script':relative,'kind':kind,'exit_code':r.returncode,
                    'elapsed_seconds':round(elapsed,6),
                    'script_sha256':hashlib.sha256(script.read_bytes()).hexdigest(),
                    'log':str(log.relative_to(root)),
                    'log_sha256':hashlib.sha256(log.read_bytes()).hexdigest()})
    print(f'{i}/7 {relative}: exit {r.returncode}',flush=True)
    if r.returncode:
        print(r.stdout,flush=True);print(r.stderr,flush=True)
        break
success=len(results)==len(jobs) and all(q['exit_code']==0 for q in results)
summary={'research_date':'2026-12-05','timezone':'Europe/Berlin',
         'python':platform.python_version(),'sympy':sympy.__version__,
         'all_final_checks_passed':success,
         'mathematical_programs':6,'preparation_programs':1,
         'arithmetic':'exact rational and algebraic polynomial arithmetic; no floating point proof',
         'next_system_solved':False,
         'formal_proof_assistant_used':False,'results':results}
(root/'validation_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
if not success: raise SystemExit(1)
print('ALL SIX MATHEMATICAL CERTIFICATES PASSED; NEXT SYSTEM PREPARED ONLY.')
