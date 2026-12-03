"""Exact multiplicative-independence certificate for bounded connected components.

Run with Python; gmpy2 (if installed) accelerates exact gcd and remainder trees.
"""
from math import gcd
from time import monotonic
from collections import Counter
import sys
try:
    from gmpy2 import mpz,gcd
except ImportError:
    mpz=int


def combine(a,b,join):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=(x*y)<<(i*j if join else 0)
    return out


def catalog(limit,u):
    # Store rows at v=2 for each connected graph and its complement.
    rows={1:[([1,1],[1,1])]}
    value=[mpz(1+u)]
    counts=[1]
    for n in range(2,limit+1):
        new=[]
        def add(left,min_size,min_index,c,d):
            if not left:
                acc=0
                for x in reversed(c): acc=acc*u+x
                value.append(mpz(acc))
                if n<limit:new.append((c,d))
                return
            for k in range(min_size,min(left,n-1)+1):
                if left!=k and left-k<k:continue
                for i in range(min_index if k==min_size else 0,len(rows[k])):
                    x,y=rows[k][i]
                    add(left-k,k,i,combine(c,y,True),combine(d,x,False))
        before=len(value)
        add(n,1,0,[1],[1])
        counts.append(len(value)-before)
        if n<limit: rows[n]=new
        print('connected',n,counts[-1],flush=True)
    return value,counts


def certify(values):
    unresolved=values[:]
    rounds=[]
    while unresolved:
        layers=[unresolved]
        while len(layers[-1])>1:
            last=layers[-1]
            layers.append([last[i]*last[i+1] if i+1<len(last) else last[i]
                           for i in range(0,len(last),2)])
        rem=layers[-1]
        for layer in reversed(layers[:-1]):
            rem=[rem[i//2]%(x*x) for i,x in enumerate(layer)]
        still=[]
        for x,r in zip(unresolved,rem):
            shared=gcd(x,r//x)
            private=x
            while True:
                common=gcd(private,shared)
                if common==1:break
                private//=common
            if private==1:still.append(x)
        rounds.append(len(unresolved)-len(still))
        print('private-prime removals',rounds[-1],'unresolved',len(still),flush=True)
        if len(still)==len(unresolved):break
        unresolved=still
    return unresolved,rounds

if __name__=='__main__':
    start=monotonic()
    n=int(sys.argv[1]) if len(sys.argv)>1 else 12
    u=int(sys.argv[2]) if len(sys.argv)>2 else 9699690
    values,counts=catalog(n,u)
    unresolved,rounds=certify(values)
    print('u',u,'v',2,'total',len(values),'counts',counts,
          'rounds',rounds,'unresolved',len(unresolved),'seconds',round(monotonic()-start,2))
    if unresolved:print('unresolved values',unresolved[:10])
