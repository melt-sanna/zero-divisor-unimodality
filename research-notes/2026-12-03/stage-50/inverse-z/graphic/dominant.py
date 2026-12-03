"""All ranks for bounded dominant-class complement; integer polynomial coefficients."""
from sympy.polys.rings import ring
from sympy import ZZ
from math import comb,prod
from corank_two import choose,B,cycle_q,mul
R,u,v=ring('u,v',ZZ)
def fall(x,j):return prod((x-a for a in range(j)),start=R.one)

def scaled(k,n,s,l,h):
    # s is n-2k when corrections from a small class can occur; None means s>h.
    d=n-k
    val=2*l*(1-d)*fall(n,h)+l*(2*h*(n-h)+h*(h-l))*d*(d-1)*fall(n-2,h-2)
    for j in range(h//2+1):
        diff=comb(h,j)-(comb(h,j-1) if j else 0)
        val+=2*l*(d-j-1)*diff*fall(k,h-j)*fall(d,j)
    val*=k+1
    if s is not None:
        if l>=2:
            for b in range(2,l+1):
                if s>2*b-l:continue
                last=(k+1)*fall(k,l-b-1) if l>b else 1
                val+=2*h*(b-1)*comb(l,b)*(2*b-l-s+1)*fall(d,b)*fall(n-l,h-l)*last
    return val

def verify(h):
    total=0
    for l in range(1,h+1):
        def test(k,n,s):
            nonlocal total
            f=scaled(k,n,s,l,h)
            g=scaled(k-1,n,None if s is None else s+2,l,h)
            low=(n-k+1)*k*f-(n-k-2)*(k+1)*g
            high=(n-k-1)*(k+1)*g-(n-k+1)*k*f
            if s==2: assert low.get((0,0),0)>0
            for poly in (low,high):
                assert all(c>=0 for c in poly.values()),(l,k,n,s,poly)
            total+=1
        # Bulk region with long n; all smaller classes inactive.
        test(1+u,2*(1+u)+2*h+2+v,None)
        for s in range(2,2*h+2):
            k0=max(1,(2*h+4-s+1)//2)
            test(k0+u,2*(k0+u)+s,s)
        for n in range(h+l,2*h+4):
            m=n-h
            def corr(a):
                b=B(a);q=[0]+mul(b,cycle_q(n-a))
                return [(b[t] if t<len(b) else 0)+(q[t] if t<len(q) else 0) for t in range(n+1)]
            big,small=corr(m),corr(l)
            y=[2*l*(choose(n,t)-n*choose(n-1,t-1))+l*(2*h*m+h*(h-l))*choose(n-2,t-2)+2*l*big[t]+2*h*small[t] for t in range(n,n-(n-2)//2-1,-1)]
            for k in range(1,(n-2)//2+1):
                assert (n-2-k)*y[k-1]<=k*y[k]<=(n-1-k)*y[k-1]
                if 2*k==n-2: assert y[k]>y[k-1]
    print('complement',h,'polynomial regions',total,flush=True)
if __name__=='__main__':
    for h in range(2,17):verify(h)


