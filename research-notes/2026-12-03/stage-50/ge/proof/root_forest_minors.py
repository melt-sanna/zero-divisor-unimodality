"""Independent exact root-set forest-polynomial audit, using subset enumeration."""
from collections import Counter
from itertools import combinations, combinations_with_replacement


def evaluate(n,edges):
    forests = {r:[] for r in range(1 << n)}
    for present in range(1 << len(edges)):
        groups = [1<<i for i in range(n)]
        for i,(u,v) in enumerate(edges):
            if not present>>i & 1:
                continue
            a = next(g for g in groups if g>>u & 1)
            b = next(g for g in groups if g>>v & 1)
            if a == b:
                break
            groups.remove(a)
            groups.remove(b)
            groups.append(a|b)
        else:
            # Two bits per edge suffice for powers up to two in all products.
            monomial = sum(1 << (2*i) for i in range(len(edges)) if present>>i & 1)
            for r,entries in forests.items():
                if all((r & g).bit_count()==1 for g in groups):
                    entries.append(monomial)
    examined = strict = 0
    for p,q in combinations_with_replacement(forests,2):
        if (p&q) in (0,p,q):
            continue
        difference = Counter(a+b for a in forests[p] for b in forests[q])
        difference.subtract(a+b for a in forests[p&q] for b in forests[p|q])
        assert all(x >= 0 for x in difference.values())
        examined += 1
        strict += any(x>0 for x in difference.values())
    print('vertices',n,'edges',len(edges),'incomparable overlapping root pairs',examined,
          'strict polynomial differences',strict)


if __name__ == '__main__':
    evaluate(4,list(combinations(range(4),2)))
    evaluate(5,[(0,1),(0,1),(0,2),(1,3),(2,3),(3,4),(4,1),(2,2)])
    evaluate(6,[(0,1),(1,2),(0,2),(2,3),(3,4),(4,5),(5,3),(4,1),(1,5)])
