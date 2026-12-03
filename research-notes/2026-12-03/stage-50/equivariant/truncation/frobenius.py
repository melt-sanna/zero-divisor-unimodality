"""Sparse wreath Frobenius expansion of both flat factors; no table of the full wreath group."""
from collections import Counter,defaultdict
from functools import cache
from itertools import product
from math import factorial
from wreath import single,partitions,character,central,removals


@cache
def add_hook(shape,l):
    out=[]
    for lam in partitions(sum(shape)+l):
        for sign,tail in removals(lam,l):
            if tail==shape:
                out.append((lam,sign))
    return out


@cache
def horizontal(shape,number):
    tail=[range(shape[i+1] if i+1<len(shape) else 0,v+1) for i,v in enumerate(shape)]
    out=[]
    for rest in product(*tail):
        first=sum(shape)+number-sum(rest)
        if first >= (shape[0] if shape else 0):
            out.append(tuple(v for v in (first,)+rest if v))
    return out


def check(b,s,r):
    D=2*r-2
    irr=list(partitions(b))
    chars=[[character(p,c)*(factorial(b)//central(c)) for c in irr] for p in irr]
    local=[single(s,c) for c in irr]
    keys=sorted({k for E in local for k in E if k[0]<r})
    pieces=[]
    for x,i in keys:
        for y,j in keys:
            if x+y==0:
                continue
            f=[E.get((x,i),0)*E.get((y,j),0) for E in local]
            for index,ch in enumerate(chars):
                n,rem=divmod(sum(a*b for a,b in zip(ch,f)),factorial(b))
                assert rem==0
                if n:
                    pieces.append((x,y,i,j,index,n))
    @cache
    def multiply_p(label,color,l):
        d=dict(label)
        out=[]
        for shape,w in add_hook(d.get(color,()),l):
            d[color]=shape
            out.append((tuple(sorted(d.items())),w))
        return tuple(out)
    tests=[(i,j) for i in range(1,r) for j in range(i,r-i+1)]
    rows=[{(0,0,0,0,()):1}]
    results=[defaultdict(lambda:[0]*len(tests)) for _ in range(2*D+1)]
    for m in range(D+1):
        if m:
            row=defaultdict(int)
            for l in range(1,m+1):
                scaled=factorial(m-1)//factorial(m-l)
                ops=[(l*x,l*y,l*i,l*j,c,v*scaled*(-1)**((l-1)*(x+y)))
                     for x,y,i,j,c,v in pieces if l*x<r and l*y<r and l*i<=r//2 and l*j<=r//2]
                for (u,v,a,beta,label),n in rows[m-l].items():
                    for x,y,i,j,c,z in ops:
                        if u+x>=r or v+y>=r or a+i>r//2 or beta+j>r//2:
                            continue
                        for out,sign in multiply_p(label,c,l):
                            row[u+x,v+y,a+i,beta+j,out]+=n*z*sign
            rows.append({k:v for k,v in row.items() if v})
        co=defaultdict(Counter)
        for (u,v,a,h,label),n in rows[m].items():
            co[label][a,h]+=(-1)**(u+v)*n
        low=lambda i:min(i,r-i)
        for label,values in co.items():
            gap=[values[low(i),low(j)]-values[low(i-1),low(j+1)] for i,j in tests]
            assert all(x%factorial(m)==0 for x in gap)
            gap=[x//factorial(m) for x in gap]
            if not any(gap):
                continue
            label=dict(label)
            # trivial local irrep is the first partition, (b)
            trivial=label.pop(0,())
            for n in range(m,2*D+1):
                if n*s<=r:
                    continue
                for t in horizontal(trivial,n-m):
                    key=tuple(sorted(label.items()))+((0,t),)
                    old=results[n][key]
                    for j,h in enumerate(gap):
                        old[j]+=h
    checked=0
    for n,entries in enumerate(results):
        for label,v in entries.items():
            assert min(v)>=0,(b,s,r,n,label,v)
            checked+=len(v)
    print('all n: b,s,r',b,s,r,'stored multiplicity checks',checked,flush=True)


if __name__=='__main__':
    import sys
    check(*map(int,sys.argv[1:]))
