"""Exact greedy-embedding search for sentinel and multi-run hosts."""
from itertools import product
from random import Random
import json
from pathlib import Path


def ranks(word):
    # Coefficients of any suffix polynomial are bounded by the number of
    # independently retained/shrunk host positions, at most product(w_i+1).
    bits = 8 * ((sum(x.bit_length() for x in word) + 7) // 8)
    base = 1 << bits
    tables = [1] * (len(word) + 1)
    records = []
    for i in reversed(range(len(word))):
        while records and word[records[-1]] <= word[i]:
            records.pop()
        records.append(i)
        last = 0
        total = 1
        for j in reversed(records):
            hi = word[j]
            total += (((1 << (bits*(hi-last))) - 1) // (base-1) * tables[j+1]) << (bits*(last+1))
            last = hi
        tables[i] = total
    width = bits // 8
    b = tables[0].to_bytes((sum(word)+1)*width,'little')
    return [int.from_bytes(b[i:i+width],'little') for i in range(0,len(b),width)]


def eligible(w):
    return min(sum(x<y for x,y in zip(w,w[1:])),sum(x>y for x,y in zip(w,w[1:])))>=2


def examples():
    u = (1,1,1,2)*8+(1,)
    v = (2,)*33
    for left,right in product((u,u[::-1],v,u+u,v+u),(u,u[::-1],v,v+v,u+v)):
        for M in (3,4,8,16,27,41,55,67,82,100,129):
            yield 'davis',left+(M,)+right
    for a,b,c,d,h,j in product((1,3,8,17),(1,4,12),(1,6,20),(1,5,11),(2,4,13),(2,7,21)):
        yield 'runs',(1,)*a+(h,)*b+(1,)*c+(j,)*d+(1,)
    rng=Random(17841)
    for _ in range(2200):
        alphabet = [1,2,rng.choice((3,5,7,11)),rng.choice((8,13,19,31,47))]
        w=tuple(x for _ in range(rng.randrange(5,13)) for x in [rng.choice(alphabet)]*rng.choice((1,1,2,3,7)))
        if sum(w)<=500:
            yield 'multiscale',w


def brute(w):
    vals = {tuple(x for x in choice if x) for choice in product(*(range(a+1) for a in w))}
    return [sum(sum(v)==k for v in vals) for k in range(sum(w)+1)]


if __name__ == '__main__':
    for w in product(range(1,4),repeat=4):
        assert ranks(w)==brute(w)
    counts={}; seen=set(); failures=[]
    for tag,w in examples():
        if not eligible(w) or min(w,w[::-1]) in seen:
            continue
        seen.add(min(w,w[::-1])); counts[tag]=counts.get(tag,0)+1
        coeff=ranks(w)
        descent=None
        for k in range(1,len(coeff)):
            if coeff[k]<coeff[k-1] and descent is None: descent=k
            if coeff[k]>coeff[k-1] and descent is not None:
                failures.append([w,descent,k,coeff[descent-1:descent+1],coeff[k-1:k+1]])
                break
    print(json.dumps(dict(exact_brute_crosschecks=81,counts=counts,failures=failures)))
def all_sentinels(arms):
    """Compute every maximum M with a potential sign change, using one convolution."""
    f,g=map(ranks,arms)
    p=[0]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g): p[i+j]+=a*b
    n=len(p)-1
    q=[0]*(n+2)
    for i,a in enumerate(p): q[i]-=a; q[i+1]+=2*a
    for row in (f,g):
        for i,a in enumerate(row): q[i]+=a; q[i+1]-=a
    assert min(q)>=0
    total=0
    for m in range(max(map(max,arms)),n+1):
        if not eligible(arms[0]+(m,)+arms[1]): continue
        total+=1
        down=False
        for k in range(m+1,n+2):
            delta=q[k]-p[k-m-1]
            if down and delta>0: return total,(m,k)
            down |= delta<0
    return total,None


if __name__ == '__main__':
    rng=Random(55142); total=0; pairs=0
    for _ in range(2300):
        arms=tuple(tuple(x for _ in range(rng.randrange(2,7)) for x in [rng.choice((1,1,2,3,5,9))]*rng.choice((1,1,2,4))) for _ in range(2))
        checked,witness=all_sentinels(arms); total+=checked; pairs+=1
        if witness:
            print('failure',arms,witness); break
    print('all-sentinel grid parameter checks',total,'arm-pair draws',pairs)
