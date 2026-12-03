"""Exact principal ideals in generalized subword order and a long run of ones."""
from itertools import product


def poly(word):
    """Greedy first positions. Each summand accounts for disjoint words."""
    suffix = [[1] for _ in range(len(word)+1)]
    weight = 0
    for i in range(len(word)-1, -1, -1):
        weight += word[i]
        row = [1] + [0]*weight
        seen = 0
        for j in range(i, len(word)):
            if word[j] <= seen:
                continue
            src = suffix[j+1]
            diff = [0]*(len(src)+word[j]+1)
            for n, count in enumerate(src):
                diff[n+seen+1] += count
                diff[n+word[j]+1] -= count
            running = 0
            for n in range(len(diff)-1):
                running += diff[n]
                row[n] += running
            seen = word[j]
        suffix[i] = row
    return suffix[0]


def multiply(a,b):
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out


def minus(a,b):
    return [x-(b[i] if i<len(b) else 0) for i,x in enumerate(a)]


def long_ones(u,v,m):
    eu = minus(poly(u), poly(u[:-1])) if u else [1]
    ev = minus(poly(v), poly(v[1:])) if v else [1]
    f = poly(u+v)
    e = multiply(eu,ev)
    result = f + [0]*m
    carry = 0
    for k in range(len(result)):
        if 0 <= k-1 < len(e):
            carry += e[k-1]
        if 0 <= k-m-1 < len(e):
            carry -= e[k-m-1]
        result[k] += carry
    return result


def enumerated(w):
    words = {()}
    for a in w:
        words |= {v+(x,) for v in words for x in range(1,a+1)}
    return [sum(sum(v)==k for v in words) for k in range(sum(w)+1)]


def test():
    cases = joins = 0
    for n in range(6):
        for w in product(range(1,5),repeat=n):
            assert poly(w) == enumerated(w)
            cases += 1
            for i in range(n+1):
                for m in (1,3,7):
                    assert poly(w[:i] + (1,)*m + w[i:]) == long_ones(w[:i],w[i:],m)
                    joins += 1
    print('explicit distinct-subword enumerations',cases,'central insertion identities',joins)


if __name__=='__main__':
    test()
