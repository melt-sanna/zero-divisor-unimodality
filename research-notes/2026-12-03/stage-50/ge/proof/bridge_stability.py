from itertools import combinations, permutations,product


def matchings():
    q=[[115,85,56],[115,85,56],[70,130,56]]
    for i,j in product(range(3),repeat=2):
        yield ((i,j+3),tuple(x for x in range(3) if x!=i),tuple(x+3 for x in range(3) if x!=j)),(q[i][j],0)
    for p in permutations(range(3)):
        yield tuple((i,j+3) for i,j in enumerate(p)),(0,1)

def table(i,j):
    h=[{} for _ in range(4)]
    for m,wt in matchings():
        for s in product(*m):
            b=(i in s)+2*(j in s)
            key=tuple(x for x in s if x not in (i,j))
            key=tuple(sorted(key))
            old=h[b].get(key,(0,0))
            h[b][key]=tuple(x+y for x,y in zip(old,wt))
    return h

def delta(h,z):
    from math import prod
    v=[[sum(w[k]*prod(z[t] for t in mon) for mon,w in row.items()) for k in (0,1)] for row in h]
    return [sum(v[1][k]*v[2][n-k]-v[0][k]*v[3][n-k] for k in (0,1) if n-k in (0,1)) for n in range(3)]
if __name__=='__main__':
    z=[0,-5,4,0,-1,0]
    coeff=delta(table(0,3),z)
    assert coeff==[-223200,748524,4644]
    print("Rayleigh difference, increasing powers of t:",coeff)
    print("100 times maximum on [0,1/10]:",100*coeff[0]+10*coeff[1]+coeff[2])
