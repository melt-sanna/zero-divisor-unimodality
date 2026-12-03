"""Rational copositivity certificates by subdivision of a simplex."""
from pathlib import Path
from math import gcd
from functools import reduce
import sys
import numpy as np


def verify(D):
    # A matrix entry at each node is its bilinear form on the cone generators.
    seen=leaves=depth=0
    def walk(H,level):
        nonlocal seen,leaves,depth
        seen+=1; depth=max(depth,level)
        assert min(H.diagonal())>=0
        nz=np.argwhere(H<0)
        if not len(nz):
            leaves+=1
            return
        # Negative entries can only occur off-diagonal. Bisect their cone.
        # Use relative quadratic size to avoid repeatedly splitting a long ray.
        i,j=min(((int(i),int(j)) for i,j in nz if i<j),key=lambda ij:
            H[ij]/max((int(H[ij[0],ij[0]])*int(H[ij[1],ij[1]]))**.5,1))
        s=H[i,:]+H[j,:]
        diag=s[i]+s[j]
        for k in (i,j):
            child=H.copy()
            child[k,:]=s
            child[:,k]=s
            child[k,k]=diag
            walk(child,level+1)
    walk(D.astype(object),0)
    return seen,leaves,depth


if __name__=='__main__':
    z=np.load(sys.argv[1]); C=z['C']; A2=z['A']
    for num,den in [(4,7),(7,12)]:
        print('C/A >=',num,'/',den,'tree nodes/leaves/depth',verify(2*den*C-num*A2),flush=True)
