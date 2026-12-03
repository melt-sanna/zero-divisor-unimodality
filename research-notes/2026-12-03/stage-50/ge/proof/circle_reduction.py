"""Exact direct routing check for complementary activity and circle smoothing."""
from itertools import product
from collections import Counter
from random import Random


def normalize(words):
    labels = sorted({x for word in words for x in word})
    renumber = {x: i for i,x in enumerate(labels)}
    return [[renumber[x] for x in word] for word in words]


def raw(words):
    if any(not w for w in words[2:]):
        return (0,0,0)
    words = normalize(words)
    count = Counter(x for w in words for x in w)
    n = len(count)
    assert all(k == 2 for k in count.values())
    occurrence = Counter()
    wiring = {}
    for i,word in enumerate(words):
        ends = []
        for x in word:
            j = 4*x+2*occurrence[x]
            occurrence[x] += 1
            ends += [j,j+1]
        if i < 2:
            ends = [4*n+2*i]+ends+[4*n+2*i+1]
        else:
            ends = ends[1:]+ends[:1]
        for u,v in zip(ends[::2],ends[1::2]):
            wiring[u],wiring[v] = v,u
    tables = [[0]*(1<<n) for _ in range(3)]
    for settings in product((1,2,3),repeat=n):
        def trace(start):
            here = wiring[4*n+start]
            steps = 0
            while here < 4*n:
                here = wiring[here ^ settings[here//4]]
                steps += 1
            return here-4*n,steps
        end,left = trace(0)
        _,right = trace(2 if end == 1 else 1)
        if left+right == 2*n:
            mask = sum(1 << i for i,s in enumerate(settings) if s != 1)
            tables[end-1][mask] += 1
    return tuple(sum(x*y for x,y in zip(tables[i],reversed(tables[j])))
                 for i,j in ((0,1),(0,2),(1,2)))


def reduced(words):
    for v,word in enumerate(words[2:],2):
        if len(word) > 3:
            continue
        if len(word) < 2 or len(set(word)) < len(word):
            return (0,0,0)
        rest = [w for i,w in enumerate(words) if i != v]
        if len(word) == 2:
            small = [[x for x in w if x not in word] for w in rest]
            return tuple(8*x for x in raw(small))
        total = [0,0,0]
        for leaf in word:
            left,right = [x for x in word if x != leaf]
            small = [[left if x == right else x for x in w if x != leaf]
                     for w in rest]
            for i,x in enumerate(raw(small)):
                total[i] += 4*x
        return tuple(total)
    return None


def main():
    rng = Random(24819)
    n_reduced = n_sparse = equality = informative = 0
    for n in range(1,9):
        for _ in range(26):
            h = rng.randrange(0,min(5,n)+1)
            words = [[] for _ in range(h+2)]
            for x in range(n):
                for _ in range(2):
                    words[rng.randrange(h+2)].append(x)
            for w in words:
                rng.shuffle(w)
            counts = raw(words)
            expected = reduced(words)
            if expected is not None:
                assert expected == counts,(words,counts,expected)
                n_reduced += 1
                informative += max(counts)>0
            if n <= 2*h+2:
                assert 2*max(counts) <= sum(counts),(words,counts)
                equality += max(counts)>0 and 2*max(counts)==sum(counts)
                n_sparse += 1
    print('fixed-seed direct comparisons',n_reduced,'nonzero',informative)
    print('sparse marked graphs',n_sparse,'nonzero triangle equalities',equality)
    for words in ([[0,1,2],[3,4],[0,3,1],[2,4]],
                  [[0,1,2],[0,4],[1,3,4],[2,3]],
                  [[0,1],[2,3],[0,2,4],[1,3,4]]):
        assert raw(words) == reduced(words)
        print('words',words,'AB AC BC',raw(words))


if __name__ == '__main__':
    main()
