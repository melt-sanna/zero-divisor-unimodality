"""Full inverse Z of PG(r-1,q) minus PG(w-1,q), by two interval recurrences."""
from functools import cache
from math import comb


class Subspace:
    def __init__(self, q):
        self.q = q

    @cache
    def g(self, n, k):
        if not 0 <= k <= n:
            return 0
        if k == 0:
            return 1
        return self.g(n, k-1)*(self.q**(n-k+1)-1)//(self.q**k-1)

    def mu(self, n):
        return self.q**comb(n, 2)

    @cache
    def types(self, r, w):
        return [(f, d, self.g(w,d)*self.g(r-w,f-d)*self.q**((w-d)*(f-d)))
                for f in range(1,r+1)
                for d in range(max(0,f-r+w),min(f-1,w)+1)]

    def bottom_mu(self, r, w):
        return sum((-1)**d*self.g(w,d)*self.mu(r-d) for d in range(w+1))

    @cache
    def pg(self, n):
        return [self.g(n,i)*self.mu(i)*self.mu(n-i) for i in range(n+1)]

    def inverse(self, r, w):
        y = [0]*r + [self.bottom_mu(r,w)]
        for f,d,count in self.types(r,w):
            sign = (-1)**(f+1)
            for k in range((f-1)//2+1):
                p = 1 if k == 0 else self.g(d,k)-self.g(d,f-k)
                for i,b in enumerate(self.pg(r-f)):
                    y[i+k] += sign*count*p*b
        return y

    @cache
    def reflect(self, r, w):
        y = [0]*r + [self.bottom_mu(r,w)]
        for f,d,count in self.types(r,w):
            if f == r:
                continue
            _, inverse_kl = self.reflect(f,d)
            for i,b in enumerate(inverse_kl):
                y[r-f+i] += count*b*self.mu(r-f)
        poly = [y[max(i,r-i)] for i in range(r+1)]
        return poly, [poly[i]-y[i] for i in range((r-1)//2+1)]


if __name__ == "__main__":
    total = 0
    for q in (2,3,4,5,7,8,9,11,13,16,19,23,27,31):
        lattice = Subspace(q)
        for r in range(2,21):
            for w in range(r):
                y = lattice.inverse(r,w)
                assert y == lattice.reflect(r,w)[0]
                assert all(a > 0 for a in y)
                assert all(b*b>a*c for a,b,c in zip(y,y[1:],y[2:]))
                total += 1
    print("exact parameter triples, two formulas, all strict:", total)
    print("AG(5,2):", Subspace(2).inverse(6,5))
