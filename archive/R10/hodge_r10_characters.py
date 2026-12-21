from itertools import product, permutations
from collections import Counter
M=6
mod=lambda t:tuple(x%M for x in t)
# K' exponents (A,B,C); x=(A,B+C-A,B,C,-2(B+C),0)
# H kernel A=B, parameters (B,C)
def res(a):return mod((a[0]-a[1],a[1]+a[2]-2*a[4],a[1]+a[3]-2*a[4]))
def hres(r):return mod((r[0]+r[1],r[2]))
S=[a for a in product(range(1,6),repeat=4) if sum(a)%6==0]
C=[a for a in product(range(1,6),repeat=3) if sum(a)%6==0]
H2=Counter(mod((u-2*w,v-2*w)) for u,v,w,z in S)
K0=Counter(mod((-v,u+v-2*w,v-2*w)) for u,v,w,z in S)
Kinf=Counter(mod((u,-2*w,v-2*w)) for u,v,w,z in S)
# cone u absent, then cone v absent; H^3 = H^1 curve(-1)
CA=Counter(mod((-2*w,v-2*w)) for v,w,z in C)
CB=Counter(mod((u-2*w,-2*w)) for u,w,z in C)
E={mod((0,2*k,2*k)) for k in range(6)}
# Euler contributions from 3 trivial even cohomology on surface/cone (cancel globally for nontrivial)
def euler(r):
 h=hres(r)
 return -2*(H2[h]+3*(h==(0,0)))+K0[r]+Kinf[r]+6*(r==(0,0,0))+3*(h==(0,0))-CA[h]+3*(h==(0,0))-CB[h]
chars=list(product(range(6),repeat=3))
missing={r for r in chars if r not in E and euler(r)==0}
assert all(euler(r)<=0 for r in chars if r not in E)
print('H2 generic primitive rank',len(S),'H1 curve rank',len(C))
print('Euler sum',sum(map(euler,chars)),'E',sorted(E),'Euler on E',[(r,euler(r)) for r in sorted(E)])
print('missing outside E:',len(missing),sorted(missing))
# canonical G characters modulo common shift, normalize last entry zero
G=[a+(0,) for a in product(range(6),repeat=5) if sum(a)%6==0]
def lifts(a):return [mod(x+k for x in a) for k in range(6) if all((x+k)%6 for x in a)]
def pattern(a):return min(tuple(sorted(mod(x+k for x in a))) for k in range(6))
pairings=list(permutations(range(6)))
for pat in [(0,0,1,3,3,5),(0,0,2,2,4,4),(0,0,1,2,4,5),(0,0,1,3,4,4)]:
 aa=[a for a in G if pattern(a)==pat]
 counts=Counter(sum(res(tuple(a[i] for i in p)) in missing for p in pairings) for a in aa)
 print(pat,'G chars',len(aa),'coverage',counts,'rank covered',sum(len(lifts(a)) for a in aa if any(res(tuple(a[i] for i in p)) in missing for p in pairings)))
 print('restrictions example:',Counter((res(p),euler(res(p))) for p in set(permutations(pat)) if res(p) in missing))
# Independent route: compute traces from fixed loci directly, then exact Fourier
# transform using Z[zeta_6] = Z[t]/(t^2-t+1). No Fermat character enumeration here.
root=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
def fermat_euler(m):return m+((-5)**m-1)//6
def fixed_fermat(weights):return sum(fermat_euler(n) for n in Counter(mod(weights)).values())
def fixed_cone(weights):
 return 1+fixed_fermat(weights)
def trace(g):
 a,b,c=g; w=-2*(b+c)
 if a!=b:
  return fixed_fermat((b,b+c-a,w,0))+fixed_fermat((a,c,w,0))
 return -10*fixed_fermat((b,c,w,0))+6*fixed_cone((c,w,0))+6*fixed_cone((b,w,0))
for r in chars:
 X=Y=0
 for g in chars:
  x,y=root[-sum(i*j for i,j in zip(r,g))%6]
  T=trace(g); X+=x*T;Y+=y*T
 assert Y==0 and X==216*euler(r),(r,X,Y,euler(r))
assert all(euler(r)<0 for r in chars)
print('Independent fixed-point Fourier verification: 216/216 exact matches')
print('Euler multiplicity distribution:',sorted(Counter(map(euler,chars)).items()))
print('Euler min,max:',min(map(euler,chars)),max(map(euler,chars)))
# Leray proof in accompanying report gives H^2=H^4=2 trivial, H^1=H^5=0.
h3={r: -euler(r)+6*(r==(0,0,0)) for r in chars}
assert sum(h3.values())==1290 and min(h3.values())==2
print('H3 rank',sum(h3.values()),'multiplicity distribution',sorted(Counter(h3.values()).items()))
