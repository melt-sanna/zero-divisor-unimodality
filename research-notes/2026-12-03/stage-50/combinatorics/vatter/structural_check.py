"""Independent exact checks for the maximum-part tail and weighted-slope obstruction."""
from functools import cache


def convolve(a, b):
    result = [0] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i+j] += x*y
    return tuple(result)


@cache
def ranks(w):
    if not w:
        return (1,)
    maximum = max(w)
    pivot = w.index(maximum)
    a, b = ranks(w[:pivot]), ranks(w[pivot+1:])
    product = convolve(a, b)
    result = [0]*(sum(w)+1)
    for arm in (a, b):
        for i, x in enumerate(arm):
            result[i] += x
    for i, x in enumerate(product):
        result[i] -= x
        for t in range(1, maximum+1):
            result[i+t] += x
    return tuple(result)


def greedy(w):
    # Each possible first letter has a unique earliest matching position.
    suffix = [(1,)]*(len(w)+1)
    for i in reversed(range(len(w))):
        coeffs = [1]+[0]*sum(w[i:])
        previous = 0
        for j in range(i, len(w)):
            for letter in range(previous+1, w[j]+1):
                for k, x in enumerate(suffix[j+1]):
                    coeffs[k+letter] += x
            previous = max(previous, w[j])
        suffix[i] = tuple(coeffs)
    return suffix[0]


def compositions(n):
    if not n:
        yield ()
    for k in range(1, n+1):
        for rest in compositions(n-k):
            yield (k,)+rest


def unimodal(a):
    peak = a.index(max(a))
    return all(a[i] <= a[i+1] for i in range(peak)) and all(
        a[i] >= a[i+1] for i in range(peak,len(a)-1))


def main():
    tested = 0
    for n in range(1,15):
        for w in compositions(n):
            a = greedy(w)
            assert a == ranks(w)
            m = max(w)
            s = n-m
            if m >= s-3:
                assert unimodal(a)
                tested += 1
            if m < s:
                assert all(a[i] >= a[i+1] for i in range(s,n))
    print('Through weight 14, checked dominant-peak instances:',tested)
    arm = (1,)*18+(4,2,1,3,3,2,1,3,1)
    assert ranks(arm) == greedy(arm)
    reverse = convolve(greedy(arm), (1,1))[::-1]
    u = [max(0,x-(reverse[i-1] if i else 0)) for i,x in enumerate(reverse)]
    weighted = [(1<<i)*x for i,x in enumerate(u)]
    print('first weighted maximum:',weighted.index(max(weighted)))
    print('positive increments through last nonzero:',u[:18])
    print('u[13], later sum:',u[13],sum(u[14:]))
    assert weighted.index(max(weighted)) == 10
    assert reverse[18]-reverse[13] == 12 > u[13]
    assert u[13] == 11 < sum(u[14:]) == 12


if __name__ == '__main__':
    main()

