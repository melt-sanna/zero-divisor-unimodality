"""Full S_b wr S_n characters and all proper-rank truncations of uniform blocks."""
from collections import Counter
from functools import cache
from math import factorial,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'uniform'))
from kronecker import character,terms,partitions,removals


@cache
def multipart(n,k):
    if k==1:
        return [(p,) for p in partitions(n)]
    return [(p,)+rest for h in range(n+1) for p in partitions(h)
            for rest in multipart(n-h,k-1)]


def central(p):
    return prod(i**h*factorial(h) for i,h in Counter(p).items())


def multiply(a,b):
    out=Counter()
    for (u,v),x in a.items():
        for (s,t),y in b.items():
            out[u+s,v+t]+=x*y
    return out


@cache
def single(s,perm):
    b=sum(perm)
    subset={(0,0):1}
    for h in perm:
        sign=(-1)**(h-1)
        subset=multiply(subset,{(0,0):1,(h,0):sign,(h,h):sign})
    result={k:v for k,v in subset.items() if k[0]<s}
    for i in range(s+1):
        result[s,i]=sum(character(t,perm) for t in terms(s,b,min(i,s-i)))
    return result


def truncations(s,n,cl,local):
    E={(0,0):1}
    for perm,cycles in zip(local,cl):
        for l in cycles:
            F={(l*h,l*i):v*(-1)**(h*(l-1)) for (h,i),v in single(s,perm).items()}
            E=multiply(E,F)
    ans={}
    for r in range(2,n*s):
        low=[sum((-1)**(r-1-h)*E.get((h,i),0) for h in range(r)) for i in range(r//2+1)]
        ans[r]=tuple(low[min(i,r-i)] for i in range(r+1))
    return ans


def run(b,n,ranks):
    base=list(partitions(b))
    group=factorial(b)**n*factorial(n)
    classes=multipart(n,len(base))
    weights=[group//prod(central(c)*central(p)**len(c) for p,c in zip(base,g)) for g in classes]
    assert sum(weights)==group
    @cache
    def wreath(lam,cyc):
        if not cyc:
            return 1
        color,l=cyc[0]
        ans=0
        for h,shape in enumerate(lam):
            local=character(base[h],base[color])
            if local:
                for sign,tail in removals(shape,l):
                    ans+=local*sign*wreath(lam[:h]+(tail,)+lam[h+1:],cyc[1:])
        return ans
    cs=[tuple((color,l) for color,p in enumerate(g) for l in p) for g in classes]
    table=[[wreath(lam,cyc) for cyc in cs] for lam in classes]
    for col,w in enumerate(weights):
        assert sum(row[col]**2 for row in table)*w==group
    wreath.cache_clear()
    for s in ranks:
        vals=[truncations(s,n,g,base) for g in classes]
        tests=0
        for r in range(2,n*s):
            # Work on every interval including centre crossings, only reflection symmetry.
            for i in range(1,r):
                for j in range(i,r-i+1):
                    if j>=r:
                        continue
                    delta=[]
                    for T,w in zip(vals,weights):
                        y=T[r]
                        delta.append(w*(y[i]*y[j]-y[i-1]*y[j+1]))
                    for lam,row in zip(classes,table):
                        v,rem=divmod(sum(x*y for x,y in zip(row,delta)),group)
                        assert not rem
                        if v<0:
                            raise AssertionError((b,s,n,r,i,j,lam,v))
                    tests+=1
        print('b,s,n',b,s,n,'classes',len(classes),'proper ranks',n*s-2,
              'adjacent tests',tests,'multiplicities',tests*len(classes),flush=True)


if __name__=='__main__':
    b,n=map(int,sys.argv[1:])
    run(b,n,range(2,b))
