"""Look for isolated three-district states of exact square grids.

Backbite updates produce grid Hamilton paths. Three successive equal segments
give a valid state. For a negative single-cell exchange test, try exact
connected-subset enumeration on the union (budget is explicitly inconclusive).
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import random
import sys


class Grid:
    def __init__(self,n):
        self.n=n
        self.N=n*n
        self.all=(1<<self.N)-1
        self.left=sum(1<<(i*n) for i in range(n))
        self.right=self.left<<(n-1)
        self.neighbors=[tuple(q for q in (i-1,i+1,i-n,i+n)
                              if 0<=q<self.N and abs(i%n-q%n)+abs(i//n-q//n)==1)
                        for i in range(self.N)]
    def nb(self,s):
        return (((s&~self.right)<<1)|((s&~self.left)>>1)|(s<<self.n)|(s>>self.n))&self.all
    def connected(self,s):
        if not s:return False
        reached=s&-s
        while True:
            more=reached|(self.nb(reached)&s)
            if more==reached:return more==s
            reached=more
    def swap(self,a,b):
        # Both donated cells must still have a neighbor in their destination after exchange.
        boundary1=a&self.nb(b)
        boundary2=b&self.nb(a)
        for x in bits(boundary1):
            one=a^x
            for y in bits(boundary2):
                if not (self.nb(x)&(b^y) and self.nb(y)&one):continue
                if self.connected(one|y) and self.connected((b^y)|x):
                    return one|y,(b^y)|x
    def split(self,a,b,limit):
        union=a|b
        if not self.connected(union):return "separate",0
        root=union&-union
        k=a.bit_count()
        work=0
        def visits(selected,available,forbidden):
            nonlocal work
            work+=1
            if work>limit:raise TimeoutError
            if selected.bit_count()==k:
                if selected!=a and selected!=b and self.connected(union^selected):
                    return selected
                return
            while available:
                x=available&-available
                available ^= x
                other=visits(selected|x,available|(self.nb(x)&union&~(selected|x|forbidden)),forbidden)
                if other:return other
                forbidden|=x
        try:
            other=visits(root,self.nb(root)&union,0)
            return ("alternative" if other else "unique"),work
        except TimeoutError:
            return "unresolved",work


def bits(s):
    while s:
        b=s&-s
        yield b
        s^=b


def snake(n):
    return [r*n+(n-1-c if r%2 else c) for r in range(n) for c in range(n)]


def bite(g,path,rng):
    if rng.getrandbits(1):path.reverse()
    end=path[-1]
    candidates=[p for p in g.neighbors[end] if p!=path[-2]]
    if candidates:
        i=path.index(rng.choice(candidates))
        path[i+1:]=path[i+1:][::-1]


def districts(g,path):
    d=g.N//3
    return tuple(sorted(sum(1<<q for q in path[i:i+d]) for i in (0,d,2*d)))


def run(n,samples):
    g=Grid(n);rng=random.Random(292312+n);path=snake(n)
    seen=set();out=Counter();few=None;pair_counts=Counter()
    for _ in range(samples):
        for _ in range(20):bite(g,path,rng)
        state=districts(g,path)
        if state in seen:continue
        seen.add(state)
        sw=[g.swap(a,b) for a,b in combinations(state,2)]
        moves=sum(bool(x) for x in sw)
        out[moves]+=1
        if few is None or moves<few[0]:few=moves,state
        if moves==0:
            flags=[]
            for a,b in combinations(state,2):
                status,work=g.split(a,b,120000)
                flags.append(status)
                if status=="alternative":break
            pair_counts[tuple(flags)]+=1
            if all(f in ("separate","unique") for f in flags):
                print("ISOLATED",n,state,flags,flush=True)
                raise SystemExit(2)
    print("n",n,"states",len(seen),"pairs_with_swap",sorted(out.items()),
          "no_swap_state_replays",dict(pair_counts),"minimum_witness_masks",few,flush=True)


if __name__=="__main__":
    for n in (6,9,12):
        run(n,int(sys.argv[1]) if len(sys.argv)>1 else 16000)
