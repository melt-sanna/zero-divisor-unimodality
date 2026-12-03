from itertools import combinations,permutations,product
from collections import Counter
from math import prod
import numpy as np
from induction import match
ms=list(match(range(6)))
vecs=[[1,12,1,5,5,85,5,8,9,5,2,9,1,8,4],[4328,5804,2720,2660,8645,0,2660,4760,1512,8645,4760,4914,0,1512,4914]]
def poly(w1,w2,ls,rs):
    interior=set(ls)|set(rs)
    ends=sorted(set(range(12))-interior)
    coeff=Counter()
    for m,a in zip(ms,w1):
        for n,b in zip(ms,w2):
            if not a*b:continue
            edges=m+tuple((i+6,j+6) for i,j in n)
            adj=dict(edges+tuple((j,i) for i,j in edges))
            wire=dict(zip(ls,rs))|dict(zip(rs,ls))
            seen=set(); pairs=[]
            for e in ends:
                if e in seen:continue
                t=e;seen.add(t)
                while adj[t] in interior:
                    t=adj[t];seen.add(t);t=wire[t];seen.add(t)
                seen.add(adj[t]);pairs.append((e,adj[t]))
            if len(seen)==12:
                for choice in product(*pairs):
                    coeff[tuple(sorted(ends.index(i) for i in choice))]+=a*b
    return coeff
def test(r,N):
    rng=np.random.default_rng(831+r)
    n=12-2*r;half=n//2
    terms=list(combinations(range(n),half))
    bulk=[]
    for label in range(N):
        ls=tuple(rng.choice(6,r,replace=False).tolist())
        rs=tuple((rng.choice(6,r,replace=False)+6).tolist())
        w1,w2=rng.integers(2,size=2).tolist()
        h=poly(vecs[w1],vecs[w2],ls,rs)
        bulk.append(([w1,w2,ls,rs],[h[m] for m in terms]))
    coeff=np.array([k[1] for k in bulk],float)
    for i,j in combinations(range(n),2):
        z=rng.integers(-5,6,(200,n))
        z[:,[i,j]]=1
        parts=[]
        for a,b in product(range(2),repeat=2):
            idx=[t for t,m in enumerate(terms) if (i in m)==a and (j in m)==b]
            vals=z[:,np.array([terms[t] for t in idx])].prod(2)
            parts.append(coeff[:,idx]@vals.T)
        gap=parts[1]*parts[2]-parts[0]*parts[3]
        if np.any(gap<0):
            sel,k=np.unravel_index(np.argmin(gap),gap.shape)
            print('violation',bulk[sel][0],i,j,z[k],gap[sel,k],flush=True)
            return
    print(r,N,'no violation',flush=True)
if __name__=='__main__':
    test(2,180);test(3,180)
