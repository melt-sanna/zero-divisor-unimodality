"""Flag-linear incidence-algebra calculation of Z and sign-normalized inverse Z."""
from functools import cache
from itertools import accumulate
from math import comb, prod


@cache
def compositions(r):
    if not r:
        return [()]
    return [(i,)+tail for i in range(1,r+1) for tail in compositions(r-i)]


def shifted_add(target, source, degree, factor=1):
    for j, value in enumerate(source):
        target[degree+j] += factor*value


@cache
def kl(word):
    if not word:
        return (1,)
    rank = sum(word)
    rhs = [0]*(rank+1)
    for k in range(1,len(word)+1):
        tail = kl(word[k:])
        # chi(prefix)=mu(prefix)+mu(prefix without last)*t^last.
        shifted_add(rhs, tail, 0, (-1)**k)
        shifted_add(rhs, tail, word[k-1], (-1)**(k-1))
    return tuple(rhs[rank-i] for i in range((rank-1)//2+1))


@cache
def kl_inverse(word):
    if not word:
        return (1,)
    out = [0]*(sum(word)+1)
    for k in range(1,len(word)+1):
        for i, coeff in enumerate(kl(word[:k])):
            shifted_add(out, kl_inverse(word[k:]), i, -coeff)
    return tuple(out)


@cache
def z_terms(word, inverse):
    r = sum(word)
    out = [0]*(r+1)
    if inverse:
        for k in range(len(word)+1):
            shifted_add(out, kl_inverse(word[:k]), sum(word[k:]), (-1)**(r+len(word)-k))
    else:
        shifted_add(out, kl(word), 0)
        if word:
            shifted_add(out, kl(word[1:]), word[0])
    return tuple(out)


def invariants(r, flag):
    ordinary, inverse = [0]*(r+1), [0]*(r+1)
    for word in compositions(r):
        value = flag(tuple(accumulate(word[:-1])))
        for side, target in enumerate((ordinary,inverse)):
            shifted_add(target, z_terms(word,side), 0, value)
    assert ordinary == ordinary[::-1] and inverse == inverse[::-1]
    return ordinary, inverse


def affine(q, m):
    point = q**4
    line = q**3*(q**3+q**2+q+1)
    plane = q**2*(q**2+1)*(q**2+q+1)
    added_line = point*m+comb(m,2)
    triple = point*comb(m,2)+comb(m,3)
    enlarged = m*q**2*(q**2+1)
    flags = {():1, (1,):point+m, (2,):line+added_line, (3,):plane+triple,
             (1,2):q*line+2*added_line, (1,3):q*q*plane+enlarged+3*triple,
             (2,3):(q*q+q)*plane+q*q*enlarged+3*triple,
             (1,2,3):q*(q*q+q)*plane+2*q*q*enlarged+6*triple}
    return flags.__getitem__


def product_flag(r, left, s, right):
    @cache
    def paths(ranks, a=0, b=0):
        if not ranks:
            return [((),())]
        total = ranks[0]
        out = []
        for x in range(max(a,total-s), min(r,total-b)+1):
            y = total-x
            sx = (x,) if a<x<r else ()
            sy = (y,) if b<y<s else ()
            for left_ranks, right_ranks in paths(ranks[1:],x,y):
                out.append((sx+left_ranks,sy+right_ranks))
        return out
    @cache
    def flag(ranks):
        return sum(left(x)*right(y) for x,y in paths(ranks))
    return flag


def gaps(values):
    return [values[i]**2-values[i-1]*values[i+1] for i in range(1,len(values)-1)]


def klein_square(q, rank=7):
    single = affine(q,(q*q+1)//2)
    return invariants(rank,product_flag(4,single,4,single))


def main():
    for r in range(1,9):
        def boolean_flag(ranks):
            return prod(comb(r-a,b-a) for a,b in zip((0,)+ranks,ranks))
        boolean = [comb(r,i) for i in range(r+1)]
        assert invariants(r,boolean_flag)==(boolean,boolean)
    z,y = klein_square(97)
    print("Truncation to rank 7 of the double affine Klein matroid at q=97")
    print("Z =",z)
    print("Y =",y)
    print("ordinary 9*z2^2-z1*z3 =",9*z[2]**2-z[1]*z[3])
    print("inverse LC gaps through the midpoint =",gaps(y)[:3])
    assert 9*z[2]**2 < z[1]*z[3]
    single = affine(3,5)
    z0,y0 = invariants(4,single)
    square = lambda p: [sum(p[i]*p[k-i] for i in range(max(0,k-4),min(k,4)+1)) for k in range(9)]
    assert klein_square(3,8) == (square(z0),square(y0))
    print("Boolean ranks 1..8 and untruncated direct-square control passed.")


if __name__ == "__main__":
    main()
