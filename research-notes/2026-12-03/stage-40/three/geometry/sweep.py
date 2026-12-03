"""Row-major sweep on a 6 by 6 board. Enumerate every connected extension of a frozen prefix."""
from random import Random
n=6
k=n*n//3
full=(1<<(n*n))-1
rng=Random(1049)
nbr=[sum(1<<(r*n+c) for r,c in ((i//n-1,i%n),(i//n+1,i%n),(i//n,i%n-1),(i//n,i%n+1)) if 0<=r<n and 0<=c<n) for i in range(n*n)]
def boundary(s):
    out=0
    while s:
        b=s&-s
        out|=nbr[b.bit_length()-1]
        s-=b
    return out
def connected(s):
    seen=s&-s
    while v:=boundary(seen)&s&~seen: seen|=v
    return bool(seen) and seen==s
def splits(total,seed):
    if seed&~total:return
    sets={seed}
    for _ in range(k-seed.bit_count()):
        nxt=set()
        for s in sets:
            m=boundary(s)&total&~s
            while m:
                b=m&-m;m-=b;nxt.add(s|b)
        sets=nxt
    for s in sets:
        if connected(total^s):yield s
def render(parts):
    return '\n'.join(''.join(next(chr(65+j) for j,s in enumerate(parts) if s>>i&1) for i in range(r*n,(r+1)*n)) for r in range(n))
def prefix(a):
    return ((a+1)&~a).bit_length()-1
def can_improve(parts):
    a=next(s for s in parts if s&1)
    need=(1<<(prefix(a)+1))-1
    for frozen in parts:
        if frozen&need:continue
        if next(splits(full^frozen,need),None) is not None:return True
    return False
def gen():
    p=[r*n+(c if r%2==0 else n-1-c) for r in range(n) for c in range(n)]
    for _ in range(3000):
        if rng.randrange(2):p.reverse()
        neighbors=[j for j in range(2,len(p)) if nbr[p[0]]>>p[j]&1]
        if neighbors:
            j=rng.choice(neighbors)
            p=p[j-1::-1]+p[j:]
        yield [sum(1<<i for i in p[j:j+k]) for j in range(0,len(p),k)]
if __name__=='__main__':
    for pp in gen():
        a=next(s for s in pp if s&1)
        if 5<=prefix(a)<k and not can_improve(pp):
            print(render(pp),prefix(a));break
