"""Exact binary two-terminal response of planar rectangular resistor networks."""
from collections import defaultdict
from functools import cache
from itertools import product


def basis(vectors):
    rows = {}
    for value in vectors:
        for bit in sorted(rows, reverse=True):
            if value & (1<<bit):
                value ^= rows[bit]
        if value:
            bit = value.bit_length()-1
            for j in rows:
                if rows[j] & (1<<bit):
                    rows[j] ^= value
            rows[bit] = value
    return tuple(rows[k] for k in sorted(rows))


@cache
def update(space,shift,probe):
    hits = [(r&probe).bit_count()%2 for r in space]
    if not any(hits):
        return space,None
    pivot = space[hits.index(1)]
    shear = basis(r ^ (shift if h else 0) for r,h in zip(space,hits))
    replace = basis([shift]+[r ^ (pivot if h else 0) for r,h in zip(space,hits)])
    return shear,replace


def step(law,shift,probe,identity,unit,project):
    following = defaultdict(int)
    for space,w in law.items():
        shear,replace = update(space,shift,probe)
        following[space] += identity*w
        following[shear] += unit*w
        if replace is not None:
            following[replace] += project*w
    return following


@cache
def join_right(space,n):
    # All frontier voltages coincide with the final terminal. An invisible
    # solution is exactly a pure-current row combination of even parity.
    mask = (1<<n)-1
    projections = []
    for r in space:
        x = r & mask
        # quotient voltage vectors by the all-ones vector, retain one
        # terminal voltage and the total current to test invisible solutions.
        projections.append(x | (((r>>n).bit_count()%2)<<n))
    if len(basis(projections))!=n:
        return None
    span = [0]
    for r in projections:
        span += [x^r for x in span]
    possible = [(v,j) for v,j in ((0,1),(1,0),(1,1))
                if (v*mask | (j<<n)) in span]
    assert len(possible)==1
    return ((0,1),(1,0),(1,1)).index(possible[0])


def columns(n,count,weights):
    """n rows, count horizontal-edge columns; raw weights (short,open,unit)."""
    short,opened,unit = weights
    law = {tuple(1<<(n+i) for i in range(n)):1}
    for layer in range(count):
        for i in range(n):
            law = step(law,1<<i,1<<(i+n),short,unit,opened)
        result = [0,0,0]
        for space,ways in law.items():
            j = join_right(space,n)
            if j is not None:
                result[j] += ways
        yield tuple(result)
        if layer+1<count:
            for i in range(n-1):
                wire = 3<<i
                law = step(law,wire<<n,wire,opened,unit,short)


def grid(n,k):
    # Left bus is 0, right bus is the last vertex.
    right = 1+n*(k-1)
    def vertex(c,r):
        if c==0:return 0
        if c==k:return right
        return 1+(c-1)*n+r
    edges = [(vertex(c,r),vertex(c+1,r)) for c in range(k) for r in range(n)]
    edges += [(vertex(c,r),vertex(c,r+1)) for c in range(1,k) for r in range(n-1)]
    return right+1,edges


def grove_masks(nv,edges):
    trees,forests = [],[]
    for mask in range(1<<len(edges)):
        if mask.bit_count() not in (nv-2,nv-1):
            continue
        group = list(range(nv))
        for i,(a,b) in enumerate(edges):
            if mask & (1<<i):
                u,v = group[a],group[b]
                if u==v:break
                group = [u if x==v else x for x in group]
        else:
            if mask.bit_count()==nv-1:trees.append(mask)
            elif group[0]!=group[-1]:forests.append(mask)
    return trees,forests


def direct(n,k,weights):
    nv,edges=grid(n,k)
    trees,forests=grove_masks(nv,edges)
    out=[0,0,0]
    for state in product(range(3),repeat=len(edges)):
        short=sum(1<<i for i,x in enumerate(state) if x==0)
        opened=sum(1<<i for i,x in enumerate(state) if x==1)
        t,f=(sum((s&short)==short and not (s&opened) for s in family)%2
             for family in (trees,forests))
        if t or f:
            w=1
            for x in state:w*=weights[x]
            out[{(1,0):0,(0,1):1,(1,1):2}[t,f]]+=w
    return tuple(out)


if __name__=='__main__':
    for n,k in ((1,1),(1,4),(2,3),(3,2)):
        for weights in ((1,1,1),(2,3,5)):
            row=list(columns(n,k,weights))[-1]
            assert row==direct(n,k,weights),(n,k,row)
    print('binary grove check: 4 rectangles, 2 local signatures each')
    for n in range(1,6):
        for weights in ((1,1,1),(177,177,100)):
            row=list(columns(n,n,weights))[-1]
            assert row[0]==row[1]
            print('square',n,'weights',weights,'signature',row,flush=True)
