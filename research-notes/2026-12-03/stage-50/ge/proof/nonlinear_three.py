"""Endpoint-block certificates for ordinary three-strand strips with no equal neighbors."""
from itertools import product
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'explore'))
from brauer_three import matching,vertical,cap,follow,edges,mult
from itertools import permutations


P=[vertical(p) for p in permutations(range(3))]
I=P[0]
pairs=[(0,1),(0,2),(1,2)]
X=[]
E=[]
for a,b in pairs:
    p=list(range(3))
    p[a],p[b]=p[b],p[a]
    X.append(vertical(p))
    E.append(cap(a,b))
M=P+sorted({z for x in P for e in E for z in [mult(x,e)] if z not in P})
assert len(M)==15
times=np.zeros((15,15,15),dtype=np.int64)
for i,a in enumerate(M):
    for j,b in enumerate(M):
        z=mult(a,b)
        if z is not None:
            times[i,j,M.index(z)]=1
gates=[np.sum(times[:,[M.index(v) for v in [I,x,e]],:],axis=1) for x,e in zip(X,E)]
close=np.zeros((15,3),dtype=np.int64)
for i,m in enumerate(M):
    z=follow(edges(m)+[(2,5)],[0,1,3,4])
    if z is not None:
        close[i,z[0][1]-1]=1


def words(k):
    out=[((),np.eye(15,dtype=np.int64)[0])]
    for j in range(k):
        out=[(w+(s,),v@g) for w,v in out for s,g in enumerate(gates) if not w or s!=w[-1]]
    return out


def direct(left,center,right,forced_caps=(0,0,0,0)):
    """Independent undirected routing enumeration on the four physical gates."""
    sites=left+right
    fixed=[]
    free=[22,23,24]
    for j,s in enumerate(sites):
        if j==len(left):
            fixed.extend((free[i],16+i) for i in range(3))
            fixed.extend((16+i,16+x) for i,x in enumerate(center) if i<x)
            free=[19,20,21]
        a,b=pairs[s]
        fixed.extend([(free[a],4*j),(free[b],4*j+2)])
        free[a],free[b]=4*j+1,4*j+3
    fixed.extend((free[i],25+i) for i in range(3))
    fixed.append((24,27))
    counts=[0,0,0]
    for local in product(*[(2,) if f else (1,2,3) for f in forced_caps]):
        parent=list(range(28))
        def root(v):
            while parent[v]!=v:
                v=parent[v]
            return v
        for i,j in fixed:
            parent[root(i)]=root(j)
        for k,mode in enumerate(local):
            for i in range(4):
                if i<(i^mode):
                    parent[root(4*k+i)]=root(4*k+(i^mode))
        if len({root(i) for i in range(28)})==2:
            j=next(i for i,x in enumerate((23,25,26)) if root(22)==root(x))
            counts[j]+=1
    return counts


def certify():
    blocks=words(2)
    verified=0
    dominance_min=None
    quadratic_min=None
    for left,v in blocks:
        lead=np.tensordot(v,times,axes=(0,0))
        for right,w in blocks:
            trail=np.tensordot(times,w,axes=(1,0))
            z=lead@trail@close
            for i,m in enumerate(M):
                assert direct(left,m,right)==z[i].tolist()
            a,x,y=z.T
            # A common choice of other channel is no larger than the cap.
            dominance=max(int(np.min(a-x)),int(np.min(a-y)))
            assert dominance>=0
            dominance_min=dominance if dominance_min is None else min(dominance_min,dominance)
            for low,high in ((x,y),(y,x)):
                diff=high-low
                coeff=2*np.outer(low,low)-np.outer(a,diff)-np.outer(diff,a)
                assert coeff.min()>=0
                small=int(coeff.min())
                quadratic_min=small if quadratic_min is None else min(quadratic_min,small)
                verified+=coeff.size
    print("endpoint pairs:",len(blocks)**2,"central matchings:",len(M),
          "individually traced routing settings:",len(blocks)**2*len(M)*3**4)
    print("quadratic integer coefficient checks:",verified,"minimum:",quadratic_min,
          "minimum chosen linear dominance:",dominance_min)
    total=0
    zeros=0
    for n in range(4):
        for w,v in words(n):
            c,b,a=sorted(map(int,v@close))
            assert a*(b-c)<=c*c,(w,c,b,a)
            total+=1
            zeros+=int(a==0)
        print("short length",n,"words",len(words(n)))
    print("short words:",total,"with zero routing total:",zeros)


if __name__=='__main__':
    certify()
