"""Enumerate alternating pencils made of elementary square and Kronecker blocks."""
from itertools import combinations_with_replacement
from packed import adjacent,spectrum
import sys

def rep(d,poly):
    n=2*d
    m=[[0]*n for _ in range(n)]
    for i in range(d):
        m[i][d+i]=1
        if i+1 < d: m[i+1][d+i]|=2
        if poly>>i&1: m[i][2*d-1]|=2
    return m

def singular(d):
    n=2*d+1
    m=[[0]*n for _ in range(n)]
    for i in range(d):
        m[i][d+1+i]=1
        m[i+1][d+1+i]=2
    return m

def glue(blocks):
    n=sum(map(len,blocks)); m=[[0]*n for _ in range(n)]
    start=0
    for b in blocks:
        for i,row in enumerate(b):
            for j,x in enumerate(row): m[start+i][start+j]=m[start+j][start+i]=x or m[start+i][start+j]
        start+=len(b)
    return m

def pencils(n):
    blocks=[(f's{d}',singular(d)) for d in range(1,(n-1)//2+1)]
    for d in range(1,n//2+1):
        blocks.extend((f'r{d}.{q}',rep(d,q)) for q in range(2**d))
        blocks.append((f'inf{d}',[[(z>>1)|(z%2<<1) for z in row] for row in rep(d,0)]))
    def run(start,left,used):
        if left==0: yield tuple(used);return
        for i in range(start,len(blocks)):
            b=blocks[i]
            if len(b[1])<=left: yield from run(i,left-len(b[1]),used+[b])
    return run(0,n,[])

if __name__=='__main__':
    n=int(sys.argv[1]); seen=set()
    for tags in pencils(n):
        label=','.join(a for a,b in tags)
        m=glue([b for a,b in tags]); adj=adjacent(n,m)
        key=tuple(sorted(v.bit_count() for v in adj))
        if n>6:
            from orbit import orbit_spectrum
            a=orbit_spectrum(adj)
        else: a=spectrum(adj)
        if tuple(a) in seen: continue
        seen.add(tuple(a))
        print(label,len(a)-1,flush=True)
        for k in range(2,len(a)-1):
            if a[k-1]*a[k+1] > a[k]**2:
                t=4
                while t*a[k+1]<=a[k]:t*=2
                print('dip',k,a[k]/a[k+1],a[k-1]/a[k],flush=True)
                if t*a[k]<a[k-1]:
                    print('WITNESS',n,t,k,label,m,a,flush=True)
                    quit()
