"""Check the algebra per hyperplane with exact fractions, including both central cases."""
from fractions import Fraction
from math import comb

def uniform(r,n,i):
    return comb(n,i)*comb(n-i-1,n-r) if n>=r else 0

def check(r,n,h):
    w=comb(h,r-1)
    scale=Fraction(w,comb(n,r-1))
    for i in range((r-1)//2+1):
        separate=scale*uniform(r,n,i)-uniform(r,h,i)
        factored=Fraction(w*comb(r-2,i)*(r-1)*(n-h),(n-i)*(h-i))
        assert separate==factored
    if r%2==0:
        m=r//2
        base=w*comb(r-1,m)
        correction=Fraction(base*(h-r+1),(h-m)*(h-m+1))
        middle=scale*uniform(r,n,m)-uniform(r,h,m)+correction
        assert middle-separate==Fraction(base*(n-r+1),(n-m)*(n-m+1))

count=0
for r in range(3,26):
    for n in range(r,61):
        for h in range(r-1,n):
            check(r,n,h)
            count+=1
print(f"Verified {count} exact per-hyperplane identities, ranks 3..25 and sizes up to 60.")
