"""All one-cross closures of the bridged cycles, by the two-edge-cut formula."""
from collections import Counter
from itertools import product
from math import prod

from check_forest_closure import direct_circuits,local_map,matchings


def half_histograms(n):
    cores=set()
    for pairing in matchings(list(range(2*n))):
        edges=[(a//2,b//2) for a,b in pairing]
        orbit=[]
        for sign in (-1,1):
            for k in range(n):
                orbit.append(tuple(sorted(tuple(sorted(((sign*a+k)%n,(sign*b+k)%n)))
                                          for a,b in edges)))
        cores.add(min(orbit))
    histograms=set()
    for core in cores:
        edges=[(i,(i+1)%n) for i in range(n)]+list(core)
        ports=[[] for _ in range(n)]
        for i,(a,b) in enumerate(edges):
            ports[a].append(2*i)
            ports[b].append(2*i+1)
        hist=Counter(direct_circuits(edges,local_map(choices))
                     for choices in product(*(list(matchings(p)) for p in ports)))
        row=tuple(hist[j] for j in range(1,max(hist)+1))
        assert sum(row)==3**n
        histograms.add(row)
    return len(cores),histograms


def run():
    for n in (4,6):
        cores,rows=half_histograms(n)
        products=set()
        for a in rows:
            for b in rows:
                c=[0]*(len(a)+len(b)-1)
                for i,u in enumerate(a):
                    for j,v in enumerate(b):
                        c[i+j]+=u*v
                peak=c.index(max(c))
                assert c[:peak+1]==sorted(c[:peak+1]) and c[peak:]==sorted(c[peak:],reverse=True)
                products.add(tuple(c))
        number=prod(range(1,2*n,2))**2
        print(f"n={n} labelled one-cross closures={number}, half cores={cores}, "
              f"half histograms={len(rows)}, whole histograms={len(products)}")


if __name__=="__main__":
    run()
