"""List every labelled one-to-four-vertex core with unlabelled external ports."""
from collections import Counter
from itertools import combinations_with_replacement, product


def cores(n):
    cells = list(combinations_with_replacement(range(n),2))
    for ports in product(range(5),repeat=n):
        if sum(ports)!=4:
            continue
        def visit(i, remaining, edges):
            if i==len(cells):
                if any(remaining):
                    return
                joined = {0}
                for _ in range(n):
                    for a,b in edges:
                        if a in joined or b in joined:
                            joined.update((a,b))
                if len(joined)==n:
                    yield ports, edges
                return
            a,b = cells[i]
            allowed = remaining[a]//2 if a==b else min(remaining[a],remaining[b])
            for k in range(allowed+1):
                r = remaining.copy()
                r[a]-=k
                r[b]-=k
                yield from visit(i+1,r,edges+[(a,b)]*k)
        yield from visit(0,[4-k for k in ports],[])


def main():
    for n in range(1,5):
        tally = Counter()
        for ports,edges in cores(n):
            if max(ports)>=2:
                case = "at least two ports on a vertex"
            elif any(a==b for a,b in edges):
                case = "loop"
            elif len(set(edges))!=len(edges):
                case = "parallel edges"
            else:
                assert n==4 and all(k==1 for k in ports)
                assert set(edges)=={(a,b) for a in range(4) for b in range(a+1,4)}
                case = "K4"
            tally[case]+=1
        print("vertices",n,"connected labelled cores",sum(tally.values()),dict(tally))


if __name__=="__main__":
    main()
