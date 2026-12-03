"""Diagonal strong log-concavity for symmetric free spikes and tightened transversals."""
from functools import cache
from math import factorial
from sys import argv
from braid import center_order, partitions, symmetric_character
from signed_books import bipartitions, cycle_splits, subset_row


@cache
def graph_row(plus,minus,rank):
    """Truncation of M(K_2,n), including the full graph when rank=n+1."""
    n=sum(plus)+sum(minus)
    vals=[0]*(rank//2+1)
    # Stable transversal flats. Every selected positive cycle has two choices.
    for chosen,other,mult in cycle_splits(plus,()):
        s=sum(chosen)
        if s>=rank:
            continue
        factor=(-1)**(rank-1-s+s-len(chosen))*2**len(chosen)*mult
        for i,v in enumerate(subset_row(chosen)[:len(vals)]):
            vals[i]+=factor*v
    # Stable nonempty collections of full pages. The trace has no color sign here.
    for p,_,a in cycle_splits(plus,()):
        for m,_,b in cycle_splits(minus,()):
            s=sum(p)+sum(m)
            if s==0 or s+1>=rank:
                continue
            factor=(-1)**(rank-2-s)*a*b
            for i,v in enumerate(graph_row(p,m,s+1)[:len(vals)]):
                vals[i]+=factor*v
    return tuple(vals[min(i,rank-i)] for i in range(rank+1))


@cache
def correction(cycles):
    n=sum(cycles)
    subset=subset_row(cycles)
    def degree(i):
        i=min(i,n-i)
        return i-1 if n==2*i else i
    return tuple((-1)**(n-len(cycles))*subset[degree(i)] for i in range(n+1))


def gap(row,i,j):
    return row[i]*row[j]-row[i-1]*row[j+1]


def type_d(n):
    classes=[]
    for p,m in bipartitions(n):
        if len(m)%2:
            continue
        split=not m and all(v%2==0 for v in p)
        z=2**(len(p)+len(m))*center_order(p)*center_order(m)
        bsize=2**n*factorial(n)//z
        for eps in ((1,-1) if split else (0,)):
            count=0 if m else (2**(len(p)-1) if not split else (2**len(p) if eps==1 else 0))
            before=graph_row(p,m,n)
            c=correction(tuple(sorted(p+m,reverse=True)))
            row=[v-count*d for v,d in zip(before,c)]
            classes.append((p,m,eps,bsize//(2 if split else 1),row))
    order=2**(n-1)*factorial(n)
    assert sum(z for _,_,_,z,_ in classes)==order
    pairs=[(i,j) for i in range(1,n) for j in range(i,n) if i+j<=n]
    gs=[[z*gap(row,i,j) for _,_,_,z,row in classes] for i,j in pairs]
    tested,zero=0,0
    for lam,mu in bipartitions(n):
        if lam<mu:
            continue
        big=[sum(w*symmetric_character(mu,c)*symmetric_character(lam,d)
                 for c,d,w in cycle_splits(p,m) if sum(c)==sum(mu)) for p,m,_,_,_ in classes]
        for twist in ((-1,1) if lam==mu else (0,)):
            chi=list(big)
            if lam==mu:
                for k,(p,m,eps,_,_) in enumerate(classes):
                    delta=eps*2**len(p)*symmetric_character(lam,tuple(v//2 for v in p)) if eps else 0
                    assert (chi[k]+delta)%2==0
                    chi[k]=(chi[k]+twist*delta)//2
            assert sum(w*v*v for v,(_,_,_,w,_) in zip(chi,classes))==order
            for ij,vals in zip(pairs,gs):
                val=sum(a*b for a,b in zip(chi,vals))
                assert val%order==0
                tested+=1
                zero+=val==0
                if val<0:
                    return 'NEGATIVE',ij,(lam,mu,twist),val//order
    return tested,zero


def weight_codes(n):
    cycles=partitions(n)
    facts=factorial(n)
    chi=[[facts//center_order(g)*symmetric_character(lam,g) for g in cycles] for lam in cycles]
    data=[(graph_row(g,(),n),subset_row(g),correction(g)) for g in cycles]
    masks=0
    for mask in range(1<<(n+1)):
        if mask&(mask<<1) or mask>int(f'{mask:0{n+1}b}'[::-1],2):
            continue
        masks+=1
        rows=[]
        for before,sub,delta in data:
            cnt=sum(v for k,v in enumerate(sub) if mask>>k & 1)
            rows.append([a-cnt*b for a,b in zip(before,delta)])
        for i in range(1,n):
            for j in range(i,n-i+1):
                vals=[gap(row,i,j) for row in rows]
                for lam,character in zip(cycles,chi):
                    raw=sum(a*b for a,b in zip(character,vals))
                    assert raw%facts==0
                    if raw<0:
                        return 'NEGATIVE',mask,i,j,lam,raw//facts
    return masks


if __name__=='__main__':
    for n in range(3,1+(int(argv[1]) if len(argv)>1 else 10)):
        d=type_d(n)
        symmetric=weight_codes(n)
        print('Legs',n,'even-flip group (tests, zero)',d,'weight-code orbits',symmetric,flush=True)
        if len(d)>2 or not isinstance(symmetric,int):
            break
