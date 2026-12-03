"""Exact finite representatives of two unrestricted one-run lengths in a marked host."""
from itertools import product
from collections import Counter
import numpy as np
from structural_check import ranks, greedy, convolve, compositions, unimodal

CORE=(4,2,1,3,3,2,1,3,1)
A='A'
B='B'


def expand(pattern,a,b):
    out=[]
    for t in pattern:
        if t==A:
            out.extend((1,)*a)
        elif isinstance(t,tuple):
            base,=t
            out.append(base+b)
        elif t==B:
            out.extend((1,)*b)
        else:
            out.append(t)
    return tuple(out)


def shifted_difference(p):
    return np.diff(np.array([0,*p,0],dtype=np.int64))


def blocks(pattern):
    # F_ab=F_00 + (1+...+z^(a-1))(F_10-F_00)
    #             + (1+...+z^(b-1))(F_01-F_00) + both windows times their mixed difference.
    s=sum(expand(pattern,0,0))
    f=[]
    for a,b in ((0,0),(1,0),(0,1),(1,1)):
        p=ranks(expand(pattern,a,b))
        assert sum(p)<2**54
        f.append(np.pad(np.array(p,dtype=np.int64),(0,s+3-len(p))))
    f00,f10,f01,f11=f
    da,db=f10-f00,f01-f00
    dab=f11-f10-f01+f00
    def delta(v):
        return v-np.r_[0,v[:-1]]
    return (delta(delta(f00))+delta(da+db)+dab, -delta(da)-dab,-delta(db)-dab,dab)


def shapes(patterns):
    for pat in patterns:
        x,y,m=pat
        yield x+(m,)+y


def templates():
    # Original experiment varies the right arm, with a right marker on either side of its run.
    for m in (4,5,6,7,8):
        for s,h in product(range(1,m),repeat=2):
            yield (A,)+CORE, (s,B,h),m
    # Put the extra marker inside the long left run; retain short asymmetric right arms.
    for m in (4,5,6,7,8):
        for h in range(2,m):
            for y in ((1,), (1,2,1),(2,1,3),(3,1,2),(2,2)):
                yield (A,h,B)+CORE, y,m


def check(pattern):
    s=sum(expand(pattern,0,0))
    # Each adjacent gap in sorted offsets 0,a,b,a+b is clipped at L+1.
    limit=s+3
    gaps=np.arange(limit+1,dtype=np.int64)
    aa=np.repeat(gaps,limit+1)
    dd=np.tile(gaps,limit+1)
    a,b=np.r_[aa,(aa+dd)[dd>0]],np.r_[aa+dd,aa[dd>0]]
    rows=len(a)
    extent=int((a+b).max())+s+4
    values=np.zeros((rows,extent),dtype=np.int64)
    idx=np.arange(rows)[:,None]
    coeffs=blocks(pattern)
    # A bound for absolute prefix sums excludes signed 64-bit overflow.
    bound=sum(sum(abs(int(x)) for x in c) for c in coeffs)
    assert bound<2**62
    for off,coeff in zip((np.zeros_like(a),a,b,a+b),coeffs):
        values[idx,off[:,None]+np.arange(len(coeff))]+=coeff[None,:]
    slope=np.cumsum(values,axis=1)
    valley=(np.minimum.accumulate(slope,axis=1)<0)&(slope>0)
    trials=np.flatnonzero(valley.any(axis=1))
    if len(trials):
        i=trials[0]
        word=expand(pattern,int(a[i]),int(b[i]))
        direct=greedy(word)
        peak=np.argmax(direct)
        print('candidate',word,'difference violation',np.nonzero(valley[i])[0], 'ranks',direct,flush=True)
        assert not (all(x<=y for x,y in zip(direct[:peak],direct[1:peak+1])) and
                    all(x>=y for x,y in zip(direct[peak:],direct[peak+1:])))
        raise RuntimeError('counterexample')
    # Check a mixed interior representative directly, independently of maximum decomposition.
    i=rows//3
    direct=greedy(expand(pattern,int(a[i]),int(b[i])))
    assert tuple(slope[i,:len(direct)+1])==tuple(shifted_difference(direct))
    return rows


if __name__=='__main__':
    for n in range(1,15):
        for w in compositions(n):
            longest=run=0
            for symbol in w:
                run=run+1 if symbol==1 else 0
                longest=max(longest,run)
            s=n-longest
            f=ranks(w)
            assert all(x>=y for x,y in zip(f[s:],f[s+1:]))
            assert longest<s-3 or unimodal(f)
    x=(1,)*18+CORE
    m=5
    actual=greedy(x+(m,1))[::-1]
    p=convolve(greedy(x),(1,1))[::-1]
    corrections=[]
    for j in range(14,21):
        core=p[j]-2*p[j-m]+p[j-m-1]
        corrections.append(actual[j]-actual[j-1]-core)
    assert corrections==[424,253,108,31,7,4,2]
    stats=Counter()
    for pat in shapes(templates()):
        stats['skeletons']+=1
        stats['representatives']+=check(pat)
    # One unbounded run, one unbounded peak height, and a finite repertory of markers.
    fixed_right={tuple(y) for length in (1,2,3) for y in product(range(1,5),repeat=length)}
    for y in sorted(fixed_right):
        base=max(max(CORE),max(y))
        pats=[(A,)+CORE+((base,),)+y]
        for h in (2,3,4):
            pats.extend(((h,A)+CORE+((base,),)+y,
                         (A,h)+CORE+((base,),)+y))
        for pat in pats:
            stats['variable_height_skeletons']+=1
            stats['variable_height_representatives']+=check(pat)
    print(dict(stats))




