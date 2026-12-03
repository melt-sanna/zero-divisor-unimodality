"""Mixed parity codes on spike legs, with full products of even-flip groups."""
from functools import cache
from itertools import product
from math import factorial,prod
from braid import center_order,symmetric_character
from signed_books import bipartitions,cycle_splits
from spikes import graph_row,correction


@cache
def even_data(n):
    order=2**(n-1)*factorial(n)
    classes=[]
    for p,m in bipartitions(n):
        if len(m)%2:
            continue
        split=not m and all(v%2==0 for v in p)
        z=2**(len(p)+len(m))*center_order(p)*center_order(m)
        for eps in ((1,-1) if split else (0,)):
            total=0 if m else 2**len(p)
            odd=total//2 if not split else (total if eps==-1 else 0)
            size=2*order//(z*(2 if split else 1))
            classes.append((p,m,eps,size,(total-odd,odd)))
    characters=[]
    for lam,mu in bipartitions(n):
        if lam<mu:
            continue
        for sign in ((1,-1) if lam==mu else (0,)):
            col=[]
            for p,m,eps,size,_ in classes:
                v=sum(w*symmetric_character(mu,c)*symmetric_character(lam,d)
                      for c,d,w in cycle_splits(p,m) if sum(c)==sum(mu))
                if lam==mu:
                    delta=eps*2**len(p)*symmetric_character(lam,tuple(k//2 for k in p)) if eps else 0
                    assert (v+delta)%2==0
                    v=(v+sign*delta)//2
                col.append(v)
            assert sum(cl[3]*v*v for cl,v in zip(classes,col))==order
            characters.append(col)
    assert len(classes)==len(characters)
    return classes,characters


def code_orbits(k):
    # Coordinate-bit translations correspond to flipping one chosen leg per group.
    for mask in range(1<<(1<<k)):
        words=tuple(w for w in range(1<<k) if mask>>w & 1)
        if any(w<(w^(1<<j)) and mask>>(w^(1<<j)) & 1 for w in words for j in range(k)):
            continue
        if all(mask<=sum(1<<(w^v) for w in words) for v in range(1<<k)):
            yield words


def fourier(array, tables):
    import numpy as np
    for i,tab in enumerate(tables):
        array=np.moveaxis(np.tensordot(np.array(tab,dtype=object),array,axes=(1,i)),0,i)
    return array


def inspect(sizes):
    import numpy as np
    n=sum(sizes)
    all_data=[even_data(a) for a in sizes]
    tables=[t for c,t in all_data]
    dims=tuple(len(c) for c,_ in all_data)
    boxes=list(product(*(c for c,_ in all_data)))
    base=[]; delta=[]; counts=[]; weights=[]
    for box in boxes:
        p=tuple(sorted((v for c in box for v in c[0]),reverse=True))
        m=tuple(sorted((v for c in box for v in c[1]),reverse=True))
        base.append(graph_row(p,m,n))
        delta.append(correction(p+m))
        counts.append([prod(x[4][w>>j & 1] for j,x in enumerate(box)) for w in range(1<<len(sizes))])
        weights.append(prod(x[3] for x in box))
    weights=np.array(weights,dtype=object)
    base=np.array(base,dtype=object)
    delta=np.array(delta,dtype=object)
    order=sum(weights)
    checks=zeros=orbits=0
    for words in code_orbits(len(sizes)):
        values=base-np.array([sum(c[w] for w in words) for c in counts],dtype=object)[:,None]*delta
        for i in range(1,n):
            for j in range(i,n-i+1):
                g=values[:,i]*values[:,j]-values[:,i-1]*values[:,j+1]
                result=fourier((g*weights).reshape(dims),tables)
                assert all(int(a)%order==0 for a in result.flat)
                if result.min()<0:
                    return 'NEGATIVE',words,i,j,np.unravel_index(result.argmin(),dims),result.min()//order
                checks+=result.size
                zeros+=np.count_nonzero(result==0)
        orbits+=1
    return orbits,checks,zeros


if __name__=='__main__':
    for sizes in [(3,4),(4,4),(4,6),(5,5),(3,7),(5,7),(6,6),(2,2,3),(2,3,4),(3,3,4),(4,4,4)]:
        res=inspect(sizes)
        print('Block sizes',sizes,'(code orbits, multiplicities, zeros)',res,flush=True)
        if isinstance(res[0],str):
            break
