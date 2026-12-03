from signed_even_reset import Signed,matchings
from itertools import combinations
from fractions import Fraction
import numpy as np


def parse(text):
    return tuple((int(x[0]),int(x[1])) for x in text.split())


W6=parse("23 45 01 24 35 02 01 01 23 45 04 15 01 01 02 04 45 03 12 35 04 25 12 12 45 03 23 01")
W8=parse("02 13 47 56 04 15 27 36 06 15 23 47 04 16 25 37 01 23 46 57")


def unsigned(k,word):
    # Partial routing matchings on k interface wires and two left terminals.
    # Right attachment is an independent link pattern with two right terminals.
    M=matchings(tuple(range(k+2)))
    index={m:i for i,m in enumerate(M)}
    darts=[]
    for m in M:
        p=[0]*(k+2)
        for a,b in m:p[a],p[b]=b,a
        darts.append(p)
    types=[i for i,p in enumerate(darts) if p[k]<p[k+1]<k]
    n=len(types)
    values=np.zeros((len(M),n),dtype=np.int64)
    values[types,np.arange(n)]=1
    for a,b in word:
        nxt=values.copy() # straight switch
        for i,p in enumerate(darts):
            x,y=p[a],p[b]
            if x==b:
                nxt[i]+=values[i] # swap identical; a cap creates a detached circuit
                continue
            rem=[e for e in M[i] if a not in e and b not in e]
            swap=tuple(sorted(rem+[tuple(sorted((a,y))),tuple(sorted((b,x)))]))
            cap=tuple(sorted(rem+[(a,b),tuple(sorted((x,y)))]))
            nxt[index[swap]]+=values[i]
            nxt[index[cap]]+=values[i]
        values=nxt
    lo=None
    lowratio=None
    least_cross=None
    for r in types:
        right=darts[r]
        classes=[[],[],[]]
        for i,left in enumerate(darts):
            visited=0
            def path(start):
                nonlocal visited
                side=start//2
                v=k+(start%2)
                while True:
                    v=(right if side else left)[v]
                    if v>=k:
                        return 2*side+(v-k)
                    visited+=1
                    side=1-side
            end=path(0)
            path(2 if end==1 else 1)
            if visited==k:
                classes[end-1].append(i)
        a,b,c=[values[group].sum(axis=0) for group in classes]
        assert np.array_equal(b,c) and np.all(a>=b)
        least_cross=int(b.min()) if least_cross is None else min(least_cross,int(b.min()))
        for l in range(n):
            if b[l]:
                ratio=Fraction(int(a[l]),int(b[l]))
                if lowratio is None or ratio<lowratio:
                    lowratio=ratio
                    lo=(darts[types[l]],right,(int(a[l]),int(b[l]),int(c[l])))
    return n,lowratio,lo,least_cross


def check(k,word):
    model=Signed(k)
    n=len(model.basis)
    exact=model.apply(np.eye(n,dtype=np.int64),word)
    assert 3**len(word)<2**60 and not exact.any()
    print('width',k,'word:',','.join(f'{a}{b}' for a,b in word),flush=True)
    print('integer signed matrix identically zero:',n,'by',n,'gate count',len(word),flush=True)
    n,ratio,ex,least=unsigned(k,word)
    print('separated-end pairs',n*n,'minimum A/B',ratio,'minimum B',least,'witness',ex,flush=True)


if __name__=='__main__':
    check(6,W6)
    check(8,W8)
