"""Transfer an actual valley of a relative separator factor to a whole ideal."""
from functools import cache
from collections import Counter
from itertools import product
from gadgets import ranks
import numpy as np


def separator(f,m):
    s=0
    out=[]
    for k in range(len(f)+m):
        if 0<=k-1<len(f):
            s+=f[k-1]
        if 0<=k-m-1<len(f):
            s-=f[k-m-1]
        out.append(s-(f[k] if k<len(f) else 0)+int(k==0))
    return out


def valley(f):
    peak=f[0]
    trough=f[0]
    best=(0,0,0)
    descent=None
    for i,x in enumerate(f):
        if x>=peak:
            if descent is not None and min(peak-trough,x-trough)>best[0]:
                best=(min(peak-trough,x-trough),descent,i)
            peak=trough=x
            descent=None
        elif x<trough:
            trough=x
            descent=i
        elif descent is not None and x>trough:
            dep=min(peak-trough,x-trough)
            if dep>best[0]:
                best=(dep,descent,i)
    return best


@cache
def arm(t,h):
    return ranks((h,)*t)


def convolution(a,b):
    bits=(sum(a)*sum(b)).bit_length()
    width=(bits+7)//8
    asint=lambda c:int.from_bytes(b''.join(x.to_bytes(width,'little') for x in c),'little')
    raw=(asint(a)*asint(b)).to_bytes((len(a)+len(b)-1)*width,'little')
    return [int.from_bytes(raw[i:i+width],'little') for i in range(0,len(raw),width)]


def main():
    stats=Counter()
    best=None
    for b,c in product(range(2,25),range(1,4)):
        prefix=(2,)*b+(3,1,2,1)*c
        f0=ranks(prefix)
        f1=ranks(prefix+(1,))
        inc=[x-y for x,y in zip(f1,f0+[0])]
        f=f0
        for a in range(1,4*b+13):
            f=f+[0]
            for j,x in enumerate(inc):
                f[j+a-1]+=x
            for m in (3,4,5):
                stats['relative_factors']+=1
                k=separator(f,m)
                dep,pos,end=valley(k)
                if not dep:
                    continue
                stats['relative_with_valley']+=1
                if best is None or dep*best[0]>max(k)*best[1]:
                    best=max(k),dep,(a,b,c,m,pos,end)
                for h in range(2,m):
                    for t in (1,2,3,4,5,6,8,10,12,16,20,24):
                        y=arm(t,h)
                        prod=convolution(k,y)
                        depth=valley(prod)[0]
                        stats['attempts']+=1
                        if not depth:
                            continue
                        stats['relative_product_valley']+=1
                        for j,x in enumerate(f):
                            prod[j]+=x
                        witness=valley(prod)
                        if witness[0]:
                            w=prefix+(1,)*a+(m,)+(h,)*t
                            assert prod==ranks(w)
                            print('WITNESS',w,witness,flush=True);return
    print(stats,'best relative depth:',best,flush=True)


if __name__=='__main__':
    main()

def small_rights(weight_cap, peak):
    # Deduplicate by complete rank profile, the only right-arm datum in the transfer.
    rights={}
    def visit(w,remaining):
        if w:
            f=tuple(ranks(w))
            rights.setdefault(f,w)
        for z in range(1,min(remaining,peak)+1):
            visit(w+(z,),remaining-z)
    visit((),weight_cap)
    return rights


def exhaustive_transfers():
    for m,bs in ((3,(5,7,9,12)),(4,(6,9,12,16))):
        rights=small_rights(16,m)
        count=0
        for b in bs:
            u=(2,)*b+(3,1,2,1)
            f=np.array(ranks(u),dtype=np.int64)
            f1=np.array(ranks(u+(1,)),dtype=np.int64)
            du=f1-np.pad(f,(0,1))
            for g,y in rights.items():
                bound=8*(m+1)*sum(map(int,f1))*sum(g)
                assert bound<2**62
                ky=np.array(separator(g,m))
                base=np.convolve(f,ky)
                base[:len(g)]+=g
                delta=np.convolve(du,ky)
                source=shifted(base)+delta
                assert max(abs(int(x)) for x in source)<2**61
                cap=len(base)-1-4
                if cap<0:
                    continue
                # By the long-one-run theorem, all larger a are already covered.
                # Only ranks through the end of source can introduce a positive increment.
                ix=np.arange(len(source))[None,:]-np.arange(cap+1)[:,None]
                shifted_delta=np.take(np.r_[delta,0],np.where(ix<0,len(delta),ix))
                signs=source[None,:]-shifted_delta
                failing=(np.minimum.accumulate(signs,axis=1)<0)&(signs>0)
                if failing.any():
                    a,j=np.argwhere(failing)[0]
                    w=u+(1,)*int(a)+(m,)+y
                    print('WITNESS',w,j,ranks(w),flush=True)
                    assert valley(ranks(w))[0]
                    raise RuntimeError('counterexample')
                count+=cap+1
        print('all run lengths; peak',m,'distinct right profiles',len(rights),
              'short-run representatives',count,flush=True)


def shifted(f):
    return np.r_[f,0]-np.r_[0,f]


if __name__=='__main__':
    exhaustive_transfers()
    u=(2,)*9+(3,1,2,1)
    f=ranks(u)
    d=[x-y for x,y in zip(ranks(u+(1,)),f+[0])]
    assert d[11:17]==[13,21,34,57,110,244]
    x=u+(1,)*19
    prod=convolution(separator(ranks(x),4),ranks((2,2)))
    assert [prod[j]-prod[j-1] for j in range(34,38)]==[-81,-65,12,33]

