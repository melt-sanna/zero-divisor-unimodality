"""Unipotent output multiplicities for every truncation of projective geometry."""
from collections import Counter
from functools import cache
from math import factorial, prod
from pathlib import Path
import sys

import sympy

sys.path.insert(0, str(Path(__file__).resolve().parent / 'uniform'))
from kronecker import partitions, terms


@cache
def shapes(n):
    return tuple(partitions(n))


@cache
def columns(lam):
    return tuple(sum(x >= j for x in lam) for j in range(1, max(lam, default=0)+1))


def contained(mu, lam):
    return len(mu) <= len(lam) and all(x <= y for x, y in zip(mu, lam))


@cache
def kostka(lam, mu):
    if not mu:
        return int(not lam)
    if len(mu) == 1:
        return int(mu == lam)
    k = sum(lam) - mu[-1]
    return sum(kostka(nu, mu[:-1]) for nu in shapes(k)
               if contained(nu, lam) and all(x <= y for x, y in zip(lam[1:], nu + (0,)*len(lam))))


@cache
def choose(n, k, q):
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return choose(n-1, k, q) + q**(n-k)*choose(n-1, k-1, q)


@cache
def subcount(lam, mu, q):
    """Birkhoff count of submodules of isomorphism type mu."""
    if not contained(mu, lam):
        return 0
    outer = columns(lam)
    inner = columns(mu) + (0,)*(len(outer)+1-len(columns(mu)))
    return prod(q**(inner[i+1]*(h-inner[i])) *
                choose(h-inner[i+1], inner[i]-inner[i+1], q)
                for i, h in enumerate(outer))


@cache
def local_choices(d, lam, bound, q):
    return tuple((d*k, mu, subcount(lam, mu, q**d))
                 for k in range(min(sum(lam), bound//d)+1) for mu in shapes(k)
                 if contained(mu, lam))


@cache
def subtypes(typ, k, q):
    if not typ:
        return {(): 1} if k == 0 else {}
    d, lam = typ[-1]
    out = Counter()
    for size, mu, count in local_choices(d, lam, k, q):
        for rest, ways in subtypes(typ[:-1], k-size, q).items():
            sub = tuple(sorted(rest + ((d, mu),))) if mu else rest
            out[sub] += count * ways
    return out


@cache
def flags(typ, quotients, q):
    if len(quotients) <= 1:
        return 1
    short = quotients[:-1]
    return sum(v * flags(sub, short, q) for sub, v in subtypes(typ, sum(short), q).items())


@cache
def types(n, least=1):
    if n == 0:
        return ((),)
    answers = []
    for size in range(least, n+1):
        for d in range(1, size+1):
            if size % d:
                continue
            for lam in shapes(size//d):
                item = (d, lam)
                for rest in types(n-size, size):
                    if rest and rest[0][0]*sum(rest[0][1]) == size and item > rest[0]:
                        continue
                    answers.append((item,) + rest)
    return tuple(answers)


@cache
def primary_count(d, q):
    if d == 1:
        return q-1
    return sum(int(sympy.mobius(e)) * q**(d//e) for e in sympy.divisors(d)) // d


def classes(typ, q):
    number = 1
    for d, k in Counter(d for d, lam in typ).items():
        n = primary_count(d, q)
        if k > n:
            return 0
        number *= prod(range(n-k+1, n+1))
    return number // prod(factorial(k) for k in Counter(typ).values())


@cache
def central(lam, q):
    exponent = sum(h*h for h in columns(lam))
    value = 1
    for k in Counter(lam).values():
        for j in range(1, k+1):
            exponent -= j
            value *= q**j - 1
    return value * q**exponent


@cache
def degree(lam, q):
    power = sum(i*m for i,m in enumerate(lam))
    den = prod(q**(m-j + columns(lam)[j]-i-1)-1
               for i,m in enumerate(lam) for j in range(m))
    return q**power * prod(q**j-1 for j in range(1, sum(lam)+1)) // den


def unipotents(n, q):
    labels = shapes(n)
    order = central((1,)*n, q)
    weights, table = [], []
    for typ in types(n):
        count = classes(typ, q)
        if not count:
            continue
        stab = prod(central(lam, q**d) for d, lam in typ)
        factor, rem = divmod(order, stab)
        assert not rem
        weights.append(count*factor)
        chi = []
        for j, lam in enumerate(labels):
            val = flags(typ, tuple(reversed(lam)), q)
            chi.append(val-sum(kostka(nu, lam)*x for nu, x in zip(labels[:j], chi)))
        if typ == ((1, (1,)*n),):
            assert chi == [degree(lam, q) for lam in labels]
        table.append(chi)
    assert sum(weights) == order
    for a in range(len(labels)):
        for b in range(a+1):
            assert sum(w*c[a]*c[b] for w, c in zip(weights,table)) == order*(a==b)
    return labels, order, weights, table


def values(n, q):
    labels, order, weights, table = unipotents(n, q)
    answers = {}
    for r in range(5, n+1):
        marked = [[labels.index(lam) for lam in terms(r,n,i)] for i in range(r//2+1)]
        rows = [[sum(c[j] for j in col) for col in marked] for c in table]
        for i in range(1, r//2):
            for j in range(i, r//2):
                gap = [w*(c[i]*c[j]-c[i-1]*c[j+1]) for w, c in zip(weights, rows)]
                for h, lam in enumerate(labels):
                    val, rem = divmod(sum(x*c[h] for x, c in zip(gap, table)), order)
                    assert not rem and val >= 0, (n,q,r,i,j,lam,val,rem)
                    answers[r,i,j,lam] = val
    for f in (choose, subcount, local_choices, subtypes, flags, central, degree):
        f.cache_clear()
    return answers


def all_fields(n):
    # A finite difference of order j is the coefficient in binom(q-2,j).
    bound = n*(n-1)
    differences = {}
    for q in range(2, bound+3):
        for key, val in values(n, q).items():
            col = differences.setdefault(key, [])
            j = 0
            while j < len(col):
                val, col[j] = val-col[j], val
                j += 1
            # Only the *first* entry at this order is the coefficient of interest.
            if val < 0:
                raise ValueError(('negative Newton coefficient (not a counterexample)',n,key,j,val))
            col.append(val)
    print('n', n, 'field sizes via polynomial identity: all prime powers',
          'unipotent inequalities', len(differences), 'degree bound', bound, flush=True)


if __name__ == '__main__':
    n = int(sys.argv[1])
    if len(sys.argv) > 2:
        q = int(sys.argv[2])
        data = values(n, q)
        print('n,q', n, q, 'unipotent inequalities', len(data),
              'smallest multiplicity', min(data.values(), default=None))
    else:
        all_fields(n)
