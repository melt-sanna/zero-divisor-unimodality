"""Exact block reduction for fixed-third-district connected equal splits.

Any bond (all edges crossing a connected bipartition) lies in one block:
any two crossing edges belong to a common cycle using paths in both sides.
Thus every off-block attached component has the side of its attachment.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import random
from winding import Grid,bits,snake,bite,districts


def components(g,s):
    while s:
        reached=s&-s
        while True:
            new=reached|(g.nb(reached)&s)
            if new==reached:break
            reached=new
        yield reached
        s^=reached


def blocks(g,s):
    time={};low={};edges=[];result=[]
    def explore(i,par):
        time[i]=low[i]=len(time)
        for j in g.neighbors[i]:
            if not (s>>j)&1 or j==par:continue
            if j not in time:
                edges.append((i,j));explore(j,i);low[i]=min(low[i],low[j])
                if low[j]>=time[i]:
                    block=0
                    while True:
                        p=edges.pop()
                        block|=(1<<p[0])|(1<<p[1])
                        if p==(i,j):break
                    result.append(block)
            elif time[j]<time[i]:
                edges.append((i,j));low[i]=min(low[i],time[j])
    explore((s&-s).bit_length()-1,-1)
    return result


def splits(g,s,stop=None,budget=500000):
    """Return distinct bipartitions or raise TimeoutError; count both sides only once."""
    if not g.connected(s):return set()
    size=s.bit_count()//2
    assert size*2==s.bit_count()
    out=set();work=0
    for block in blocks(g,s):
        mass={x:x for x in bits(block)}
        for rest in components(g,s^block):
            touch=g.nb(rest)&block
            assert touch.bit_count()==1
            mass[touch]|=rest
        root=block&-block
        def visit(p,q,prohibited,full):
            nonlocal work
            work+=1
            if work>budget:raise TimeoutError
            if full.bit_count()>size:return
            if full.bit_count()==size:
                if g.connected(block^p):out.add(min(full,s^full))
                return
            while q and (stop is None or len(out)<stop):
                x=q&-q;q^=x
                visit(p|x,q|(g.nb(x)&block&~(p|x|prohibited)),prohibited,full|mass[x])
                prohibited|=x
        visit(root,g.nb(root)&block,0,mass[root])
        if stop is not None and len(out)>=stop:break
    return out


def verify():
    g=Grid(3);ct=0
    for mask in range(1,g.all+1):
        n=mask.bit_count()
        if n%2 or not g.connected(mask):continue
        brute=set()
        for subset in combinations(bits(mask),n//2):
            a=sum(subset)
            if g.connected(a) and g.connected(mask^a):brute.add(min(a,mask^a))
        assert brute==splits(g,mask)
        ct+=1
    print("exhaustive 3x3 subgraph crosschecks",ct,flush=True)


def search(n=6,attempts=1400):
    g=Grid(n);rng=random.Random(1940+n)
    path=snake(n);cache={};stats=Counter();hard=None;example=None
    for iteration in range(attempts):
        if not iteration%12:
            for _ in range(30):bite(g,path,rng)
            state=districts(g,path)
        # Preserve opportunities to escape Hamilton-path ensemble.
        a,b,c=rng.sample(state,3)
        u=a|b
        try:
            if u not in cache:cache[u]=splits(g,u,stop=8,budget=30000)
            choices=cache[u]
        except TimeoutError:continue
        if choices:
            a=rng.choice(sorted(choices));state=tuple(sorted((c,a,u^a)))
        flags=[]
        for a,b in combinations(state,2):
            u=a|b
            if not g.connected(u):flags.append('separate')
            elif g.swap(a,b):flags.append('mobile')
            else:
                try:
                    opts=splits(g,u,stop=2,budget=120000)
                    flags.append('mobile' if len(opts)>=2 else 'unique')
                except TimeoutError:flags.append('unknown')
        stats[tuple(sorted(flags))]+=1
        if example is None and "unique" in flags:example=(state,flags)
        if 'mobile' not in flags and 'unknown' not in flags:
            print("ISOLATED",state,flags,flush=True);raise SystemExit(2)
        if hard is None or flags.count('mobile')<hard[0]:
            hard=flags.count('mobile'),state,flags
    print(n,attempts,dict(stats),hard,"unique split example",example,flush=True)


if __name__=="__main__":
    verify();search();search(9,1800);search(12,600)
