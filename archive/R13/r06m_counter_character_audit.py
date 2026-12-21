"""Independent R08/R09 audit using actual group generators, not quotient lifts.

G is represented in the projective gauge exponent r5=0 by
(r0,r1,r2,r3,r4,r5)=(u0,u1,u2,u3,-sum(u),0).
For each coordinate pair a separate kernel basis for ri=rj is constructed.
Only exact finite arithmetic is used.  Geometry is audited separately.
"""
from itertools import product,combinations
from collections import defaultdict,Counter
import json

Z=range(6)
def g_element(u):return tuple(u)+((-sum(u))%6,0)
def g_char(a):return tuple((a[i]-a[4])%6 for i in range(4))
def dot(a,b):return sum(x*y for x,y in zip(a,b))%6
def nonzero_fermat(n):
    return [a for a in product(range(1,6),repeat=n) if sum(a)%6==0]

Gdata=defaultdict(list)
for a in nonzero_fermat(6):Gdata[g_char(a)].append(a)
pure={c for c,L in Gdata.items() if {sum(a)//6-1 for a in L}=={2}}
assert len(Gdata)==1296 and sum(map(len,Gdata.values()))==2605
assert len(pure)==750 and sum(len(Gdata[c]) for c in pure)==1170

def subgroup_generators(i,j):
    # ri-rj is a primitive Z/6-linear functional in four free variables.
    coordinate_vectors=[g_element(tuple(int(a==b) for a in range(4))) for b in range(4)]
    coeff=[(r[i]-r[j])%6 for r in coordinate_vectors]
    pivot=next(k for k,a in enumerate(coeff) if a in (1,5))
    free=[k for k in range(4) if k!=pivot]
    out=[]
    for k in free:
        u=[0]*4;u[k]=1;u[pivot]=(-coeff[k]*pow(coeff[pivot],-1,6))%6
        r=g_element(u);assert r[i]==r[j]
        out.append(r)
    assert len({tuple(sum(a*r[k] for a,r in zip(t,out))%6 for k in range(6))
                for t in product(Z,repeat=3)})==216
    return out

covered=set();allowed=defaultdict(list);pair_ranks={};missing_signatures={}
for i,j in combinations(range(6),2):
    generators=subgroup_generators(i,j)
    remaining=[k for k in range(6) if k not in (i,j)]
    smooth=set()
    for b in nonzero_fermat(5):
        smooth.add(tuple((b[0]*r[j]+sum(b[k+1]*r[a] for k,a in enumerate(remaining)))%6
                         for r in generators))
    missing=set(product(Z,repeat=3))-smooth
    assert len(smooth)==204 and len(missing)==12 and (0,0,0) not in missing
    assert {tuple(-x%6 for x in c) for c in missing}==missing
    good=[]
    for c,L in Gdata.items():
        signature=tuple(dot(L[0],r) for r in generators)
        assert all(tuple(dot(a,r) for r in generators)==signature for a in L)
        if signature in missing:
            good.append(c);covered.add(c);allowed[c].append((i,j))
    pair_ranks[str((i,j))]=sum(len(Gdata[c]) for c in good)
    assert pair_ranks[str((i,j))]==120
    missing_signatures[str((i,j))]=sorted(missing)

assert covered<=pure
assert len(covered)==540 and sum(len(Gdata[c]) for c in covered)==720
assert Counter(len(Gdata[c]) for c in covered)=={1:360,2:180}
assert Counter(len(Gdata[c]) for c in pure-covered)=={2:180,3:30}
target=g_char((1,2,3,3,4,5))
assert allowed[target]==[(2,3)]

def pattern(a):return min(tuple(sorted((x+k)%6 for x in a)) for k in Z)
patterns=defaultdict(lambda:{'characters':0,'rank':0,'covered_rank':0})
for c in pure:
    p=patterns[str(pattern(Gdata[c][0]))]
    p['characters']+=1;p['rank']+=len(Gdata[c])
    if c in covered:p['covered_rank']+=len(Gdata[c])

if __name__=='__main__':
    print(json.dumps({'G_characters':len(Gdata),'primitive_dimension':sum(map(len,Gdata.values())),
      'hodge_dimensions':dict(Counter(sum(a)//6-1 for L in Gdata.values() for a in L)),
      'pure_22_character_count':len(pure),'pure_22_dimension':sum(len(Gdata[c]) for c in pure),
      'covered_characters':len(covered),'covered_dimension':sum(len(Gdata[c]) for c in covered),
      'remaining_pure_dimension':sum(len(Gdata[c]) for c in pure-covered),
      'ranks_per_coordinate_pair':pair_ranks,'patterns':dict(sorted(patterns.items())),
      'target_allowed_pairs':allowed[target],
      'scope':'independent exact character audit; the support theorem uses the separately checked geometry'},indent=2))
