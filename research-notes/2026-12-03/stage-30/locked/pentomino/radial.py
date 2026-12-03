"""Search radial/diagonal periodic projections of published square tilings.

The nearest-neighbor state is the pointed five-cell shape at the square.
We test source-exact projections onto eight triangular sectors.
"""
import sys
from pathlib import Path
from itertools import product
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from seams import pointed,source

def cap(k,h,d):
    return k if k<h else h+(k-h)%d

def key(n,x,y,hs,ds):
    # Use the integer midpoint convention matching odd or even n.
    m=(n-1)//2
    east=x>=n//2+(n%2);south=y>=n//2+(n%2)
    i=min(x,n-1-x);j=min(y,n-1-y)
    flip=i>j
    a,b,c=min(i,j),abs(i-j),m-max(i,j)
    return east,south,flip,*(cap(s,h,d) for s,h,d in zip((a,b,c),hs,ds))

def labels(board,hs,ds):
    n=len(board)
    d={}
    for x,col in enumerate(board):
        for y,v in enumerate(col):
            k=key(n,x,y,hs,ds)
            if k in d and d[k]!=v:return None
            d[k]=v
    return d

if __name__=='__main__':
    path=Path(sys.argv[1]);cases=Counter()
    for label,rows in source(path):
        n=len(rows);m=(n-1)//2;board=pointed(rows)
        # Translation by the common multiple of coordinate periods leaves
        # the square side divisible by five; restrict to periods 1 and 5.
        for ds in product((1,5),repeat=3):
            for hs in product(range(6),repeat=3):
                # The strict margin leaves an extra block for comparing a
                # neighbor and for avoiding a change of sector upon pumping.
                if sum(h+d+2 for h,d in zip(hs,ds))>m:continue
                cases[n,'tested']+=1
                if labels(board,hs,ds):
                    cases[n,'matched']+=1;print('matches',label,hs,ds)
    print('totals',sorted(cases.items()))
