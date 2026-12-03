"""Synchronized ratio bounds for all ranks and maximum dual class size <=16."""
from dominant import R,u,v,fall
from corank_two import choose,B,cycle_q,mul
from math import comb

def verify(l):
    def scaled(k,n,s):
        # normalized by binom(n,k), multiplied by 2l(k+1)(n)_L
        L=max(2,l);d=n-k
        val=2*l*(1-d)*fall(n,L)+l*n*(n-l)*d*(d-1)*fall(n-2,L-2)
        val*=k+1
        if s is not None:
            for b in range(2,l+1):
                if s>2*b-l:continue
                last=(k+1)*fall(k,l-b-1) if b<l else 1
                val+=2*n*(b-1)*comb(l,b)*(2*b-l-s+1)*fall(d,b)*fall(n-l,L-l)*last
        return val
    def test(k,n,s):
        f=scaled(k,n,s);g=scaled(k-1,n,None if s is None else s+2)
        if s==2: assert ((n-k+1)*k*f-(n-k-2)*(k+1)*g).get((0,0),0)>0
        for p in [(n-k+1)*k*f-(n-k-2)*(k+1)*g,(n-k-1)*(k+1)*g-(n-k+1)*k*f]:
            assert all(c>=0 for c in p.values()),(l,k,n,s)
    # For n>=2l+4 all smaller n handled directly on actual partitions elsewhere.
    test(1+u,2*(1+u)+2*l+2+v,None)
    for s in range(2,2*l+2):
        k0=max(1,(2*l+5-s)//2)
        test(k0+u,2*(k0+u)+s,s)
    for n in range(max(2*l,4),2*l+4):
        b=B(l);q=[0]+mul(b,cycle_q(n-l))
        y=[2*l*(choose(n,t)-n*choose(n-1,t-1))+n*l*(n-l)*choose(n-2,t-2)+2*n*((b[t] if t<len(b) else 0)+(q[t] if t<len(q) else 0)) for t in range(n,n-(n-2)//2-1,-1)]
        for k in range(1,(n-2)//2+1):
            assert (n-2-k)*y[k-1]<=k*y[k]<=(n-1-k)*y[k-1]
            if 2*k==n-2: assert y[k]>y[k-1]
    print('homogeneous size',l,'all n>=2l verified')
if __name__=='__main__':
    for l in range(1,17):verify(l)

