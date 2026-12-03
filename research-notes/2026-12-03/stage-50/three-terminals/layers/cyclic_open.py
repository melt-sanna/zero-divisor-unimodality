"""Count red-blue paths and closed circuits in ordinary open undirected graphs."""
from collections import Counter
from itertools import product
from math import prod

from check_forest_closure import matchings,local_map


def table(internal, leaves):
    ports = [[] for _ in leaves]
    colors = {}
    for e,(v,w) in enumerate(internal):
        ports[v].append(2*e)
        ports[w].append(2*e+1)
    n = len(internal)
    for v, row in enumerate(leaves):
        for color in row:
            ports[v].append(2*n)
            colors[2*n+1] = color
            n += 1
    choices = [list(matchings(p)) for p in ports]
    out = Counter()
    for settings in product(*choices):
        p = local_map(settings)
        seen = set()
        mixed = h = 0
        for start,color in colors.items():
            if start//2 in seen:
                continue
            edge = start
            while True:
                seen.add(edge//2)
                end = edge^1
                if end in colors:
                    break
                edge = p[end]
            mixed += color != colors[end]
        for e in range(len(internal)):
            if e in seen:
                continue
            edge = 2*e
            while edge//2 not in seen:
                seen.add(edge//2)
                edge = p[edge^1]
            h += 1
        out[h,mixed//2] += 1
    assert sum(out.values()) == prod(map(len,choices))
    return out


def rows(out):
    m = max(t for h,t in out)
    heights = sorted(set(h for h,t in out))
    result = {h:[out[h,j] for j in range(m+1)] for h in heights}
    result["ordinary"] = [sum(out[h,j] for h in heights) for j in range(m+1)]
    result["oriented"] = [sum(2**h*out[h,j] for h in heights) for j in range(m+1)]
    return result


def boundary(internal, leaf_counts):
    """Eliminate one vertex at a time, merging equal live pairings."""
    ports = [[] for _ in leaf_counts]
    pairs = []
    for v,w in internal:
        a = 2*len(pairs)
        ports[v].append(a)
        ports[w].append(a+1)
        pairs.append((a,a+1))
    ends = []
    for v,n in enumerate(leaf_counts):
        for _ in range(n):
            a = 2*len(pairs)
            ports[v].append(a)
            ends.append(a+1)
            pairs.append((a,a+1))
    states = {(tuple(pairs),0):1}
    for stubs in ports:
        choices = list(matchings(stubs))
        nxt = Counter()
        for (pairs,h),count in states.items():
            old = local_map((pairs,))
            for choice in choices:
                mates = old.copy()
                loops = h
                for a,b in choice:
                    u,v = mates[a],mates[b]
                    del mates[a],mates[b]
                    if u==b:
                        loops += 1
                    else:
                        mates[u],mates[v]=v,u
                key=tuple(sorted((a,b) for a,b in mates.items() if a<b))
                nxt[key,loops] += count
        states = nxt
    return ends,states


def four_red_search(internal,leaves,targets=None):
    from itertools import combinations
    ends,states = boundary(internal,leaves)
    lookup = {v:i for i,v in enumerate(ends)}
    raw = {}
    for (pairs,h),n in states.items():
        maskpairs = [1<<lookup[a] | 1<<lookup[b] for a,b in pairs]
        N,S,Q = raw.setdefault(h,[0,Counter(),Counter()])
        raw[h][0] += n
        for p in maskpairs:
            S[p] += n
        for p,q in combinations(maskpairs,2):
            Q[p|q] += n
    raw["ordinary"] = [sum(row[0] for row in raw.values()),
                       sum((row[1] for row in raw.values()),Counter()),
                       sum((row[2] for row in raw.values()),Counter())]
    for red in combinations(range(len(ends)),4):
        mask = sum(1<<i for i in red)
        pairs = [(1<<i)|(1<<j) for i,j in combinations(red,2)]
        for h,(N,S,Q) in raw.items():
            if targets is not None and h not in targets:
                continue
            s,q = sum(S[m] for m in pairs),Q[mask]
            if s*s<4*N*q:
                return h,red,(q,s-2*q,N-s+q)


def colored_table(internal,leaves,option_weights=None):
    """Frontier contraction; retain only the colors of already exposed leaves."""
    ports = [[] for _ in leaves]
    initial=[]
    stub=0
    for a,b in internal:
        ports[a].append(stub)
        ports[b].append(stub+1)
        initial.append((stub,stub+1))
        stub+=2
    for v,colors in enumerate(leaves):
        for color in colors:
            ports[v].append(stub)
            initial.append((stub,-1 if color=="R" else -2))
            stub+=1
    choices=[list(matchings(v)) for v in ports]
    if option_weights is None:
        option_weights=[[1]*len(opts) for opts in choices]
    total=prod(map(sum,option_weights))
    bits=total.bit_length()
    stride=1+sum(map(len,leaves))
    states={tuple(initial):1}
    for opts,weights in zip(choices,option_weights):
        following=Counter()
        for pairs,packed in states.items():
            orig=dict(pairs)
            orig.update((b,a) for a,b in pairs if b>=0)
            for opt,weight in zip(opts,weights):
                mates=orig.copy()
                delta=0
                for a,b in opt:
                    u,v=mates[a],mates[b]
                    del mates[a],mates[b]
                    if u==b:
                        delta+=stride
                    elif max(u,v)<0:
                        delta+=int(u!=v)
                    else:
                        if u>=0:mates[u]=v
                        if v>=0:mates[v]=u
                key=tuple(sorted((a,b) for a,b in mates.items() if b<0 or a<b))
                following[key]+=(weight*packed) << (bits*delta)
        states=following
    mask=(1<<bits)-1
    packed=states[()]
    out=Counter()
    index=0
    while packed:
        n=packed & mask
        if n:
            h,m=divmod(index,stride)
            out[h,m//2]+=n
        packed>>=bits
        index+=1
    assert sum(out.values())==total
    return out
