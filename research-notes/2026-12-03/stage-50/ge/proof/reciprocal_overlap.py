from itertools import product
from collections import Counter
from random import Random


def signatures(n,edges):
    edges_at=[[] for _ in range(n+4)]
    for i,(a,b) in enumerate(edges):
        edges_at[a].append(2*i)
        edges_at[b].append(2*i+1)
    port=[e[0] for e in edges_at[n:]]
    vertex=[i for i in range(2*len(edges))]
    position=[0]*len(vertex)
    for v,ends in enumerate(edges_at):
        for j,i in enumerate(ends):
            vertex[i]=v
            position[i]=j
    table=[[] for _ in range(3)]
    for choices in product((1,2,3),repeat=n):
        def trace(start):
            p=port[start]^1
            steps=0
            while vertex[p]<n:
                v=vertex[p]
                p=edges_at[v][position[p]^choices[v]]^1
                steps+=1
            return vertex[p]-n,steps
        end,s=trace(0)
        _,t=trace(2 if end==1 else 1)
        if s+t==2*n:
            # ternary switches packed as two bit planes
            bits=sum(((x&1)<<i)+((x>>1)<<(n+i)) for i,x in enumerate(choices))
            table[end-1].append(bits)
    return table


def scan():
    rng=Random(481)
    found=set()
    tested=Counter()
    masks_tested=0
    worst=1.0
    for n in range(1,8):
        for trial in range(60):
            stubs=[v for v in range(n) for _ in range(4)]
            rng.shuffle(stubs)
            edges=[(v,n+i) for i,v in enumerate(stubs[:4])]
            edges.extend(zip(stubs[4::2],stubs[5::2]))
            rows=signatures(n,edges)
            if not all(rows):
                continue
            tested[n]+=1
            mask=(1<<n)-1
            counts=[Counter(),Counter(),Counter()]
            for row,(i,j) in zip(counts,[(0,1),(0,2),(1,2)]):
                for a in rows[i]:
                    for b in rows[j]:
                        d=a^b
                        row[(d|(d>>n))&mask]+=1
            for mode in ('position','number'):
                hist=counts
                if mode=='number':
                    hist=[]
                    for sub in counts:
                        values=Counter()
                        for k,x in sub.items():
                            values[k.bit_count()]+=x
                        hist.append(values)
                for key in set().union(*hist):
                    val=[sub[key] for sub in hist]
                    if mode=="position":
                        masks_tested+=1
                        worst=min(worst,(sum(val)-max(val))/max(val))
                    if 2*max(val)>sum(val) and mode not in found:
                        print(mode,'n',n,'edges',edges,'routing counts',list(map(len,rows)),'key',key,'two-replica products',val,flush=True)
                        found.add(mode)
            if len(found)==2:return
    print("positive graphs by n",dict(tested),"occupied disagreement masks",masks_tested,"minimum ratio of other two to largest",worst,"failed refinements",sorted(found))

def marked_scan():
    # At small sizes enumerate every marked default on each sampled graph.
    import numpy as np
    rng=Random(89)
    graphs=0
    settings=0
    tight=0
    for n in range(2,11):
        mask=(1<<n)-1
        for trial in range(25):
            stubs=[v for v in range(n) for _ in range(4)]
            rng.shuffle(stubs)
            edges=[(v,n+i) for i,v in enumerate(stubs[:4])]
            edges.extend(zip(stubs[4::2],stubs[5::2]))
            rows=[np.array(row,dtype=np.int64) for row in signatures(n,edges)]
            if any(len(row)==0 for row in rows):
                continue
            graphs+=1
            marked=(product((1,2,3),repeat=n) if n<=5 else
                    ([rng.choice((1,2,3)) for _ in range(n)] for _ in range(150)))
            for words in marked:
                default=sum(((x&1)<<i)+((x>>1)<<(n+i)) for i,x in enumerate(words))
                h=[np.bincount(((row^default)|((row^default)>>n))&mask,minlength=1<<n)
                   for row in rows]
                counts=[int(h[i]@h[j][::-1]) for i,j in ((0,1),(0,2),(1,2))]
                assert 2*max(counts)<=sum(counts),(edges,words,counts)
                tight+=int(max(counts)>0 and 2*max(counts)==sum(counts))
                settings+=1
    print("marked strata checked",settings,"graphs",graphs,"nonzero equality cases",tight)


def obstruction():
    edges=[(1,2),(1,3),(0,4),(0,5),(0,1),(0,1)]
    default=13
    rows=signatures(2,edges)
    hist=[Counter(((x^default)|((x^default)>>2))&3 for x in row) for row in rows]
    assert [len(row) for row in rows]==[4,2,2]
    assert [h[0] for h in hist]==[0,0,1]
    assert [h[3] for h in hist]==[2,0,1]
    print("two-vertex obstruction confirmed")


if __name__=='__main__':
    scan()
    marked_scan()
    obstruction()
