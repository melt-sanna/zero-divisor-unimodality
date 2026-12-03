"""Independent exhaustive check of every face-shape conditional polynomial at n=5."""
from collections import defaultdict
from math import factorial
from face_chain import exact


def pairings(points):
    if not points:
        yield []
        return
    for j in range(1,len(points)):
        for tail in pairings(points[1:j]+points[j+1:]):
            yield [(points[0],points[j])]+tail


def shape(n,chords,mask):
    nxt=[(j+1)%(2*n) for j in range(2*n)]
    for j,(a,b) in enumerate(chords):
        if mask>>j&1:
            nxt[a],nxt[b]=nxt[b],nxt[a]
    lengths=[]
    for j in range(2*n):
        if nxt[j]<0:
            continue
        length=0
        while nxt[j]>=0:
            other=nxt[j];nxt[j]=-1;j=other;length+=1
        lengths.append(length)
    return tuple(sorted(lengths))


if __name__=='__main__':
    n=5
    states,bits=exact(n)
    brute=defaultdict(lambda:[0]*(n+2))
    for diagram in pairings(list(range(2*n))):
        fixed=shape(n,diagram,(1<<n)-1)
        for mask in range(1<<n):
            brute[fixed][len(shape(n,diagram,mask))]+=1
    assert brute.keys()==states.keys()
    for fixed,coeff in brute.items():
        assert sum(v<<(bits*k) for k,v in enumerate(coeff))*factorial(n-1)==states[fixed][1]
    print('all 945 five-chord diagrams and their 30240 switch states agree separately by full face partition')
