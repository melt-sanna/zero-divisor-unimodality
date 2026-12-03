"""Five-vertex terminal shell; exact enumeration of all even forest exteriors on ten stubs."""
from collections import Counter
from functools import lru_cache
from itertools import product
from fractions import Fraction
from terminal_shell import matchings


owners=(0,0,1,1,2,2,3,3,3,4)
MM=list(matchings(list(range(10))))


@lru_cache(maxsize=None)
def row_edges(core):
    edges=list(core)+[(i,5+i) for i in range(4)]
    at=[[] for _ in range(9)]
    for i,(a,b) in enumerate(edges):
        at[a].append(2*i)
        at[b].append(2*i+1)
    row=[0,0,0]
    for settings in product((1,2,3),repeat=5):
        mate={}
        for ends,s in zip(at,settings):
            for i,e in enumerate(ends):
                mate[e]=ends[i^s]
        def trace(start):
            e=at[5+start][0]^1
            count=0
            while e in mate:
                e=mate[e]^1
                count+=1
            return next(i for i in range(4) if at[5+i][0]==e),count
        end,steps=trace(0)
        _,more=trace(2 if end==1 else 1)
        if more+steps==10:
            row[end-1]+=1
    return tuple(row)


def shellrow(m):
    e=[(0,4),(1,4),(2,4)]+[tuple(sorted((owners[a],owners[b]))) for a,b in m]
    return row_edges(tuple(sorted(e)))


def bits(mask):
    while mask:
        low=mask&-mask
        yield low.bit_length()-1
        mask^=low


@lru_cache(maxsize=None)
def partitions(mask,parity):
    if not mask:
        return ((),)
    root=mask&-mask
    subs=mask
    results=[]
    while subs:
        if subs&root and subs.bit_count()%2==parity:
            results.extend((subs,)+r for r in partitions(mask^subs,parity))
        subs=(subs-1)&mask
    return tuple(results)


FULL=(1<<len(MM))-1
@lru_cache(maxsize=None)
def cut(mask,cross):
    out=0
    for i,m in enumerate(MM):
        count=sum(((mask>>a)^(mask>>b))&1 for a,b in m)
        if count==cross:
            out|=1<<i
    return out


@lru_cache(maxsize=None)
def branches(mask):
    # This branch is attached by a parent edge, whose cut must carry one pair.
    # Sets are represented directly by bit vectors over all labeled matchings.
    boundary=cut(mask,1)
    if mask.bit_count()==1:
        return (boundary,)
    result=[]
    for parts in partitions(mask,1):
        if len(parts)<3:
            continue
        for children in product(*(branches(s) for s in parts)):
            val=boundary
            for child in children:
                val&=child
            result.append(val)
    return tuple(result)


def forests():
    for components in partitions(1023,0):
        menus=[]
        for comp in components:
            root=comp&-comp
            menus.append([x&cut(comp,0) for x in branches(comp^root)])
        for family in product(*menus):
            val=FULL
            for m in family:
                val&=m
            yield len(components),val


def main():
    rows=[shellrow(m) for m in MM]
    print("fixed closures",len(rows),"distinct labeled signatures",len(set(rows)),
          "minimum normalized coordinate",min(Fraction(min(r),sum(r)) for r in rows),flush=True)
    hist=Counter()
    smallest={}
    strong_min=None
    sigs=set()
    for comps,support in forests():
        assert support
        row=tuple(map(sum,zip(*(rows[i] for i in bits(support)))))
        c,b,a=sorted(row)
        strong=c*c-a*(b-c)
        frac=Fraction(strong,sum(row)**2)
        if strong_min is None or frac<strong_min[0]:
            strong_min=(frac,comps,support.bit_count(),row)
        if comps not in smallest or frac<smallest[comps][0]:
            smallest[comps]=(frac,support.bit_count(),row)
        hist[comps]+=1
        sigs.add(row)
    print("forest counts by components",dict(sorted(hist.items())),"total",sum(hist.values()),"distinct rows",len(sigs))
    print("minimum normalized strong margin by components")
    for key,val in sorted(smallest.items()):
        print(key,*val)
    print("overall",strong_min)
    assert strong_min[0]>0


if __name__=='__main__':
    main()
