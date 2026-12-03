"""Exact corner Ferrers catalog, all four orientations; fixed districts indexed by bitmasks."""
from sweep import n,k,full,connected,gen,render

def profiles(length,cap,total,prefix=()):
    if not length:
        if not total: yield prefix
        return
    for h in range((total+length-1)//length,min(cap,total)+1):
        yield from profiles(length-1,h,total-h,prefix+(h,))

def catalog():
    sets=set()
    for p in profiles(n,n,k):
        for sx in (False,True):
            for sy in (False,True):
                sets.add(sum(1<<((n-1-y if sy else y)*n+(n-1-x if sx else x)) for x,h in enumerate(p) for y in range(h)))
    return tuple(sorted(sets))

F=catalog()
def options(s):
    return [f for f in F if not s&f and connected(full^(s|f)) and connected(full^s)]

if __name__=='__main__':
    for p in gen():
        if not any(s in F or options(s) for s in p):
            print(render(p),len(F))
            print('disjoint', [sum(not (s&f) for f in F) for s in p])
            break
