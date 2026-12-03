"""Certify unimodality with any number of extra hub edges."""
from check import N, BITS, SHIFT, MASK, signatures, times_linear
from itertools import combinations_with_replacement
from math import prod, comb


def differences(values):
    while values:
        if values[0]<0:
            return False
        values = [v-u for u,v in zip(values,values[1:])]
    return True


def certify(values):
    """Rule out a negative then positive difference on every integer in a range."""
    polys = []
    for vals in zip(*values):
        diff = list(vals)
        co = []
        while diff:
            co.append(diff[0])
            diff = [v-u for u,v in zip(diff,diff[1:])]
        polys.append(co)
    def test(lo,hi=None):
        n = len(values) if hi is None else min(len(values),hi-lo+1)
        def signs(c):
            def at(k):
                return sum(v*comb(k,j) for j,v in enumerate(c) if j<=k)
            forward = [at(lo+j) for j in range(n)]
            backward = [] if hi is None else [at(hi-j) for j in range(n)]
            seqs = [forward] + ([backward] if backward else [])
            return (any(differences(s) for s in seqs),
                    any(differences([-v for v in s]) for s in seqs))
        seen_possible_drop = False
        for c in polys:
            up,down = signs(c)
            if seen_possible_drop and not down:
                return False
            seen_possible_drop |= not up
        return True
    def interval(lo,hi):
        if test(lo,hi):
            return True
        if lo==hi:
            return False
        mid=(lo+hi)//2
        return interval(lo,mid) and interval(mid+1,hi)
    lo,hi=0,1
    while hi<2**32:
        if test(lo):
            return True
        if not interval(lo,hi):
            return False
        lo,hi=hi+1,2*hi+1
    return False

def main():
    sig = signatures()
    models = set()
    for (l,u,v),(r,w,z) in combinations_with_replacement(sig,2):
        odd = (l+r)%2
        b = (min(l+r,4*N-2-l-r)+odd)//2
        data = u*w+v*z+((u*z+v*w)<<(BITS*SHIFT))
        models.add((b,odd,data))
    for b,odd in sorted(set((b,odd) for b,odd,_ in models)):
        a = 2*N-1+odd-b
        # Each coefficient after factoring is polynomial of degree at most b in k.
        rows = []
        for k in range(b+1):
            lines = []
            for t in range(b+1):
                p = [prod(2*k+2*j+1 for j in range(t))]
                for j in [*range(a), *range(k+t,k+b)]:
                    p = times_linear(p,2*j)
                lines.append(p)
            rows.append(lines)
        for _,_,data in (m for m in models if m[:2]==(b,odd)):
            coeffs = []
            for k,lines in enumerate(rows):
                p = [0]*(a+b+3)
                for t,line in enumerate(lines):
                    if t<odd:
                        continue
                    for h in range(3):
                        weight = (data>>(BITS*((2*t-odd)*SHIFT+h))) & MASK
                        for i,c in enumerate(line,h):
                            p[i] += weight*c
                coeffs.append([v-u for u,v in zip(p,p[1:])])
            assert certify(coeffs), (b,data)
    print('All forward-difference certificates passed for',len(models),'models.')


if __name__ == '__main__':
    main()





