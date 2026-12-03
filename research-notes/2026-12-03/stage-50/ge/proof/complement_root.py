"""Condition on the two replica routings outside all contacts of one default root."""
from itertools import permutations,product
import numpy as np


def table(d,successor):
    arc={}
    def link(a,b):
        arc[a],arc[b]=b,a
    ends=[4*d+i for i in range(4)]
    for x,y in zip([ends[0]]+[4*i+1 for i in range(d)],
                   [4*i for i in range(d)]+[ends[1]]):
        link(x,y)
    for i,j in enumerate(successor):
        link(ends[2] if i==d else 4*i+3,ends[3] if j==d else 4*j+2)
    result=np.zeros((3,1<<d),dtype=np.int64)
    for labels in product((1,2,3),repeat=d):
        def trace(start):
            v=arc[ends[start]]
            k=0
            while v<4*d:
                v=arc[v^labels[v//4]]
                k+=1
            return v-4*d,k
        stop,m=trace(0)
        _,n=trace(2 if stop==1 else 1)
        if m+n==2*d:
            mask=sum((1<<i) for i,x in enumerate(labels) if x!=1)
            result[stop-1,mask]+=1
    return result


def verify(d):
    distinct={}
    for p in permutations(range(d+1)):
        t=table(d,p)
        distinct.setdefault(t.tobytes(),(p,t))
    values=list(distinct.values())
    mats=np.array([t for _,t in values])
    a,b,c=mats.transpose(1,0,2)
    def bracket(x,y):
        z=x@y[:,::-1].T
        return z+z.T
    left=bracket(b,c)
    right=bracket(a,b)+bracket(a,c)
    bad=np.argwhere(left>right)
    if len(bad):
        i,j=bad[0]
        print('FAIL',d,'routing permutations',values[i][0],values[j][0],
              'BC',int(left[i,j]),'AB+AC',int(right[i,j]),flush=True)
    else:
        print('PASS',d,'distinct exterior tables',len(values),'ordered pairs',len(values)**2,
              'positive tight',int(((left==right)&(left>0)).sum()),flush=True)
    return not len(bad)


if __name__=='__main__':
    for d in range(1,6):
        verify(d)
