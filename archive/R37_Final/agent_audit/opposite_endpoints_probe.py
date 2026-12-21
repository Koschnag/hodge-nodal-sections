#!/usr/bin/env python3
import sympy as s,json,time
from pathlib import Path
a,t=s.symbols('a t')
G=[1,5*a,10*a*a,10*a**3,5*a**4,a**5]
E=[1,25,90,90,25,1]
F=[1,15*t,30*t*t,-30*t**3,-15*t**4,-t**5]
u=5-3*t;v=-(a-3*t);den=a-5
pure=[s.factor(u*G[j]+v*E[j]+den*F[j])for j in range(2,6)]
prod=[s.expand(8*a*t-8*t**4-(a+t)*(1-t**4)),s.expand(20+20*a*t-(a+t)*(37-3*t*t)-24*t*t)]
print('PURE',list(map(str,pure)),flush=True)
print('PRODUCT',list(map(str,prod)),flush=True)
for name,polys in [('pure',pure),('both',pure+prod),('product',prod)]:
 start=time.time();gb=s.groebner(polys,a,t,order='lex');print(name,'time',time.time()-start,'basis',[str(s.factor(f.as_expr()))for f in gb.polys],flush=True)
Path(__file__).with_name('opposite_endpoints_probe.json').write_text(json.dumps({'variables':['a','t'],'pure':list(map(str,pure)),'product':list(map(str,prod))},indent=2)+'\n')
