"""Linear characters of the full wreath group for growing rank; no character table needed."""
from codual import *
def test(m):
    ps=((2,),(1,1))
    R=2*m-2
    order=2**m*factorial(m)
    ij=[(i,j) for i in range(1,R) for j in range(i,R-i+1)]
    gaps=[[0]*len(ij) for j in range(4)]
    for sh in multis(m,2):
        blocks=tuple((j,ps[b]) for b,p in enumerate(sh) for j in p)
        v=character(blocks)
        size=order//prod(z(p)*2**len(p) for p in sh)
        a=(-1)**len(sh[0])
        b=(-1)**(m-sum(map(len,sh)))
        for col,(i,j) in enumerate(ij):
            g=size*(v[i]*v[j]-v[i-1]*v[j+1])
            for row,sign in enumerate((1,a,b,a*b)):gaps[row][col]+=sign*g
    assert all(v>=0 and v%order==0 for row in gaps for v in row)
    print("parallel pairs",m,"rank",R,"one-dimensional projections",4*len(ij),flush=True)
for m in [7,8,10,12,14,16]:test(m)
