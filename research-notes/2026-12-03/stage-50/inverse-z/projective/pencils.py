"""Inverse-Z linearly from ranks of flats when every nonbottom upper interval is projective."""
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from truncated_products import gaussian
from flag_inverse import gaps


@cache
def kernel(r,q):
    out=[]
    for f in range(1,r+1):
        row=[0]*(r+1)
        for x in range(f,min(2*f,r)+1):
            m=r-x
            copies=(-1)**(x+1)*gaussian(r-f,x-f,q)
            for j in range(m+1):
                # The absolute Moebius numbers of complementary intervals,
                # multiplied by the number of rank-j flats of the geometry.
                val=copies*gaussian(m,j,q)*q**(j*(j-1)//2+(m-j)*(m-j-1)//2)
                row[f+j]+=val
                if x!=2*f:
                    row[x-f+j]+=val
        out.append(tuple(row))
    return out


def pencil(r,q,s):
    # Delete 1 <= s <= q-1 distinct hyperplanes through a common codimension-2 flat.
    survive=[gaussian(r,f,q)-s*gaussian(r-1,f,q)+(s-1)*gaussian(r-2,f,q)
             for f in range(1,r+1)]
    return tuple(sum(n*row[j] for n,row in zip(survive,kernel(r,q))) for j in range(r+1))


def main():
    from affine_certificate import deltas
    certificates=0
    for r in range(2,17):
        degree=r*(r-1)
        cols=[[] for i in range(3*(r//2))]
        for q in range(2,degree+4):
            left=pencil(r,q,1)
            right=pencil(r,q,q-1)
            assert left==left[::-1] and right==right[::-1] and min(left+right)>0
            if r==2:
                assert left==(q-1,q,q-1) and right==(1,2,1)
            # Every y_i is affine in s. For D_i=y_i^2-y_(i-1)y_(i+1)
            # the middle Bernstein coefficient is determined by both endpoint rows.
            for k,(a,b) in enumerate(zip(gaps(left),gaps(right)),start=1):
                if 2*k>r:
                    break
                twice_middle=2*left[k]*right[k]-left[k-1]*right[k+1]-right[k-1]*left[k+1]
                for n,value in enumerate((a,twice_middle,b)):
                    cols[3*(k-1)+n].append(value)
        for col in cols:
            check=deltas(col)
            assert check[0]>0 and min(check)>=0 and check[-1]==0,r
        certificates+=len(cols)
        kernel.cache_clear()
    print("All field sizes and all allowed pencil sizes certified in ranks 2..16.")
    print("Exact univariate Newton certificates:",certificates)


if __name__ == "__main__":
    main()
