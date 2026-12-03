"""Exact coefficient transportation for a Steane/extended-Hamming transversal gadget."""
from css_certificate import coefficients
from css_transversal import tensor,css_triples
from fractions import Fraction
from collections import Counter


def main():
    G=[1<<j|((15^(1<<j))<<4) for j in range(4)]
    T=tensor(css_triples(G,8,7))
    H=coefficients(T,(0,)*7)
    capacity=[Fraction(0) for _ in range(128)]
    for s,(a,b,c) in enumerate(H):
        assert a>=b==c
        if a>b:
            pred=[s^(1<<i) for i in range(7) if s>>i&1 and H[s^(1<<i),1]>0]
            assert pred
            for z in pred:capacity[z]+=Fraction(int(a-b),len(pred))
    assert all(v<=int(row[1]) for v,row in zip(capacity,H))
    assert H[0,1]-capacity[0]==168
    print('degree / nonzero capacity classes (B coefficient,assigned mass,multiplicity)')
    for k in range(8):
        C=Counter((int(H[z,1]),capacity[z]) for z in range(128) if z.bit_count()==k)
        print(k,sorted((b,str(v),n) for (b,v),n in C.items()))
    print('equal-bias polynomial coefficients, ascending')
    print([H[[s.bit_count()==k for s in range(128)]].sum(axis=0).tolist() for k in range(8)])
    print('capacities passed; unconditional empty-set slack 168.')


if __name__=='__main__':main()
