"""Exact rank/degree convolution with both number of summands and truncation rank varying."""
from collections import defaultdict
from fractions import Fraction

from truncated_products import factor


def signature(args):
    out=defaultdict(int)
    for (f,v,d),value in factor(*args).items():
        out[f+v,f-d]+=value
    return out


def advance(left,right):
    out=defaultdict(int)
    for (a,i),v in left.items():
        for (b,j),w in right.items():
            out[a+b,i+j]+=v*w
    return out


def extract(table,r):
    half=[sum((-1)**(r-1-h)*table.get((h,i),0) for h in range(i,r))
          for i in range(r//2+1)]
    return tuple(half[min(i,r-i)] for i in range(r+1))


if __name__=="__main__":
    periods=[
        (("Klein",4,97),),
        (("Klein",4,97),("projective",5,9),("uniform",2,97)),
        (("projective",4,97),("uniform",3,23)),
    ]
    cases=0
    for period in periods:
        nearest=None
        acc={(0,0):1}
        rank=0
        for n in range(1,41):
            item=period[(n-1)%len(period)]
            acc=advance(acc,signature(item))
            rank+=item[1]
            if n<3:
                continue
            for r in sorted(set((n,(rank+n)//2,rank-1))):
                row=extract(acc,r)
                assert min(row)>0
                for i in range(1,r//2+1):
                    ratio=Fraction(row[i]**2,row[i-1]*row[i+1])
                    assert ratio>1,(period,n,r,i)
                    candidate=(ratio,n,r,i)
                    if nearest is None or candidate<nearest:
                        nearest=candidate
                cases+=1
        print(period,"closest location (summands, rank, index):",nearest[1:])
    print("Growing-rank exact rows checked:",cases)
