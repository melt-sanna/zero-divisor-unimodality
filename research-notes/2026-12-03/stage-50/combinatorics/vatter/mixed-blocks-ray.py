"""All positive dilations of a fixed composition via the bounded central rank window."""
from itertools import accumulate

from gadgets import ranks as independent


def ranks(w):
    n=len(w)
    f=[None]*n+[[1]]
    for i in reversed(range(n)):
        out=[0]*(sum(w[i:])+2)
        out[0]=1
        out[1]=-1
        lo=0
        for j in range(i,n):
            if w[j]<=lo:
                continue
            for k,x in enumerate(f[j+1]):
                out[k+lo+1]+=x
                out[k+w[j]+1]-=x
            lo=w[j]
        f[i]=list(accumulate(out))[:-1]
    return f[0]


def middle(w,t):
    a=ranks(tuple(t*x for x in w))
    n=len(w)
    N=t*sum(w)
    low=(N+1)//2
    high=(N+n)//2
    return [a[i]-a[i-1] for i in range(low+1,high+1)]


def shape(v):
    neg=False
    for x in v:
        if neg and x>0:
            return False
        neg=neg or x<0
    return True


def stable_sign(values):
    col=list(values)
    leading=[]
    while col:
        leading.append(col[0])
        col=[b-a for a,b in zip(col,col[1:])]
    if all(x>=0 for x in leading):
        return 0 if not any(leading) else 1
    if all(x<=0 for x in leading):
        return -1
    return None


def verify(w):
    n=len(w)
    cut=4*n+4
    checked={}
    def m(t):
        if t not in checked:
            checked[t]=middle(w,t)
        return checked[t]
    while True:
        for t in range(1,cut+2*n+1):
            if not shape(m(t)):
                return ('false',t,m(t))
        status=[]
        for epsilon in (0,1):
            samples=[m(cut+epsilon+2*j) for j in range(max(n-1,1))]
            signs=[stable_sign(v) for v in zip(*samples)]
            # If a polynomial has a Newton coefficient of one sign and others zero,
            # its value has that strict sign after degree+1 steps.
            if any(s is None for s in signs):
                break
            assert shape(signs)
            status.append(signs)
        if len(status)==2:
            return ('all',cut,status)
        cut+=2*n


if __name__=='__main__':
    profiles=((1,4,2,3,1,3,2),(3,1,2,3,1,4,2,1,3),
              (2,2,3,1,2,1,4,2,2),(4,2,1,3,3,2,1,3,1),
              (3,1,4,1,2,3,1,2,4,1,2),
              (2,)*9+(3,1,2,1,4,2,2))
    for w in profiles:
        for t in (1,2):
            v=tuple(t*x for x in w)
            assert ranks(v)==independent(v)
        print(w,verify(w),flush=True)

