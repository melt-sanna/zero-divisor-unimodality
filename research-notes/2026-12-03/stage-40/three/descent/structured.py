"""Structured n=9 search using gently bent spanning-district seams."""
from itertools import product, combinations
from functools import lru_cache
from level18 import edges,g,ferrers,exact

def profiles(n, total, variation):
    def extend(p,left,cost):
        if len(p)==n:
            if not left: yield tuple(p)
            return
        rem=n-len(p)-1
        for h in range(max(1,left-8*rem),min(8,left-rem)+1):
            c=cost+(abs(h-p[-1]) if p else 0)
            if c<=variation:
                yield from extend(p+[h],left-h,c)
    yield from extend([],total,0)

def fastcut(u,a,old):
    # Enumerate row/column sweeps, including a reversed partial terminal row/column.
    for sequence in scans:
        count=0;half=0
        for bit in sequence:
            if bit&u:
                half|=bit;count+=1
                if count==27:break
        if edges(u)-edges(half)-edges(u^half)<old and g.connected(half) and g.connected(u^half):
            return True
    return False

scans=[]
for swap in (0,1):
    for v in (range(9),range(8,-1,-1)):
        for h in (range(9),range(8,-1,-1)):
            scans.append([1<<(9*(c if swap else r)+(r if swap else c)) for r in v for c in h])

def run():
    tested=0
    for hs in profiles(9,27,6):
        if hs>hs[::-1]:continue
        a=sum(1<<(9*r+c) for c,h in enumerate(hs) for r in range(h))
        if ferrers(a):continue
        # Vertical seam below top district, with a single jog at any row.
        for pivot in range(1,9):
            for x,y in product(range(2,8), repeat=2):
                if abs(x-y)>3:continue
                b=sum(1<<(9*r+c) for r in range(9) for c in range(x if r<pivot else y) if r>=hs[c])
                if b.bit_count()!=27:continue
                c=g.all^(a|b)
                if ferrers(b) or ferrers(c) or not(g.connected(b) and g.connected(c)):continue
                pairs=[(p|q,p,edges(p|q)-edges(p)-edges(q)) for p,q in combinations((a,b,c),2)]
                if any(fastcut(u,p,l) for u,p,l in pairs):continue
                tested+=1
                if all(l<=1 or not exact(u,l-1) for u,p,l in sorted(pairs,key=lambda t:t[2])):
                    print("WITNESS",a,b,c,pairs,flush=True);return
    print("exact checks passing sweep filter",tested)
if __name__=="__main__":run()
