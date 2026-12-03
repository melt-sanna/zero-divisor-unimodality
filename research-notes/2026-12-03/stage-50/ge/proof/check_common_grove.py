"""Check the unoriented two-forest formula against complete transition enumeration."""
from collections import Counter
from itertools import combinations, product
from random import Random


class Union:
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, v):
        while self.parent[v] != v:
            self.parent[v] = self.parent[self.parent[v]]
            v = self.parent[v]
        return v

    def join(self, a, b):
        a, b = self.find(a), self.find(b)
        self.parent[a] = b
        return a != b


def grove_counts(n, edges):
    ports = list(range(n, n + 4))
    splits = Counter()
    for tree in combinations(range(len(edges)), n + 2):
        forest = Union(n + 4)
        if not all(forest.join(*edges[i]) for i in tree):
            continue
        residual = Union(n + 4)
        omitted = set(range(len(edges))).difference(tree)
        for i in omitted:
            residual.join(*edges[i])
        sizes = Counter(residual.find(v) for v in range(n + 4))
        edge_counts = Counter(residual.find(edges[i][0]) for i in omitted)
        terminals = Counter(residual.find(v) for v in ports)
        if any((edge_counts[r], terminals[r]) not in ((s, 0), (s-1, 1))
               for r, s in sizes.items()):
            continue
        side = tuple(v-n for v in ports if forest.find(v) == forest.find(ports[0]))
        other = tuple(v-n for v in ports if v-n not in side)
        key = min((side, other), key=lambda group: (len(group), group))
        splits[key] += 2**sum(terminals[r] == 0 for r in sizes)
    return splits


def routing_counts(n, edges):
    at = [[] for _ in range(n+4)]
    for i,(a,b) in enumerate(edges):
        at[a].append(2*i)
        at[b].append(2*i+1)
    counts = Counter()
    for choices in product(range(3), repeat=n):
        paths = Union(2*len(edges))
        for i in range(len(edges)):
            paths.join(2*i, 2*i+1)
        for ends, choice in zip(at,choices):
            a=ends[0]
            b=ends[choice+1]
            c,d=[v for v in ends if v!=a and v!=b]
            paths.join(a,b)
            paths.join(c,d)
        if len({paths.find(v) for v in range(2*len(edges))}) != 2:
            continue
        ports = [paths.find(ends[0]) for ends in at[n:]]
        counts[tuple(i for i in range(4) if ports[i] == ports[0])] += 1
    return counts


def verify():
    rng=Random(6127)
    tested=0
    examples=[]
    for n in range(1,8):
        for trial in range(12):
            stubs=[v for v in range(n) for _ in range(4)]
            rng.shuffle(stubs)
            edges=[(v,n+i) for i,v in enumerate(stubs[:4])]
            edges.extend(zip(stubs[4::2],stubs[5::2]))
            splits=grove_counts(n,edges)
            counts=routing_counts(n,edges)
            single=[splits[(i,)] for i in range(4)]
            assert len(set(single)) == 1, (edges,splits)
            assert all(counts[(0,j)] == single[0]+splits[(0,j)] for j in (1,2,3)), (edges,splits,counts)
            if len(set(counts[(0,j)] for j in (1,2,3)))==3 and len(examples)<3:
                examples.append((n,counts,single[0]))
            tested+=1
    print(f'{tested} labeled fixed-seed graphs: all singleton and routing identities exact')
    for n,counts,s in examples:
        print('n',n,'signature',[counts[(0,j)] for j in (1,2,3)],'common',s)


if __name__ == '__main__':
    verify()
