"""Search 6x6 all-boundary theta partitions for nonglobal local optima of interface length."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
import random
from block_search import splits
from winding import Grid,bite,snake,districts


g=Grid(6)
border=g.left|g.right|((1<<6)-1)|(((1<<6)-1)<<30)

@lru_cache(None)
def cut(a):
    return ((a>>6)&a).bit_count()+((a>>1)&a&~g.right).bit_count()

def length(s):
    return 60-sum(map(cut,s))

def theta(s):
    return all(a&border for a in s) and all(g.nb(a)&b for a,b in combinations(s,2))

@lru_cache(None)
def neighbors(u):
    return tuple(sorted(splits(g,u,budget=4000000)))

def all_moves(s):
    for frozen in s:
        u=g.all^frozen
        for a in neighbors(u):
            t=tuple(sorted((a,u^a,frozen)))
            if t!=s:yield t

def grid(s):
    return '/'.join(''.join(next(chr(65+k) for k,a in enumerate(s) if a>>(6*r+c)&1)
                            for c in range(6)) for r in range(6))

def inspect(s):
    all_neighbors=list(all_moves(s))
    return Counter((theta(t),length(t)) for t in all_neighbors)

def main():
    path=snake(6);rng=random.Random(63172)
    local={}
    for _ in range(40):
        for _ in range(40):bite(g,path,rng)
        s=districts(g,path)
        if not theta(s):continue
        while True:
            low=length(s)
            best=min((t for t in all_moves(s) if theta(t)),key=lambda t:(length(t),t),default=s)
            if length(best)>=low:break
            s=best
        if low not in local:
            local[low]=s
            print("local theta minimum",low,s,grid(s),sorted(inspect(s).items()),flush=True)
    print("lengths",sorted(local))


if __name__=="__main__":main()
