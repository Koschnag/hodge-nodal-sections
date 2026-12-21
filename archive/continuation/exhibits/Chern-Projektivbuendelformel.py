"""Ordinary projective-bundle and Grassmannian check of four degree integrals.
The projectivization parametrizes lines. Calculations use exact rationals."""
from fractions import Fraction
from itertools import product
from math import factorial

def coefficients_at_integers(values):
    values=list(map(Fraction,values))
    answer=[Fraction(0)]*len(values)
    basis=[Fraction(1)]
    for j in range(len(values)):
        for k,b in enumerate(basis):
            answer[k]+=values[0]*b
        values=[b-a for a,b in zip(values,values[1:])]
        # binom(t,j+1)=binom(t,j)*(t-j)/(j+1)
        basis=[(b-a*j)/(j+1) for a,b in zip(basis+[0],[0]+basis)]
    return answer

def expansion(n,num,den):
    c=[1]+[0]*n
    for r in num:
        for i in range(n,0,-1):
            c[i]+=r*c[i-1]
    for r in den:
        for i in range(1,n+1):
            c[i]-=r*c[i-1]
    return c

def weights(k,x,y,z):
    return [i*x+(k-j-i)*y+j*z for j in range(0,k+1,2) for i in range(k-j+1)]

def push_class(x,y,z):
    w6,w4,w2=(weights(k,x,y,z) for k in (6,4,2))
    h_eval=[expansion(7,w6,[r-h for r in w4])[7] for h in range(9)]
    segre=expansion(5,[],w2)
    result=[]
    for group in range(4):
        values=[c*[z,x+y,h+2*z,2*x+2*y+h+2*z][group] for h,c in enumerate(h_eval)]
        coeff=coefficients_at_integers(values)
        result.append(sum(coeff[k]*segre[k-3] for k in range(3,9)))
    return result

# For S the degree-five pushforward polynomial on Gr(2,4) x P^1,
# take [x^3 y^2 z] (x-y) S. Homogeneity permits setting y=1.
samples=[[push_class(x,1,z) for z in range(6)] for x in range(6)]
answer=[]
for group in range(4):
    z_linear=[coefficients_at_integers([v[group] for v in row])[1] for row in samples]
    c=coefficients_at_integers(z_linear)
    answer.append(c[2]-c[3])
assert answer==[7884,24048,6768,54864],answer
print('ORDINARY_CHERN_OK',*(int(v) for v in answer))
