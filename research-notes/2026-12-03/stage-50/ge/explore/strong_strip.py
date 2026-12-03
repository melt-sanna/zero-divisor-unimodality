"""Check the 3x3 transfer and bypass rule on each individual Brauer diagram."""
from itertools import permutations
from brauer_three import matching,vertical,cap,mult,edges,follow


def one_through(i,j):
    top=[v for v in range(3) if v!=i]
    bottom=[v+3 for v in range(3) if v!=j]
    return matching([tuple(top),tuple(bottom),(i,3+j)])


def main():
    h={(i,j):one_through(i,j) for i in range(3) for j in range(3)}
    tested=0
    for a,b,r in [(0,1,2),(0,2,1),(1,2,0)]:
        p=list(range(3))
        p[a],p[b]=p[b],p[a]
        for (i,j),d in h.items():
            assert mult(d,vertical(range(3)))==d
            assert mult(d,vertical(p))==h[i,p[j]]
            assert mult(d,cap(a,b))==(None if j==r else h[i,r])
            tested+=3
    for (i,j),d in h.items():
        path=follow(edges(d)+[(2,5)],[0,1,3,4])
        actual=path[0][1]-1 if path else None
        expect=None if i==j==2 else (0 if 2 in (i,j) else 1+int(i!=j))
        assert actual==expect
    print('ordinary right-multiplication identities',tested,'bypass closure identities',9)


if __name__=='__main__':
    main()
