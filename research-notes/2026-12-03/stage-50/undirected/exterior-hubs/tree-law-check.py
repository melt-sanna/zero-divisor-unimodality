from itertools import zip_longest
import random


def add(left, right):
    return tuple(x + y for x, y in zip_longest(left, right, fillvalue=0))


def scale(poly, factor):
    return tuple(factor * x for x in poly)


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] += x * y
    return tuple(result)


def merge(parent, child):
    clean, dirty = parent
    child_clean, child_dirty = child
    base = multiply((2, 1), child_clean)
    next_clean = multiply(clean, add(base, child_dirty))
    next_dirty = add(multiply(dirty, add(base, scale(child_dirty, 3))),
                     scale(multiply(clean, child_dirty), 2))
    return next_clean, next_dirty


def log_concave(poly):
    return all(b*b >= a*c for a, b, c in zip(poly, poly[1:], poly[2:]))


def test():
    rng = random.Random(8)
    for trial in range(20000):
        size = rng.randrange(3, 55)
        odds = [rng.choice([0, 1, 2, 8, 26, 80, 728]) for _ in range(size)]
        states = [((1,), (value,)) for value in odds]
        parents = []
        for child in range(size - 1, 0, -1):
            parent = rng.randrange(child)
            parents.append(parent)
            states[parent] = merge(states[parent], states[child])
        clean, dirty = states[0]
        full = add((0,) + clean, dirty)
        assert all(map(log_concave, [clean, dirty, full])), (trial, odds, parents)
    print('20000 random rooted trees passed all three log-concavity checks')


if __name__ == '__main__':
    test()
