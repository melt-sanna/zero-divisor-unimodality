"""Sparse paving from unions of complete imprimitive blocks and independent orbit tightening."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"symmetry"))
from codual import wreath,poly
from itertools import product
from functools import cache
import numpy as np

@cache
def uniform(cycles,r):
    # Bivariate exterior-power trace times the sign on a stable chosen i-set.
    d={(0,0):1}
    for k in cycles:
        e=(-1)**(k-1)
        dd=d.copy()
        for (i,j),v in d.items():
            if i+j+k<=r-1:
                dd[i+k,j]=dd.get((i+k,j),0)+e*v
                dd[i,j+k]=dd.get((i,j+k),0)+e*v
        d=dd
    out=[]
    for i in range(r//2+1):
        j=r-1-i
        out.append(sum((-1)**(j-t)*d.get((i,t),0) for t in range(j+1)))
    return tuple(out[min(i,r-i)] for i in range(r+1))

@cache
def selections(classes):
    # Orbit of blocks with cycle length j and internal monodromy p:
    # selection of stable unions may include/exclude that whole orbit.
    d={(0,()):1}
    for j,p in classes:
        e=d.copy()
        for (s,cy),v in d.items():
            key=(s+j,tuple(sorted(cy+tuple(j*k for k in p))))
            e[key]=e.get(key,0)+v
        d=e
    return d

@cache
def corr(cy,r):
    p=poly(cy)
    return np.array([(-1)**(r-len(cy))*p[min(i,r-i)-(2*i==r)] for i in range(r+1)],dtype=object)
def check(types,r):
    data=[wreath(l,m) for l,m in types]
    order=np.prod([v[2] for v in data],dtype=object)
    ts=[s for s in product(*(range(m+1) for l,m in types)) if sum(x*l for x,(l,m) in zip(s,types))==r]
    if not ts:return
    M=np.array([[1]],dtype=object)
    for _,A,_ in data:M=np.kron(M,np.vectorize(int,otypes=[object])(np.array(A.tolist(),dtype=object)))
    rows=[]; dels=[]
    for classes in product(*(v[0] for v in data)):
        allcy=tuple(sorted(j*k for c in classes for j,p in c for k in p))
        rows.append(uniform(allcy,r))
        D=np.zeros((len(ts),r+1),dtype=object)
        for choice in product(*(selections(c).items() for c in classes)):
            s=tuple(x[0][0] for x in choice)
            if s in ts:
                cyc=tuple(sorted(k for x in choice for k in x[0][1]))
                D[ts.index(s)]+=np.prod([x[1] for x in choice],dtype=object)*corr(cyc,r)
        dels.append(D)
    base=np.array(rows,dtype=object);ds=np.array(dels,dtype=object)
    ij=[(i,j) for i in range(1,r) for j in range(i,r-i+1)]
    ii=[i for i,j in ij];jj=[j for i,j in ij]
    def mult(y):
        return M@(y[:,ii]*y[:,jj]-y[:,[i-1 for i in ii]]*y[:,[j+1 for j in jj]])
    raw=mult(base)
    assert raw.min()>=0 and all(v%order==0 for v in raw.flat)
    zeros=raw==0;protected=zeros&((M@(base[:,ii]*base[:,jj]))==0);activated=0;decreased=0
    for k in range(1,1<<len(ts)):
        y=base-ds[:,[a for a in range(len(ts)) if k>>a&1],:].sum(axis=1)
        val=mult(y)
        assert all(v%order==0 for v in val.flat)
        if val.min()<0:
            a,b=np.unravel_index(val.argmin(),val.shape)
            raise ValueError(types,r,k,ts,a,ij[b],val[a,b]//order)
        activated+=np.count_nonzero(zeros&(val>0))
        decreased+=np.count_nonzero(val<raw)
    print(types,"r",r,"orbits",len(ts),"irreps",M.shape[0],"zero baseline",np.count_nonzero(zeros),"support-protected",np.count_nonzero(protected),"positive activations",activated,"decreases",decreased,flush=True)
if __name__=="__main__":
    for types in [[(2,6)],[(2,7)],[(3,4)],[(4,3)],[(5,3)],[(2,3),(2,4)],[(2,3),(3,2)],[(2,4),(3,2)]]:
        n=sum(l*m for l,m in types)
        for r in range(5,n):check(types,r)

