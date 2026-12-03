"""Independent pure-integer matrix contraction for the rank-19 theta example."""
from codual import character,parts
from single import table
from math import factorial
import numpy as np
h=18
ps=parts(h)
A=np.array(table(h).tolist(),dtype=object)
A=np.vectorize(int,otypes=[object])(A)
R=h+1
ij=[(i,j) for i in range(1,R) for j in range(i,R-i+1)]
gaps=[]
for q in [(1,1),(2,)]:
    rows=[]
    for p in ps:
        v=character(((1,(1,)),(1,q),(1,p)))
        rows.append([v[i]*v[j]-v[i-1]*v[j+1] for i,j in ij]+v)
    gaps.append(np.array(rows,dtype=object))
for sign in [1,-1]:
    inner=A@(gaps[0]+sign*gaps[1])
    assert all(int(v)>=0 and int(v)%(2*factorial(h))==0 for v in inner.flat)
print("Theta lengths (1,2,18), rank 19: 770 irreducibles, 90 one-step comparisons, all multiplicities nonnegative integers.")
