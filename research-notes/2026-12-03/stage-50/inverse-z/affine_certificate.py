"""All independent field sizes for truncations of two affine Klein/packing factors."""
from itertools import combinations, product

from flag_inverse import affine, gaps, invariants, product_flag, klein_square


FLAGS = [s for n in range(4) for s in combinations((1,2,3),n)]


def kernels(rank):
    def coordinate(s):
        return lambda t: int(t==s)
    return [[invariants(rank,product_flag(4,coordinate(s),4,coordinate(t)))[1]
             for t in FLAGS] for s in FLAGS]


def values(which, u):
    q = 3+2*u if which=="Klein" else 2+u
    m = (q*q+1)//2 if which=="Klein" else q*q+q+1
    flag = affine(q,m)
    return [flag(s) for s in FLAGS]


def evaluate(kernel, x, y, rank):
    return [sum(x[i]*y[j]*kernel[i][j][k] for i,j in product(range(8),repeat=2))
            for k in range(rank+1)]


def deltas(seq):
    out=[]
    while seq:
        out.append(seq[0])
        seq=[b-a for a,b in zip(seq,seq[1:])]
    return out


def certificate(table):
    rows=[deltas(row) for row in table]
    return [deltas(list(col)) for col in zip(*rows)]


def main():
    # The degree in EACH field parameter is <=9 for a flag, hence <=18
    # for the adjacent log-concavity gap. Degree 19 is an additional check.
    for rank in range(2,9):
        mat=kernels(rank)
        assert evaluate(mat,values("Klein",0),values("Klein",0),rank)==klein_square(3,rank)[1]
        for first,second in [("Klein","Klein"),("Klein","packing"),("packing","packing")]:
            x=[values(first,i) for i in range(20)]
            y=[values(second,i) for i in range(20)]
            full=[[evaluate(mat,a,b,rank) for b in y] for a in x]
            count=0
            for k in range(1,rank//2+1):
                grid=[[gaps(poly)[k-1] for poly in row] for row in full]
                newton=certificate(grid)
                assert all(z==0 for z in newton[-1]) and all(row[-1]==0 for row in newton)
                assert newton[0][0]>0 and min(min(row) for row in newton)>=0,(rank,first,second,k)
                count+=sum(v>0 for row in newton for v in row)
            print(rank,first,second,"positive Newton coefficients in gap certificates:",count)


if __name__ == "__main__":
    main()
