"""Exact bivariate Newton certificates for two disjoint compatible rank caps."""
from compute import many
from math import comb
def diffs(v):
    col=[]
    while v:
        col.append(v[0])
        v=[b-a for a,b in zip(v,v[1:])]
    return col
def test(r,a,b,family='two'):
    # Each entry degree <=r in each size by explicit binomials in compute.py.
    d=2*r
    mats=[[] for _ in range(r//2)]
    for x in range(d+2):
        rows=[[] for _ in mats]
        for z in range(d+2):
            h=a+1+x
            j=b+1+z
            if family=='two':
                y=many(r,h+j,[(a,h,1),(b,j,1)])
            elif family=='one':
                d=r-a+1+z
                y=many(r,h+d,[(a,h,1)])
            else:
                count=1+z
                j=b+1
                y=many(r,h+count*j,[(a,h,1),(b,j,count)])
            for i,row in enumerate(rows,1):
                row.append(y[i]**2-y[i-1]*y[i+1])
        for mat,row in zip(mats,rows):
            mat.append(diffs(row))
    for i,mat in enumerate(mats,1):
        cs=[diffs(col) for col in zip(*mat)]
        assert not any(cs[-1]) and all(row[-1]==0 for row in cs)
        if min(min(col) for col in cs)<0 or cs[0][0]<=0:
            return False
    return True

if __name__=="__main__":
    for r in range(2,13):
        pairs=[(a,b) for a in range(1,r) for b in range(a,r) if a+b>=r]
        fails=[(a,b) for a,b in pairs if not test(r,a,b)]
        print(r,len(pairs),fails,flush=True)


