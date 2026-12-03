"""Bottom-up proof search in units of eight vertices, offset by 5 per internal vertex."""
from itertools import product
from transfer import outer,cycle,states,subsets,signature,initial

N=-10**12
S=((0,1,2,4),(0,4,2,3))
C=((4,5,6,7),)+tuple((i,(i+1)%4,(i+1)%4+4,i+4) for i in outer)
BASE=tuple(0 if s in initial else N for s in states)
def compile_template(faces):
    vs=set().union(*faces)
    edges=set.union(*[cycle(f) for f in faces])
    entries=[]
    for chosen in subsets(vs):
        options=[]
        for f in faces:
            isolated=signature(chosen,cycle(f),f)
            if isolated is None:
                break
            allowed=[(states.index(isolated),())]
            if len(set(isolated)-{-1})==2:
                a,b=[v for v in f if v in chosen]
                connected=tuple(0 if v in chosen else -1 for v in f)
                allowed.append((states.index(connected),((a,b),)))
            options.append(allowed)
        else:
            for choices in product(*options):
                joins=sum((ch[1] for ch in choices),())
                t=signature(chosen,edges,outer,joins)
                if t is not None:
                    weight=8*len(chosen-set(outer))-5*len(vs-set(outer))
                    entries.append((states.index(t),weight,tuple(ch[0] for ch in choices)))
    return entries
def merge(entries,children):
    result=[N]*len(states)
    for t,w,indices in entries:
        vals=[p[i] for p,i in zip(children,indices)]
        if min(vals)>N:
            result[t]=max(result[t],w+sum(vals))
    return tuple(result)
def rotations(p):
    for r in range(4):
        for step in (1,-1):
            perm=tuple((r+step*i)%4 for i in outer)
            out=[]
            for s in states:
                labels={}
                t=tuple(labels.setdefault(s[i],len(labels)) if s[i]>=0 else -1 for i in perm)
                out.append(p[states.index(t)])
            yield tuple(out)
def margin(p):
    return max(a + 8*sum(x>=0 for x in s)-20 for a,s in zip(p,states))
if __name__=='__main__':
    ops=[compile_template(f) for f in [S,C]]
    p=BASE
    for d in range(8):
        candidates=[p]+[q for op,k in zip(ops,(2,5)) for q in rotations(merge(op,[p]*k))]
        q=tuple(map(min,zip(*candidates)))
        print(d+1,margin(q),q)
        if p==q: break
        p=q
