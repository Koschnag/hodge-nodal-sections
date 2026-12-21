#!/usr/bin/env python3
import json,sympy as s,time
from pathlib import Path
ROOT=Path(__file__).parent
S,p=s.symbols('S p');loc={'S':S,'p':p}
data=json.loads((ROOT/'generic_plane_elimination.json').read_text())
G=s.sympify(data['G'],locals=loc);R=s.sympify(data['R21'],locals=loc)
rem=s.rem(R,G,S)
num=s.together(rem).as_numer_denom()[0]
allout=[]
for j,obj in enumerate(z for z in data['resultant_factors'] if z['degree']==8):
 f=s.sympify(obj['poly'],locals=loc)
 g=s.rem(G,f,p);r=s.rem(num,f,p)
 t=time.time();gb=s.groebner([g,r,f],S,p,order='lex')
 print('BRANCH',j,'seconds',time.time()-t,'degrees',[(s.degree(z,S),s.degree(z,p)) for z in gb],flush=True)
 print(*list(map(s.factor,gb)),sep='\n',flush=True)
 out={'branch':j,'octic':str(f),'G_reduced':str(g),'R_reduced':str(r),'lex_groebner':list(map(str,gb))}
 allout.append(out)
(ROOT/'generic_octic_branches.json').write_text(json.dumps(allout,indent=2)+'\n')
