"""Check every top-left order ideal for the two small positive multiples of three."""

from itertools import combinations, combinations_with_replacement


def connected(s):
    if not s:
        return False
    stack=[min(s)]
    seen=set(stack)
    while stack:
        x,y=stack.pop()
        for q in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
            if q in s and q not in seen:
                stack.append(q)
                seen.add(q)
    return seen==s


def check(n):
    area=n*n//3
    board={(x,y) for x in range(n) for y in range(n)}
    stripe={(x,y) for x,y in board if x<n//3}
    tested=0
    for heights in combinations_with_replacement(range(n+1),n):
        if sum(heights)!=area:
            continue
        ideal={(x,y) for x,y in board if y<heights[n-1-x]}
        available=sorted(board-ideal,key=lambda p:(-p[0],p[1]))
        selected=set(available[:area])
        # The transposed copy can be used if a tiny board has a degenerate cut.
        alternatives=[(ideal,selected,stripe)]
        t=lambda s:{(y,x) for x,y in s}
        alt=t(ideal)
        other=set(sorted(board-alt,key=lambda p:(-p[0],p[1]))[:area])
        alternatives.append((ideal,t(other),t(stripe)))
        assert any(not (a&j or b&j) and all(connected(v) for v in
                   [a,b,j,board-a-j,board-b-j,board-a,board-b,board-j])
                   for a,j,b in alternatives),(heights,n)
        tested+=1
    print(n,tested,"all ideals have a common compatible district with a boundary stripe")


def stripes3():
    cells=frozenset((x,y) for x in range(3) for y in range(3))
    rows=frozenset(frozenset(p for p in cells if p[1]==i) for i in range(3))
    cols=frozenset(frozenset(p for p in cells if p[0]==i) for i in range(3))
    queue=[rows]
    dist={rows:0}
    for st in queue:
        for a,b in combinations(st,2):
            u=a|b
            if not connected(u):
                continue
            for group in combinations(u,3):
                c=frozenset(group)
                d=u-c
                if connected(c) and connected(d):
                    nxt=st-{a,b}|{c,d}
                    if nxt not in dist:
                        queue.append(nxt)
                        dist[nxt]=dist[st]+1
    print("3 by 3: stripe orientation distance",dist[cols],"reachable states",len(dist))


if __name__=="__main__":
    for side in (3,6):
        check(side)
    stripes3()
