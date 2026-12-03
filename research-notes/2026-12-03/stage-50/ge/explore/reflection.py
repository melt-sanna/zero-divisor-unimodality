from itertools import combinations
from fractions import Fraction
from pathlib import Path
import ctypes as ct
import sys
import numpy as np


def matchings(items):
    if not items:
        yield []
        return
    for b in items[1:]:
        for rest in matchings([i for i in items[1:] if i!=b]):
            yield [(items[0],b)]+rest


def main():
    dll=ct.CDLL(sys.argv[1]).counts
    rmax=int(sys.argv[2]) if len(sys.argv)>2 else 7
    for r in range(1,rmax+1,2):
        mm=[]
        for pairs in matchings(list(range(r+1))):
            m=(ct.c_int*(r+1))()
            for i,j in pairs:m[i],m[j]=j,i
            mm.append(m)
        n=len(mm)
        C=np.empty((n,n),dtype=np.int64)
        A=np.empty_like(C)
        out=(ct.c_int*3)()
        for i,m in enumerate(mm):
            for j in range(i,n):
                dll(r,m,mm[j],out)
                C[i,j]=C[j,i]=out[0]
                A[i,j]=A[j,i]=out[1]+out[2]
        # A stores twice the symmetrized adjacent counts.
        D=3*C-A
        ix=np.unravel_index(D.argmin(),D.shape)
        diag=min(Fraction(2*c,a) for c,a in zip(C.diagonal(),A.diagonal()) if a)
        print('r',r,'states',n,'min 3C-2A entry',D[ix],'at',ix,
              'min diagonal ratio',diag,'min eig',np.linalg.eigvalsh(D)[0],flush=True)
        np.savez(Path(sys.argv[1]).parent/f'ge-reflection-{r}.npz',C=C,A=A)


if __name__=='__main__':main()
