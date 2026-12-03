"""All paving matroids invariant under the specified block-permutation group actions."""
from blocks import *
from math import prod
from itertools import combinations
def all_choices(types,r):
    ts=[]
    for s in product(*(range(m+1) for l,m in types)):
        h=sum(l*x for (l,m),x in zip(types,s))
        if h<r or all(x==m for x,(l,m) in zip(s,types)):continue
        part=[l for x,(l,m) in zip(s,types) if 0<x<m]
        if part and h-min(part)>r-2:continue
        ts.append(s)
    neighbors=[set() for _ in ts]
    for i,j in combinations(range(len(ts)),2):
        inter=sum(l*min(x,y) for x,y,(l,m) in zip(ts[i],ts[j],types))
        if inter>r-2:neighbors[i].add(j);neighbors[j].add(i)
    def extend(ids,j):
        if j==len(ts):
            if ids:yield ids
            return
        yield from extend(ids,j+1)
        if not neighbors[j].intersection(ids):yield from extend(ids+[j],j+1)
    return ts,list(extend([],0))
def run(types,r,target_only=False):
    ts,choices=all_choices(types,r)
    if not choices:return None
    data=[wreath(l,m) for l,m in types]
    order=prod(v[2] for v in data)
    A=np.array([[1]],dtype=object)
    for _,T,_ in data:A=np.kron(A,np.vectorize(int,otypes=[object])(np.array(T.tolist(),dtype=object)))
    base=[];D=[]
    for cl in product(*(d[0] for d in data)):
        cy=tuple(sorted(j*k for c in cl for j,p in c for k in p))
        base.append(uniform(cy,r))
        ds=np.zeros((len(ts),r+1),dtype=object)
        for sel in product(*(selections(c).items() for c in cl)):
            s=tuple(x[0][0] for x in sel)
            if s not in ts:continue
            mu=tuple(sorted(k for x in sel for k in x[0][1]))
            row=list(uniform(mu,r))
            if r%2==0:row[r//2]=row[r//2-1]
            ds[ts.index(s)]+=prod(x[1] for x in sel)*np.array(row,dtype=object)
        D.append(ds)
    base=np.array(base,dtype=object);D=np.array(D,dtype=object)
    pairs=[(i,j) for i in range(1,r) for j in range(i,r-i+1)]
    ia,ja=map(list,zip(*pairs))
    def inner(y):
        return A@(y[:,ia]*y[:,ja]-y[:,[i-1 for i in ia]]*y[:,[j+1 for j in ja]])
    initial=inner(base)
    assert initial.min()>=0
    absent=(A@(base[:,ia]*base[:,ja]))==0
    if target_only:
        target=list(zip(*np.nonzero((initial==0)&~absent)))
        audit=set()
        for i,j in target:
            a,b=pairs[j]
            for ids in choices:
                y=base-D[:,ids,:].sum(axis=1)
                terms=y[:,a]*y[:,b]-y[:,a-1]*y[:,b+1]
                v=int(A[i,:]@terms)
                assert v%order==0
                if v<0:
                    from single import parts
                    label=list(product(*(parts(l) for l,m in types)))[i]
                    raise ValueError(types,r,[ts[x] for x in ids],label,pairs[j],v//order)
                if v:audit.add((i,j))
        return len(choices),len(target),len(audit)
    changed=set()
    for ids in choices:
        val=inner(base-D[:,ids,:].sum(axis=1))
        assert all(v%order==0 for v in val.flat)
        if val.min()<0:
            i,j=np.unravel_index(val.argmin(),val.shape)
            raise ValueError(types,r,[ts[x] for x in ids],int(i),pairs[j],val[i,j]//order)
        for i,j in zip(*np.nonzero((initial==0)&(val>0))):
            if all(m==1 for l,m in types):
                from single import parts
                label=list(product(*(parts(l) for l,m in types)))[i]
                print("equal nonzero products changed:",types,"rank",r,"blocks",[ts[x] for x in ids],
                      "irrep",label,"indices",pairs[j],"new gap",int(val[i,j])//order,flush=True)
            changed.add((i,j))
    return len(choices),int(np.count_nonzero((initial==0)&~absent)),len(changed)
if __name__=="__main__":
    for typ in [[(3,5)],[(4,4)],[(5,3)],[(2,7)],[(2,3),(3,2)],[(2,3),(2,4)],[(3,2),(4,2)],[(2,1),(3,1),(7,1)],[(2,1),(2,1),(8,1)],[(2,1),(3,1),(9,1)],[(2,1),(4,1),(6,1)]]:
        n=sum(l*m for l,m in typ);num=sat=active=0;rs=0
        for r in range(4,n):
            res=run(typ,r)
            if res:
                rs+=1;num+=res[0];sat+=res[1];active+=res[2]
        print(typ,"tested ranks with nonuniform orbits",rs,"nonuniform families",num,"positive-product baseline zeros",sat,"activated",active,flush=True)


