"""Ordinary three-rail chains with arbitrary rotated double-edge segments."""
from functools import cache
from random import Random

from four_port import BASE, unpack


def matchings(ports):
    if not ports:
        yield ()
        return
    first, *rest = ports
    for j, other in enumerate(rest):
        for pairs in matchings(rest[:j] + rest[j+1:]):
            yield ((first,other),) + pairs


MATCH = list(matchings(list(range(6))))
IDENTITY = MATCH.index(((0,3),(1,4),(2,5)))


@cache
def action(pair):
    i, j = pair
    rows = []
    for pairs in MATCH:
        mate = dict(pairs)
        mate.update({b:a for a,b in pairs})
        swap = {i:j, j:i}
        crossed = tuple(sorted(tuple(sorted((swap.get(a,a),swap.get(b,b)))) for a,b in pairs))
        loops = mate[i] == j
        capped = pairs if loops else tuple(sorted(
            [(a,b) for a,b in pairs if i not in (a,b) and j not in (a,b)]
            + [(i,j),tuple(sorted((mate[i],mate[j])))]))
        rows.append((MATCH.index(crossed),MATCH.index(capped), BASE if loops else 1))
    return rows


def step(state,pair,segment):
    a,b,c = segment
    new = [a*z for z in state]
    for z,(cross,cap,extra) in zip(state,action(pair)):
        new[cross] += b*z
        new[cap] += c*z*extra
    return new


def closure_factors(pairs):
    factors = []
    for row in MATCH:
        groups = [{i} for i in range(6)]
        for a,b in pairs + row:
            u = next(g for g in groups if a in g)
            v = next(g for g in groups if b in g)
            if u != v:
                groups.remove(v)
                u.update(v)
        factors.append(BASE**len(groups))
    return factors


CLOSE = [closure_factors(p) for p in MATCH]


def check(state,n):
    for factors in CLOSE:
        coeff = unpack(sum(v*f for v,f in zip(state,factors)))
        assert sum(coeff) == 3**n
        falling = False
        for a,b in zip(coeff,coeff[1:]):
            if a>b:
                falling = True
            if falling and a<b:
                raise RuntimeError((n,coeff))


def run():
    rng = Random(580632)
    segments = {}
    for size in range(1,17):
        single = 2**(size-1)
        cap = ((BASE+2)**size - 2**size)//BASE
        segments[size] = (single,single,cap)
    total = 0
    for trial in range(600):
        state = [int(i==IDENTITY) for i in range(15)]
        n = 0
        schedule = [(3,4),(3,5),(4,5)]
        rng.shuffle(schedule)
        for idx in range(24):
            width = rng.choice([1,2,3,4,8,16])
            if n+width>96:
                break
            pair = schedule[idx%3] if trial%2 else rng.choice(schedule)
            segment = rng.sample(segments[width],3)
            state = step(state,pair,segment)
            n += width
            if idx >= 2:
                check(state,n)
                total += 1
    print("three-rail chain prefixes",total,"closures",15*total)


if __name__ == "__main__":
    run()
