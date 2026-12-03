"""Find precise obstructions to recovering a regular cograph from its exposed faces."""
from dataclasses import dataclass
from collections import defaultdict
import sys

def extend(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return tuple(out)

def reflect(p,bits):
    out=[]
    for k,row in enumerate(p):
        ds=(k*(k-1)//2+1)*bits//8
        chunks=row.to_bytes(ds,'little')
        w=bits//8
        out.append(int.from_bytes(b''.join(chunks[i:i+w] for i in range(ds-w,-1,-w)),'little'))
    return tuple(out)

@dataclass
class G:
    tree:str
    p:tuple

def catalogue(nmax):
    bits=((nmax+8)//8)*8
    by=defaultdict(list)
    by[1,0]=[G('1',(1,1))]
    for n in range(2,nmax+1):
        for d in range(n-1):
            possible=[(k,i,g) for k in range(d+1,n) for i,g in enumerate(by[k,d])]
            def walk(start,left,p,parts):
                if not left:
                    cp=reflect(p,bits)
                    yield G('~('+','.join(parts)+')',cp);return
                for j in range(start,len(possible)):
                    k,i,g=possible[j]
                    if k>left:break
                    yield from walk(j,left-k,extend(p,g.p),parts+[g.tree])
            by[n,n-1-d].extend(walk(0,n,(1,),[]))
    return bits,by

def faces(p,bits):
    n=len(p)-1
    mask=(1<<bits)-1
    pts=[]
    for k,row in enumerate(p):
        for e in range(k*(k-1)//2+1):
            v=row>>(bits*e)&mask
            if v:pts.append((k,e,v))
    def hull(side):
        h=[]
        for k,row in enumerate(p):
            e=(row.bit_length()-1)//bits if side<0 else ((row&-row).bit_length()-1)//bits
            while len(h)>=2:
                (a,b),(c,d)=h[-2:]
                if side*((c-a)*(e-d)-(d-b)*(k-c))>=0:break
                h.pop()
            h.append((k,e))
        return h
    return tuple(sorted({(k,e, (p[k]>>(bits*e))&mask) for side in (-1,1) for k,e in hull(side)}))

if __name__=='__main__':
    n=int(sys.argv[1]);bits,by=catalogue(n)
    for N in range(2,n+1):
        for d in range(N):
            seen={}
            for g in by[N,d]:
                f=faces(g.p,bits)
                if f in seen:
                    h=seen[f]
                    print('same faces',N,d,h.tree,g.tree,flush=True)
                    print('face',f,flush=True)
                    print('first distinguishing coefficient',next((k,e,(a>>(bits*e))%2**bits,(b>>(bits*e))%2**bits)
                        for k,(a,b) in enumerate(zip(h.p,g.p)) for e in range(k*(k-1)//2+1) if ((a^b)>>(bits*e))%2**bits))
                    quit()
                seen[f]=g
        print('checked',N,sum(len(by[N,d]) for d in range(N)),flush=True)
