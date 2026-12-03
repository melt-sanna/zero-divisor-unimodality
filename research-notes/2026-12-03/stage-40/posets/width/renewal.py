"""Excursion recurrence and exact interlacing diagnostics for graded width two."""
from math import comb
from functools import cache
from itertools import product
from flint import fmpq_poly
from exact import gamma
from width_words import W
@cache
def motzkin(n):
    return tuple(comb(n,2*j)*comb(2*j,j)//(j+1) for j in range(n//2+1))
def renewal(s):
    prev=[(1,)]
    for b in range(1,len(s)+2):
        g=list(prev[-1])+[0]*(b//2+1-len(prev[-1]))
        free={'L','R'}
        for q in range(b-2,-1,-1):
            if s[q] in 'LR':free.discard(s[q])
            if not free:break
            for i,x in enumerate(prev[q]):
                for j,y in enumerate(motzkin(b-q-2)):
                    g[i+j+1]+=len(free)*x*y
        while len(g)>1 and g[-1]==0:g.pop()
        prev.append(tuple(g))
    return prev[-1]
def index(p,q):
    seq=[p,q%p]
    if not seq[-1]:return 0
    while seq[-1]:
        rem=-(seq[-2]%seq[-1])
        if not rem:break
        seq.append(rem/abs(rem.leading_coefficient()))
    def variations(neg):
        s=[(x.leading_coefficient()>0) != bool(neg and x.degree()%2) for x in seq]
        return sum(a!=b for a,b in zip(s,s[1:]))
    return variations(True)-variations(False)
def interlaces(small,large):
    f,g=fmpq_poly(list(large)),fmpq_poly(list(small))
    common=f.gcd(g);f,g=f//common,g//common
    if f.degree()==0:return True
    if f.degree()!=g.degree()+1 or f.gcd(f.derivative()).degree()>0:return False
    return abs(index(f,f.derivative()**2*g))==f.degree()
def run(length):
    reviewed=0;issues={}
    for n in range(length+1):
        for w in map(''.join,product('0LR',repeat=n)):
            orig=W(w);assert renewal(w)==gamma(orig)
            reviewed+=1
            if w and 'prefix' not in issues and not interlaces(W(w[:-1]),orig):issues['prefix']=w
        print('length',n,'cumulative renewals',reviewed,'first interlacing failures',issues,flush=True)
if __name__=='__main__':
    import sys;run(int(sys.argv[1]))
