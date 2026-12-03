"""Exact fixed-overlap chain counts, terminal-rank recurrence and literal poset DP."""
from math import comb
from functools import cache
from collections import defaultdict

def counts(a,b,g,r):
    k=a+b+g+1
    n=k
    state={b:1}
    result=[1]
    for _ in range(r):
        step=defaultdict(int)
        for t,value in state.items():
            left=value*comb(n-1-t+a,a)
            for i in range(t+1):
                step[t-i+b]+=left*comb(i+g-1,i)*comb(t-i+b,b)
        state=step
        n+=k-1
        result.append(sum(state.values()))
    return result

def literal(a,b,g,h):
    k=a+b+g+1
    ranks=[a]+[v for v in range(k) if v not in (a,a+g)]+[a+g]
    n=h*(k-1)+1
    parents=[0]*n
    for j in range(h):
        chain=sorted(range(j*(k-1),j*(k-1)+k),key=lambda p:ranks[p-j*(k-1)])
        for x,y in zip(chain,chain[1:]):
            parents[y]|=1<<x
    @cache
    def extensions(mask):
        if mask==(1<<n)-1:
            return 1
        return sum(extensions(mask|1<<p) for p,par in enumerate(parents)
                   if not mask>>p&1 and par&mask==par)
    return extensions(0)

def minors(values):
    for offset in (0,1):
        for d in range(1,(len(values)-offset+1)//2+1):
            m=[values[i+offset:i+offset+d] for i in range(d)]
            prev=1
            for k in range(d-1):
                pivot=m[k][k]
                assert pivot>0,(offset,d,k,pivot)
                for i in range(k+1,d):
                    for j in range(k+1,d):
                        m[i][j]=(pivot*m[i][j]-m[i][k]*m[k][j])//prev
                prev=pivot
            yield offset,d,m[-1][-1]

if __name__=='__main__':
    for a,b,g in [(1,1,3),(2,1,4),(1,2,3),(2,2,3)]:
        vals=counts(a,b,g,3)
        assert vals==[literal(a,b,g,h) for h in range(1,5)]
        print(a,b,g,vals)
    for a in range(1,5):
        for b in range(1,a+1):
            for g in [3,4,5,10,40,100,1000]:
                assert all(v>0 for _,_,v in minors(counts(a,b,g,16)))
    print('70 parameter triples, all leading Hankel and shifted minors through available orders positive')
