"""Positive coefficient test for all preferential axis words, with independent k_i>=1."""
from css_transversal import *
from collections import Counter


def coefficients(T,default):
    z=T
    for i in default:
        z=np.stack([z.sum(axis=0),z[i]],axis=-2)
    return z.reshape(-1,3).astype(np.int64)


def checker(T):
    n=T.ndim-1
    digits=np.array([sum((x>>i&1)*3**i for i in range(n)) for x in range(2**n)])
    products=(digits[:,None]+digits).ravel()
    def conv(x,y):
        # sums of <2^53 integer units are represented exactly by binary64.
        assert abs(x).sum()*abs(y).sum()<2**53
        return np.bincount(products,weights=np.outer(x,y).ravel()).astype(np.int64)
    stats=Counter()
    failed=[]
    for pref in product(range(3),repeat=n):
        h=coefficients(T,pref)
        misses=[]
        for j in range(3):
            a,b,c=h[:,(j+1)%3],h[:,(j+2)%3],h[:,j]
            common=conv(c,c)-conv(a,b)
            if (common+conv(a,c)).min()<0 and (common+conv(b,c)).min()<0:misses.append(j)
        stats[len(misses)]+=1
        if misses:failed.append((pref,misses))
    return stats,failed


def main():
    cols=[1,2,4,3,5,6,7]
    fano=[sum((v>>j&1)<<i for i,v in enumerate(cols)) for j in range(3)]
    ext=[1<<j|((15^(1<<j))<<4) for j in range(4)]
    for name,cs in [('W5',graph_triples(nx.wheel_graph(6),0)),('W5-rim',graph_triples(nx.wheel_graph(6),1)),('W7-hub',graph_triples(nx.wheel_graph(8),0)),('W7-rim',graph_triples(nx.wheel_graph(8),1)),('Fano',css_triples(fano,7,6)),('E8',css_triples(ext,8,7))]:
        T=tensor(cs)
        stats,failed=checker(T)
        print(name,'default patterns by missed channels',sorted(stats.items()),'first failure',failed[:1],flush=True)


if __name__=='__main__':main()

