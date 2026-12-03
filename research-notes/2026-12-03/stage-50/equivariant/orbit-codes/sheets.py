"""Diagonal S_m on three labeled sheets: distinct orbit types can conflict."""
from blocks import *
from single import parts,table
from math import factorial
from collections import defaultdict
def independent_patterns(ts):
    # Maximal candidate selections are not enough for quadratic gaps. Enumerate all,
    # unless the number of types is large, in which case test singletons and all
    # subcollections of one prescribed 3-color class of the triangular lattice.
    if len(ts)<=10:
        for mask in range(1,1<<len(ts)):
            ids=[j for j in range(len(ts)) if mask>>j&1]
            if all(sum(abs(a-b) for a,b in zip(ts[j],ts[k]))!=2 for j in ids for k in ids if j<k):
                yield ids
    else:
        for j in range(len(ts)):yield [j]
        for color in range(3):
            sub=[i for i,(a,b,c) in enumerate(ts) if (a+2*b)%3==color]
            if len(sub)>10:
                yield sub
                continue
            for mask in range(1,1<<len(sub)):
                if mask.bit_count()>1:yield [sub[i] for i in range(len(sub)) if mask>>i&1]
def run(m,s):
    ts=[(a,b,s-a-b) for a in range(s+1) for b in range(s-a+1)]
    r=2*s
    M=np.vectorize(int,otypes=[object])(np.array(table(m).tolist(),dtype=object))
    base=[];DD=[]
    for mu in parts(m):
        base.append(uniform(tuple(sorted(mu*3)),r))
        ds=np.zeros((len(ts),r+1),dtype=object)
        dp={((0,0,0),()):1}
        for k in mu:
            dd=dp.copy()
            for (shape,cy),v in dp.items():
                if sum(shape)+k>s:continue
                for t in range(3):
                    idx=list(shape);idx[t]+=k
                    key=(tuple(idx),tuple(sorted(cy+(k,k))))
                    dd[key]=dd.get(key,0)+v
            dp=dd
        for (shape,cy),v in dp.items():
            if sum(shape)==s:ds[ts.index(shape)]+=v*corr(cy,r)
        DD.append(ds)
    base=np.array(base,dtype=object);DD=np.array(DD,dtype=object)
    ij=[(i,j) for i in range(1,r) for j in range(i,r-i+1)]
    a=[i for i,j in ij];b=[j for i,j in ij]
    def gap(y):
        return M@(y[:,a]*y[:,b]-y[:,[i-1 for i in a]]*y[:,[j+1 for j in b]])
    start=gap(base)
    # Permuting the three sheets is an isomorphism centralizing S_m.
    from itertools import permutations
    maps=[[ts.index(tuple(t[i] for i in p)) for t in ts] for p in permutations(range(3))]
    seen=set();count=0;live=np.zeros_like(start,dtype=bool)
    for ids in independent_patterns(ts):
        canon=min(tuple(sorted(p[i] for i in ids)) for p in maps)
        if canon in seen:continue
        seen.add(canon)
        vals=gap(base-DD[:,ids,:].sum(axis=1))
        assert vals.min()>=0 and all(v%factorial(m)==0 for v in vals.flat),(m,s,[ts[i] for i in ids],vals.min())
        live|=(start==0)&(vals!=0)
        count+=1
    print("sheets",m,"rank",r,"selections",count,"initial zeros",np.count_nonzero(start==0),"changed zeros",np.count_nonzero(live),flush=True)
if __name__=="__main__":
    for m,s in [(7,3),(8,3),(10,3),(14,3),(8,4),(9,5),(10,6),(13,4)]:run(m,s)
