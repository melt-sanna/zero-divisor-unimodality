"""Exact cycle-of-bundles, block-product and periodic directed switch searches."""
import itertools
import math
import random
from functools import lru_cache

W = 272
X = 1 << W
rng = random.Random(580327)
counts = {}


def verify(p, n, label):
    data = p.to_bytes((p.bit_length()+7)//8,'little')
    a = [int.from_bytes(data[i:i+W//8],'little') for i in range(0,len(data),W//8)]
    assert sum(a)==1<<n
    down = False
    for u,v in zip(a,a[1:]):
        if down and v>u:
            raise RuntimeError((label,a))
        down |= u>v
    key=label[0]
    tally, largest=counts.get(key,(0,0))
    counts[key]=(tally+1,max(n,largest))


@lru_cache(None)
def factors(b):
    q=((1+X)**b-1)//X
    return q+X,q


def bundles(bs):
    u=v=1
    for b in bs:
        h,q=factors(b)
        u*=h
        v*=q
    # The difference selects at least one empty bundle.
    return (u-v)//X+X*v


def torus(w, rows, twist):
    # Each periodic row is a directed cycle crossing chosen longitudinal wires.
    identity=tuple(range(w))
    dist={identity:1}
    for row in rows:
        settings=[]
        for bits in range(1,1<<len(row)):
            selected=[j for i,j in enumerate(row) if bits>>i&1]
            settings.append(tuple(selected))
        nxt={}
        for perm, weight in dist.items():
            nxt[perm]=nxt.get(perm,0)+weight*X
            for selected in settings:
                new=list(perm)
                for j,k in zip(selected,selected[-1:]+selected[:-1]):
                    new[j]=perm[k]
                new=tuple(new)
                nxt[new]=nxt.get(new,0)+weight
        dist=nxt
    total=0
    for perm, weight in dist.items():
        remaining=set(identity)
        cycles=0
        while remaining:
            i=next(iter(remaining))
            cycles+=1
            while i in remaining:
                remaining.remove(i)
                i=twist[perm[i]]
        total+=weight*X**cycles
    return total


def torus_direct(w,rows,twist):
    # Explicitly follow directed arcs at each switch for all transition settings.
    tracks=[[] for _ in range(w)]
    across=[]
    for row in rows:
        horizontal=[]
        for lane in row:
            vertex=len(across)
            tracks[lane].append(vertex)
            horizontal.append(vertex)
            across.append(None)
        for i,u in enumerate(horizontal):
            across[u]=horizontal[(i+1)%len(horizontal)]
    assert all(tracks)
    along=[None]*len(across)
    # Input source i is joined from the output lane with twist[i] as index.
    inverse={v:i for i,v in enumerate(twist)}
    for j,tr in enumerate(tracks):
        for i,u in enumerate(tr):
            along[u]=tr[i+1] if i+1<len(tr) else tracks[inverse[j]][0]
    result=0
    for mask in range(1<<len(across)):
        visited=set()
        loops=0
        for start in range(2*len(across)):
            if start in visited:
                continue
            loops+=1
            k=start
            while k not in visited:
                visited.add(k)
                u,t=divmod(k,2)
                t^=(mask>>u)&1
                k=2*(across[u] if t else along[u])+t
        result+=X**loops
    return result


def main():
    small=[]
    for m in range(2,9):
        for bs in itertools.combinations_with_replacement(range(1,9),m):
            p=bundles(bs)
            verify(p,sum(bs),('heterogeneous',bs))
            if rng.random()<0.025:
                small.append((p,sum(bs)))
    for _ in range(12000):
        m=rng.randint(2,65)
        bs=tuple(rng.choice([1,2,3,4,8,16,32]) for _ in range(m))
        if sum(bs)>245:
            continue
        p=bundles(bs)
        verify(p,sum(bs),('large',bs))
        q,k=rng.choice(small)
        n=sum(bs)+k
        if n>250:
            continue
        # Identifying one plane vertex across blocks adds their exponents.
        verify(p*q,n,('blocks',bs,k))
        factor=(1+X)**7
        inflated=p*q*factor
        recovered,rem=divmod(inflated,factor)
        assert rem==0 and recovered==p*q
        verify(recovered,n,('contracted_bridges',bs,k))
    for w in range(2,6):
        for length in (2,3,5,8,12,18):
            for sample in range(5):
                rows=[]
                for j in range(length):
                    size=w if j==0 or sample==0 else rng.randint(1,w)
                    row=rng.sample(range(w),size) if sample else list(range(w))
                    rows.append(row)
                twist=list(range(w))
                if sample:
                    rng.shuffle(twist)
                p=torus(w,rows,twist)
                n=sum(map(len,rows))
                verify(p,n,('periodic',rows,twist))
                if n<=12:
                    assert p==torus_direct(w,rows,twist)
    print(counts)


if __name__=='__main__':
    main()
