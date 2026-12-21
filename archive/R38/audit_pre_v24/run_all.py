#!/usr/bin/env python3
"""Run the five final exact verifiers, preserving their actual output."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
import json
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parent
SCRIPTS=[
    'agent_elimination/verify_equal_outer.py',
    'agent_audit/verify_equal_outer.py',
    'agent_odd/odd_dependent_certificate.py',
    'agent_audit/verify_dependent_audit.py',
    'verify_and_prepare.py',
]
(ROOT/'logs').mkdir(exist_ok=True)

def run(relative):
    started=datetime.now(timezone.utc).isoformat()
    t=time.monotonic()
    result=subprocess.run([sys.executable,str(ROOT/relative)],cwd=ROOT,
        text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    log='logs/'+relative.replace('/','__').replace('.py','.log')
    (ROOT/log).write_text(result.stdout)
    return {'script':relative,'started_utc':started,'elapsed_seconds':round(time.monotonic()-t,3),
        'exit_code':result.returncode,'log':log,'output':result.stdout}

with ThreadPoolExecutor(max_workers=5) as pool:
    results=list(pool.map(run,SCRIPTS))
success=all(item['exit_code']==0 for item in results)
(ROOT/'verification_runs.json').write_text(json.dumps({
    'research_date':'2026-12-06','status':'PASS' if success else 'FAIL',
    'meaning':'Actual final root execution of the five named programs; rerunning the same identities is not an independent mathematical discovery.',
    'runs':results},indent=2,ensure_ascii=False)+'\n')
for item in results:
    print(item['script']+': exit '+str(item['exit_code']),flush=True)
    print(item['output'].strip(),flush=True)
if not success:
    raise SystemExit(1)
