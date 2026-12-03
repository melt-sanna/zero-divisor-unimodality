"""Certificates for a nonreal-rooted and a nonunimodal h=1 slice."""
from cyclic_open import table, colored_table, rows


def diagram(n):
    # Two n-cycles, linked by a bridge that replaces one red leaf of each.
    edges = [(i,(i//n)*n+(i+1)%n) for i in range(2*n)] + [(0,n)]
    left = ["B"] + ["RB"]*(n-1)
    right = ["R"] + ["BB" if i%2 else "RR" for i in range(1,n)]
    return edges, left+right


def disc(a):
    d,c,b,a = a
    return b*b*c*c - 4*a*c**3 - 4*b**3*d - 27*a*a*d*d + 18*a*b*c*d


if __name__ == "__main__":
    for n in (4,6):
        edges,colors = diagram(n)
        # Independent methods: trace every routing, and merge equal frontiers.
        histogram = table(edges,colors)
        assert histogram == colored_table(edges,colors)
        result = rows(histogram)
        print(f"two {n}-cycles joined by one bridge; {3**(2*n)} full settings")
        for key,row in result.items():
            print(key,row)
        if n==4:
            assert disc(result[1]) == -4483520
            assert disc(result[0]) > 0 and disc(result["ordinary"]) > 0 and disc(result["oriented"]) > 0
            print("cubic discriminants:",{k:disc(result[k]) for k in [0,1,"ordinary","oriented"]})
        else:
            assert result[1][2:5] == [480,286,408]
            print("strict h=1 valley at t=3:",result[1][2:5])
