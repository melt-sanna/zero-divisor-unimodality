"""Finite block-count certificates by expansion in representations induced from bounded support."""
from functools import cache
from collections import Counter
from itertools import product
from math import factorial,prod,comb
from wreath import partitions,central,multipart,character,removals,single,multiply


def certificate(b,s,r,inspect=False):
    local=list(partitions(b))
    k=len(local)
    trivial=local.index((b,))
    degree=2*(r-1)
    @cache
    def raw(cycles):
        E={(0,0):1}
        for col,l in cycles:
            F={(l*h,l*i):v*(-1)**(h*(l-1)) for (h,i),v in single(s,local[col]).items() if l*h<r}
            E={a:v for a,v in multiply(E,F).items() if a[0]<r}
        low=[sum((-1)**(r-1-h)*E.get((h,i),0) for h in range(r)) for i in range(r//2+1)]
        y=[low[min(i,r-i)] for i in range(r+1)]
        return tuple(y[i]*y[j]-y[i-1]*y[j+1] for i in range(1,r) for j in range(i,r-i+1))
    @cache
    def chi(lam,cyc):
        if not cyc:
            return 1
        c,l=cyc[0]
        return sum(character(local[h],local[c])*sign*chi(lam[:h]+(tail,)+lam[h+1:],cyc[1:])
                   for h,v in enumerate(lam) for sign,tail in removals(v,l))
    @cache
    def horizontal(shape,number):
        # Select lower-row extensions independently in their interlacing intervals.
        tail=[]
        for i,v in enumerate(shape):
            low=shape[i+1] if i+1<len(shape) else 0
            tail.append(range(low,v+1))
        ans=[]
        for additions in product(*tail):
            first=sum(shape)+number-sum(additions)
            if first >= (shape[0] if shape else 0):
                ans.append(tuple(v for v in (first,)+additions if v))
        return ans
    outputs=[{} for _ in range(2*degree+1)]
    slots=len(raw(()))
    witness=None
    for m in range(degree+1):
        classes=multipart(m,k)
        group=factorial(b)**m*factorial(m)
        vectors=[]
        for g in classes:
            counts=Counter((col,l) for col,p in enumerate(g) for l in p)
            cyc=tuple(sorted(counts.elements()))
            newton=[0]*slots
            for chosen in product(*(range(v+1) for v in counts.values())):
                sub=tuple(sorted(c for c,amt in zip(counts,chosen) for _ in range(amt)))
                sign=(-1)**(len(cyc)-len(sub))
                weight=sign*prod(comb(v,a) for v,a in zip(counts.values(),chosen))
                for j,x in enumerate(raw(sub)):
                    newton[j]+=weight*x
            size=group//prod(central(p)*central(c)**len(p) for c,p in zip(local,g))
            vectors.append((cyc,[size*x for x in newton]))
        for lam in classes:
            row=[0]*slots
            for cyc,vector in vectors:
                a=chi(lam,cyc)
                if a:
                    for j,x in enumerate(vector):
                        row[j]+=a*x
            assert all(v%group==0 for v in row)
            row=[v//group for v in row]
            if inspect and m>0 and min(row)<0 and witness is None:
                j=next(j for j,x in enumerate(row) if x<0)
                witness=(m,lam,j,row[j])
            if not any(row):
                continue
            for n in range(m,2*degree+1):
                if n*s<=r:
                    continue
                for shape in horizontal(lam[trivial],n-m):
                    label=lam[:trivial]+(shape,)+lam[trivial+1:]
                    old=outputs[n].setdefault(label,[0]*slots)
                    for j,x in enumerate(row):
                        old[j]+=x
        chi.cache_clear()
    if witness:
        m,lam,j,v=witness
        tests=[(i,h) for i in range(1,r) for h in range(i,r-i+1)]
        n=max(m,r//s+1)
        part=lam[trivial]
        padded=((part[0] if part else 0)+n-m,)+part[1:] if part or n>m else ()
        label=lam[:trivial]+(padded,)+lam[trivial+1:]
        print("Selected-block witness",m,lam,tests[j],v,"first genuine n",n,"target",label,"total",outputs[n][label][j])
    checks=0
    for n,out in enumerate(outputs):
        for lam,v in out.items():
            assert min(v)>=0,(b,s,r,n,lam,v)
            checks+=slots
    print('Every n with n*s>r certified: b,s,r',b,s,r,'support cutoff',degree,
          'nontrivial stored multiplicity checks',checks,flush=True)


if __name__=='__main__':
    import sys
    certificate(*map(int,sys.argv[1:]))



