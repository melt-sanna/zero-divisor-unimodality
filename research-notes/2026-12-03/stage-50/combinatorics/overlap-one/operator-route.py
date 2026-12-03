"""Fixed transfer in the translated monomial basis, using integer phase operators."""
from collections import defaultdict
from itertools import product
from math import comb
from hankel import counts, literal


def diagonal(state, axis, c, k):
    result = defaultdict(int)
    for index, weight in state.items():
        j = index[axis]
        for h in range(min(j, k) + 1):
            dest = list(index)
            dest[axis] -= h
            result[tuple(dest)] += weight * comb(j, h) * comb(j+c-h, k-h)
    return result


def multiply(state, axis, k):
    result = defaultdict(int)
    for index, weight in state.items():
        for h in range(k+1):
            dest = list(index)
            dest[axis] += h
            result[tuple(dest)] += weight * comb(k, h)
    return result


def scan(state):
    result = defaultdict(int)
    for (u,v), weight in state.items():
        for total in (v, v-1):
            for i in range(total+1):
                result[u+i,total-i] += weight
    return result


def step(state, a, b, g):
    state = diagonal(state, 0, 2*a+g, a)
    state = multiply(state, 1, b)
    for _ in range(g):
        state = scan(state)
    state = diagonal(state, 1, b, b)
    return multiply(state, 0, a+g)


if __name__ == "__main__":
    checks = 0
    for a,b,g in product(range(3), range(3), range(1,5)):
        state = {(0,0):1}
        for r,m in enumerate(counts(a,b,g,5)):
            assert state[0,0] == m, (a,b,g,r)
            checks += 1
            if r < 5:
                state = step(state,a,b,g)
    print("integer return comparisons:", checks)
    for h in range(1,5):
        state = {(0,0):1}
        for _ in range(h-1):
            state = step(state,1,1,3)
        assert state[0,0] == literal(1,1,3,h)
    print("literal poset comparisons:", 4)
    basis = [(0,0),(1,0),(0,1)]
    columns = [step({index:1},1,1,3) for index in basis]
    block = [[col.get(index,0) for col in columns] for index in basis]
    print("minimal block:", block)
    def minor(i,j,k,l):
        return block[i][k]*block[j][l]-block[i][l]*block[j][k]
    signs = [[minor(i,j,k,l) for k,l in [(0,2),(1,2)]] for i,j in [(0,1),(0,2)]]
    assert signs == [[1125,-1275],[750,150]]
    print("order obstruction:", signs)

    indices = [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    single = [scan({h:1}) for h in indices]
    block = [[col.get(h,0) for col in single] for h in indices]
    one = [[minor(i,j,k,l) for k,l in [(1,5),(2,4)]] for i,j in [(1,2),(1,3)]]
    assert one == [[1,-1],[1,1]]
    print("one-scan order obstruction:", one)
