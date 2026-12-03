from compute import *
from fractions import Fraction as F
def atom(R,n,a,h,j=None):
    j=R-1 if j is None else j
    s=(R-1-j)//2
    p=F(sum(C(h,k)*C(n-h,j-k) for k in range(max(a-s,0),min(h,j)+1)),C(n,j))
    u=uni(R,n)
    return [x+(z-x)/p for x,z in zip(u,one(R,a,h,n-h))]
if __name__=="__main__":
 for R in range(4,14):
    failed=None
    for n in range(R+2,3*R+1):
      for a in range(1,R):
       for h in range(a+1,n-R+a):
        A=atom(R,n,a,h)
        if not check(A):
          failed=(R,n,a,h,A)
          break
       if failed: break
      if failed: break
    if failed: print(failed)
