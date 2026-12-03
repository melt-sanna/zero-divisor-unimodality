from forms import quotient_counts
from itertools import combinations_with_replacement
from fractions import Fraction
import random,sys
n,w,trials=map(int,sys.argv[1:])
rng=random.Random(2)
best=0
for _ in range(trials):
    f=[[0]*n for i in range(n)]
    for i,j in combinations_with_replacement(range(n),2):
        if i!=j: f[i][j]=f[j][i]=rng.randrange(2**w)
    c=quotient_counts(n,f); a=[c[0,j] for j in range(max(b for _,b in c)+1)]
    for k in range(2,len(a)-1):
        if a[k-1]*a[k+1]>a[k]**2:
            t=2**w
            while t*a[k+1]<=a[k]: t*=2
            if t*a[k]<a[k-1]:
                print('witness',n,w,t,f,k,flush=True)
                quit()
            if not best: print("first dip", k, a[k]/a[k+1], a[k-1]/a[k],flush=True)
            best=max(best,a[k-1]*a[k+1]/a[k]**2)
print(n,w,trials,'best violation',best)

