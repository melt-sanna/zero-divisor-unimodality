"""Circle graphs with independently replicated noncrossing chord bundles."""
from functools import lru_cache
from random import Random
from fractions import Fraction

rng=Random(580731)
W=208
X=1<<W


def adjacency(word):
    n=len(word)//2
    pos=[[j for j,a in enumerate(word) if a==i] for i in range(n)]
    return [sum(1<<j for j,(s,t) in enumerate(pos) if (a<s<b) != (a<t<b)) for a,b in pos]


def nullities(rows):
    result=[]
    for mask in range(1<<len(rows)):
        piv={}
        rem=mask
        while rem:
            low=rem&-rem
            rem-=low
            v=rows[low.bit_length()-1]&mask
            while v:
                j=v.bit_length()
                if j not in piv:
                    piv[j]=v
                    break
                v^=piv[j]
        result.append(mask.bit_count()-len(piv))
    return result


@lru_cache(None)
def bundle(m):
    return ((1+X)**m-1)//X


def counts(ns,ms):
    a=[1<<(W*j) for j in ns]
    for m in ms:
        q=bundle(m)
        a=[c+d*q for c,d in zip(a[::2],a[1::2])]
    bb=a[0].to_bytes((a[0].bit_length()+7)//8,'little')
    ar=[int.from_bytes(bb[j:j+W//8],'little') for j in range(0,len(bb),W//8)]
    assert sum(ar)==1<<sum(ms)
    return ar


def score(a):
    # The optimal valley depth for each interior coordinate, including plateaus.
    suf=a.copy()
    for i in reversed(range(len(a)-1)):
        suf[i]=max(suf[i+1],suf[i])
    left=0
    top=Fraction(0)
    for j in range(1,len(a)-1):
        left=max(left,a[j-1])
        x=min(left,suf[j+1])
        if x*top.denominator>top.numerator*a[j]:
            top=Fraction(x,a[j])
    return top


def main():
    best=Fraction(0)
    samples=0
    maxsize=maxdeg=0
    for n in (7,9,11,13):
        for trial in range(20):
            if trial==0:
                word=list(range(n))*2
            elif trial%3==0:
                order=list(range(n))
                rng.shuffle(order)
                word=list(range(n))+order
            else:
                word=list(range(n))*2
                rng.shuffle(word)
            rows=adjacency(word)
            ns=nullities(rows)
            ms=[1]*n
            high=Fraction(-1)
            for step in range(80):
                if step==0:
                    trialms=ms.copy()
                elif step%13==0:
                    trialms=rng.choices((1,2,3,5,9,16),k=n)
                else:
                    trialms=ms.copy()
                    for _ in range(rng.choice((1,1,2,3,4))):
                        trialms[rng.randrange(n)]=rng.choice((1,2,3,4,7,12,19,32))
                if sum(trialms)>=W:
                    continue
                a=counts(ns,trialms)
                sc=score(a)
                if sc>1:
                    raise RuntimeError((word,trialms,a))
                if sc>=high or rng.random()<0.13:
                    high,ms=sc,trialms
                if sc>best:
                    best=sc
                    witness=(word.copy(),trialms.copy(),a)
                samples+=1
                maxsize=max(maxsize,sum(trialms))
                maxdeg=max(maxdeg,max(v.bit_count() for v in rows))
            if n==7 and trial<5:
                # Replace first occurrences by increasing labels, second by decreasing.
                small=[2 if i%2==0 else 1 for i in range(n)]
                groups=[]
                for m in small:
                    start=sum(map(len,groups))
                    groups.append(list(range(start,start+m)))
                seen=set()
                expanded=[]
                for j in word:
                    expanded.extend(groups[j][::-1] if j in seen else groups[j])
                    seen.add(j)
                direct=nullities(adjacency(expanded))
                assert [direct.count(i) for i in range(max(direct)+1)]==counts(ns,small)
    print('profiles',samples,'max clones',maxsize,'max base degree',maxdeg,'best valley ratio',best)
    word,ms,a=witness
    print('witness word',word,'multiplicities',ms,'counts',a)


if __name__=='__main__':
    main()
