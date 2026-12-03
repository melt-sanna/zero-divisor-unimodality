"""Check the constructive two-ReCom route for each offset on the rail cycle."""
from collections import deque


def connected(cells):
    if not cells:
        return False
    queue = deque([next(iter(cells))])
    seen = set(queue)
    while queue:
        r, c = queue.popleft()
        for v in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
            if v in cells and v not in seen:
                seen.add(v)
                queue.append(v)
    return len(seen) == len(cells)


def check(n):
    m = n//3
    k = m*n
    rail = {(r,0) for r in range(n)}
    core = [(r,c) for r in range(n) for c in
            (range(1,n) if r%2==0 else range(n-1,0,-1))]
    cycle = core + [(r,0) for r in reversed(range(n))]
    all_cells = set(cycle)
    assert len(all_cells) == 3*k
    for x,y in zip(cycle, cycle[1:]+cycle[:1]):
        assert sum(abs(a-b) for a,b in zip(x,y))==1
    top = {(r,c) for r in range(m) for c in range(n)}
    bottom = {(n-1-r,c) for r,c in top}
    for offset in range(k):
        rotated = cycle[offset:] + cycle[:offset]
        districts = [set(rotated[i:i+k]) for i in range(0,3*k,k)]
        mixed = [a for a in districts if a & rail]
        if len(mixed)==2:
            a=min(mixed,key=lambda a: len(a & rail))
            slab=bottom if (0,0) in a else top
        else:
            clean=[a for a in districts if not a & rail]
            early=min(clean,key=lambda a:min(core.index(v) for v in a))
            late=next(a for a in clean if a!=early)
            before=next(i for i,v in enumerate(core) if v in early)
            after=next(i for i,v in enumerate(reversed(core)) if v in late)
            a,slab=(early,bottom) if before<=after else (late,top)
        assert a.isdisjoint(slab) and connected(all_cells-a-slab), (n,offset)
    print(f'{n}x{n}: all {k} offsets pass')


if __name__=='__main__':
    for n in (6,12,18,24):
        check(n)
