from faces import G,extend,reflect,faces
from collections import Counter
import sys
def connected(nmax):
    bits=8*((nmax+8)//8)
    by={1:[G('1',(1,1))]}
    for n in range(2,nmax+1):
        possible=[(k,g) for k in range(1,n) for g in by[k]]
        def walk(start,left,p,parts):
            if not left:
                yield G('~('+','.join(parts)+')',reflect(p,bits));return
            for i in range(start,len(possible)):
                k,g=possible[i]
                if k>left:break
                yield from walk(i,left-k,extend(p,g.p),parts+[g.tree])
        by[n]=list(walk(0,n,(1,),[]))
    return bits,by
if __name__=='__main__':
    n,bands=map(int,sys.argv[1:3]);both=len(sys.argv)>3;bits,by=connected(n)
    for N in range(2,n+1):
        seen={}
        for g in by[N]:
            key=(g.p[N-1],faces(g.p,bits),faces(reflect(g.p,bits),bits) if both else (),tuple(g.p[N-i] for i in range(min(bands+1,N+1))))
            if key in seen:
                h=seen[key]
                print('same degree sequence + boundary + deletion rows',N,bands,h.tree,g.tree)
                print('face',key[1])
                print('first distinguishing coefficient',next((k,e,(a>>(bits*e))%2**bits,(b>>(bits*e))%2**bits)
                        for k,(a,b) in enumerate(zip(h.p,g.p)) for e in range(k*(k-1)//2+1) if ((a^b)>>(bits*e))%2**bits))
                quit()
            seen[key]=g

