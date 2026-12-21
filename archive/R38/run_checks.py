#!/usr/bin/env python3
"""Run the four final R38 verifiers, preserving actual outputs and status."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
import json
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parent
SCRIPTS=[
    'general_pivot/verify_general_pivot.py',
    'general_audit/verify_wronskian_cover.py',
    'general_geometry/verify_wronskian_geometry.py',
    'prepare_general_test.py',
]
(ROOT/'final_checks').mkdir(exist_ok=True)

def run(relative):
    started=datetime.now(timezone.utc).isoformat()
    begin=time.monotonic()
    result=subprocess.run([sys.executable,str(ROOT/relative)],cwd=ROOT,
        text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    log='final_checks/'+relative.replace('/','__').replace('.py','.log')
    (ROOT/log).write_text(result.stdout)
    return {'script':relative,'started_utc':started,'elapsed_seconds':round(time.monotonic()-begin,3),
        'exit_code':result.returncode,'log':log,'output':result.stdout}

with ThreadPoolExecutor(max_workers=4) as pool:
    results=list(pool.map(run,SCRIPTS))
success=all(item['exit_code']==0 for item in results)
(ROOT/'verification_summary.json').write_text(json.dumps({
    'research_date':'2026-12-06','status':'PASS' if success else 'FAIL',
    'meaning':'Actual final root execution of the four R38 programs. The algebraic checks support the written proof; duplicate checks are not independent mathematical discoveries.',
    'runs':results},indent=2,ensure_ascii=False)+'\n')
for item in results:
    print(item['script']+': exit '+str(item['exit_code']),flush=True)
    print(item['output'].strip(),flush=True)
if not success: raise SystemExit(1)
