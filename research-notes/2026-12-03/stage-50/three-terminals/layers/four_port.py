"""Compose ordinary quartic tangles with arbitrary port permutations."""
from itertools import permutations
from random import Random


MAX_N = 96
BITS = 160
BASE = 1 << BITS


def compose(left, right):
    a, b, c = left
    u, v, w = right
    return a*u+b*v, a*v+b*u, (a+b)*w+c*(u+v)+BASE*c*w


def unpack(p):
    result = []
    while p:
        result.append(p % BASE)
        p //= BASE
    return result


def inspect(n, state):
    worst = 0
    for cap in set(state):
        # All three closures: matched boundary creates two circles, others one.
        coeff = unpack(sum(state) + (BASE-1)*cap)
        assert sum(coeff) == 3**n
        best_left = 0
        best_right = list(reversed(coeff))
        for j in range(1, len(coeff)):
            best_right[j] = max(best_right[j], best_right[j-1])
        for j in range(1, len(coeff)-1):
            best_left = max(best_left, coeff[j-1])
            if coeff[j]:
                ratio = min(best_left, best_right[-j-2])/coeff[j]
                worst = max(worst, ratio)
                if min(best_left, best_right[-j-2]) > coeff[j]:
                    raise RuntimeError((n, state, cap, coeff))
    return worst


def run():
    rng = Random(580631)
    banks = {1: {(1,1,1): 0}}
    count = 0
    best = (0, 0)
    for n in range(2, MAX_N+1):
        bank = {}
        if n <= 9:
            for m in range(1, n//2+1):
                for left in banks[m]:
                    for right in banks[n-m]:
                        for a in set(permutations(left)):
                            for b in set(permutations(right)):
                                bank[tuple(sorted(compose(a,b)))] = 0
        else:
            for _ in range(180):
                m = rng.choice([1, n//2, rng.randrange(1,n)])
                a = rng.choice(list(banks[m]))
                b = a if m*2 == n and rng.randrange(2) else rng.choice(list(banks[n-m]))
                bank[tuple(sorted(compose(rng.sample(a,3), rng.sample(b,3))))] = 0
        for state in bank:
            bank[state] = inspect(n,state)
            best = max(best, (bank[state], n))
        count += len(bank)
        if n <= 9:
            print("complete", n, len(bank))
        else:
            top = sorted(bank, key=bank.get, reverse=True)[:7]
            top.extend(rng.sample(list(bank), min(22, len(bank))))
            bank = {key:bank[key] for key in top}
        banks[n] = bank
    print("states",count,"max-size",MAX_N,"best valley ratio",best)


if __name__ == "__main__":
    run()
