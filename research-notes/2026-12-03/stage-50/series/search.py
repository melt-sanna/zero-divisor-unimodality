"""Exact plane two-terminal series-parallel network search, using Kronecker packing."""
import argparse
import itertools
import random
from fractions import Fraction


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--exhaustive', type=int, default=10)
    parser.add_argument('--max-edges', type=int, default=96)
    parser.add_argument('--trials', type=int, default=30000)
    parser.add_argument('--seed', type=int, default=58127)
    args = parser.parse_args()
    rng = random.Random(args.seed)
    width = (max(args.max_edges, args.exhaustive) // 8 + 1) * 8
    unit = 1 << width
    leaf = (1, unit, 'e', 1)
    best = None
    best_shape = None
    min_weights = []
    checks = 0

    def combine(a, b, op):
        c, d, sa, na = a
        f, g, sb, nb = b
        mixed = c*g + d*f
        if op == 's':
            u, v = c*f, mixed+d*g
        else:
            u, v = ((c*f) << width) + (mixed >> width), (d*g) >> width
        return u, v, op+'('+sa+','+sb+')', na+nb

    def coeffs(n):
        data = n.to_bytes((n.bit_length()+7)//8, 'little')
        step = width//8
        return [int.from_bytes(data[i:i+step], 'little') for i in range(0,len(data),step)]

    def check(a):
        nonlocal best, best_shape, checks, min_weights
        c, d, shape, n = a
        w = coeffs(c+d)
        assert sum(w) == 1 << n
        checks += 1
        if any(v > u for u,v in zip(w[w.index(max(w)):],w[w.index(max(w))+1:])) or any(v<u for u,v in zip(w,w[1:w.index(max(w))+1])):
            raise RuntimeError(('valley',shape,w))
        score = 0
        for i in range(1,len(w)-1):
            numerator = w[i-1]*w[i+1]
            denominator = w[i]**2
            if best is None or numerator*best.denominator > denominator*best.numerator:
                best = Fraction(numerator,denominator)
                best_shape, min_weights = (shape,i,n), w[i-1:i+2]
            score = max(score,numerator/denominator)
        return score

    def brute(shape):
        # Build an edge list by gluing explicit terminals, then enumerate subsets.
        tokens = iter(shape)
        edges = []
        vertices = itertools.count(2)
        def visit(s,t):
            op = next(tokens)
            if op == 'e':
                edges.append((s,t))
                return
            assert next(tokens)=='('
            m = next(vertices) if op=='s' else t
            visit(s,m)
            assert next(tokens)==','
            visit(m if op=='s' else s,t)
            assert next(tokens)==')'
        visit(0,1)
        size = next(vertices)
        sums = [0,0]
        for mask in range(1<<len(edges)):
            parent = list(range(size))
            def find(i):
                while i!=parent[i]:
                    i=parent[i]
                return i
            rank=0
            for i,(u,v) in enumerate(edges):
                if mask>>i&1:
                    u,v=find(u),find(v)
                    if u!=v:
                        parent[u]=v
                        rank+=1
            degree=size-1+mask.bit_count()-2*rank
            sums[int(find(0)!=find(1))]+=1<<(degree*width)
        return tuple(sums)

    levels = [[],[leaf]]
    for n in range(2,args.exhaustive+1):
        unique={}
        for k in range(1,n//2+1):
            for a in levels[k]:
                for b in levels[n-k]:
                    for op in 'sp':
                        t=combine(a,b,op)
                        unique.setdefault(t[:2],t)
        levels.append(list(unique.values()))
        for a in levels[-1]:
            check(a)
            if n<=7:
                assert brute(a[2])==a[:2]
        print('edges',n,'distinct terminal states',len(unique),flush=True)
    pool=[a for level in levels for a in level]
    elite=[]
    oversized=0
    max_seen=0
    for _ in range(args.trials):
        def pick():
            if elite and rng.random()<0.34:
                return rng.choice(elite)[1]
            return rng.choice(pool)
        a=pick()
        b=a if rng.random()<0.14 else pick()
        if a[3]+b[3]>args.max_edges:
            oversized+=1
            b=rng.choice(levels[rng.randint(1,min(args.exhaustive,args.max_edges-1))])
            if a[3]+b[3]>args.max_edges:
                a=rng.choice(pool[:min(50,len(pool))])
        if a[3]+b[3]>args.max_edges:
            continue
        t=combine(a,b,rng.choice('sp'))
        max_seen=max(max_seen,t[3])
        score=check(t)
        if len(elite)<32 or score>elite[0][0]:
            if all(t[:2]!=entry[1][:2] for entry in elite):
                elite.append((score,t))
                elite.sort(key=lambda entry:entry[0])
                elite=elite[-32:]
        if rng.random()<0.32:
            pool.append(t)
    print('seed',args.seed,'checks',checks,'max_edges_seen',max_seen,'resampled',oversized)
    print('highest adjacent product / center squared',best, float(best))
    print('centered triple',min_weights,'network,index,edges',best_shape)


if __name__=='__main__':
    main()
