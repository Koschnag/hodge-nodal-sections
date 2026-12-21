#!/usr/bin/env python3
"""Generate exact QQ certificates for the h=-d, B=2 reduction."""
import json,time
from pathlib import Path
import sympy as s
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
ROOT=Path(__file__).parent
R,aa,tt=ring('a,t',QQ,order='grevlex')
def certificate(generators, target):
    n = len(generators)
    G = []
    V = []
    pairs = set()
    done = 0

    def add(p, rep):
        if G:
            qs, p = p.div(G)
            rep = [ri - sum((q * vi[j] for q, vi in zip(qs, V)), R.zero) for j, ri in enumerate(rep)]
        if not p:
            return
        lc = p.LC
        p = p / lc
        rep = [ri / lc for ri in rep]
        i = len(G)
        G.append(p)
        V.append(rep)
        for j in range(i):
            pairs.add((j, i))

    def get():
        if not G:
            return None
        qs, rem = target.div(G)
        if rem:
            return None
        return [sum((q * vi[j] for q, vi in zip(qs, V)), R.zero) for j in range(n)]
    for i, p in enumerate(generators):
        rep = [R.zero for j in range(n)]
        rep[i] = R.one
        add(p, rep)
        ans = get()
        if ans is not None:
            return (ans, len(G), done)
    while pairs:
        pair = min(pairs, key=lambda ij: (sum(tuple((max(a, b) for a, b in zip(G[ij[0]].LM, G[ij[1]].LM)))), ij))
        pairs.remove(pair)
        i, j = pair
        gi, gj = (G[i], G[j])
        li, lj = (gi.LM, gj.LM)
        if all((min(a, b) == 0 for a, b in zip(li, lj))):
            continue
        lcm = tuple((max(a, b) for a, b in zip(li, lj)))
        qi = R.from_dict({tuple((a - b for a, b in zip(lcm, li))): 1 / gi.LC})
        qj = R.from_dict({tuple((a - b for a, b in zip(lcm, lj))): 1 / gj.LC})
        p = qi * gi - qj * gj
        rep = [qi * vi - qj * vj for vi, vj in zip(V[i], V[j])]
        add(p, rep)
        done += 1
        ans = get()
        if ans is not None:
            return (ans, len(G), done)
    raise RuntimeError('Target not in generated ideal')

data=json.loads((ROOT/'opposite_endpoints_probe.json').read_text())
for name,source,target in [('pure',data['pure'],aa-3*tt),('unit',data['pure']+data['product'],R.one)]:
 gen=[R.from_expr(s.sympify(v))for v in source]
 start=time.time();rep,nb,np=certificate(gen,target)
 assert sum((u*f for u,f in zip(rep,gen)),R.zero)==target
 out={'target':str(target),'generators':list(map(str,gen)),'multipliers':list(map(str,rep)),'variables':['a','t'],'coefficient_field':'QQ','basis_count':nb,'pairs':np,'seconds':time.time()-start,'terms':sum(len(v)for v in rep)}
 (ROOT/f'opposite_endpoints_{name}_bezout.json').write_text(json.dumps(out,indent=2)+'\n')
 print(name,'CERTIFIED',nb,np,out['terms'],round(out['seconds'],3),flush=True)
