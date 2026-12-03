"""Exact n=9 low-energy classification and plane-dual bond cross-check."""
from collections import Counter,defaultdict
from itertools import combinations

from winding import Grid,bits
g=Grid(9); k=27
def rect(x,y,w,h):
    return sum(1<<(9*r+c) for c in range(x,x+w) for r in range(y,y+h))
def edges(s):
    return ((s>>9)&s).bit_count()+((s>>1)&s&~g.right).bit_count()
def perimeter(s):return 4*s.bit_count()-2*edges(s)
def length(s):return (sum(map(perimeter,s))-36)//2
def ferrers(a):
    for rflip,cflip in ((0,0),(1,0),(0,1),(1,1)):
        def bit(r,c):return (a>>(9*(8-r if rflip else r)+(8-c if cflip else c)))&1
        if all((not bit(r,c)) or ((not r or bit(r-1,c)) and (not c or bit(r,c-1)))
               for r in range(9) for c in range(9)):return True
    return False
def small_at_corner(right):
    out=set()
    for w in range(1,10):
        for h in range(1,10):
            if w+h>11 or w*h<27:continue
            box=rect(9-w if right else 0,9-h,w,h)
            for missing in combinations(bits(box),w*h-27):
                a=box^sum(missing)
                if (a>>(80 if right else 72))&1 and perimeter(a)==22 and g.connected(a):out.add(a)
    return out
def dual(g,union):
    verts=[i for i in range(g.N) if (union>>i)&1]
    rotation={i:[u for u in (i+1,i+9,i-1,i-9) if u in g.neighbors[i] and (union>>u)&1] for i in verts}
    faces={}
    for i in verts:
        for j in rotation[i]:
            if (i,j) in faces:continue
            face=len(faces);u,v=i,j
            while (u,v) not in faces:
                faces[u,v]=face
                nxt=rotation[v][(rotation[v].index(u)-1)%len(rotation[v])]
                u,v=v,nxt
    adj=defaultdict(list);primal=[]
    for u in verts:
        for v in rotation[u]:
            if u>=v:continue
            a,b=faces[u,v],faces[v,u]
            e=len(primal);primal.append((u,v))
            adj[a].append((b,e))
            if a!=b:adj[b].append((a,e))
    assert len(adj)==len(primal)-len(verts)+2
    return adj,primal

def equal_bonds(union,limit):
    adj,primal=dual(g,union)
    neigh=defaultdict(list)
    for e,(a,b) in enumerate(primal):
        neigh[a].append((b,e));neigh[b].append((a,e))
    found=Counter();cycles=0
    def replay(path):
        nonlocal cycles
        cycles+=1
        cut=set(path);start=(union&-union).bit_length()-1
        seen={start};todo=[start]
        while todo:
            for v,e in neigh[todo.pop()]:
                if e not in cut and v not in seen:
                    seen.add(v);todo.append(v)
        if len(seen)*2!=union.bit_count():return
        half=sum(1<<i for i in seen)
        assert g.connected(union^half)
        found[len(path)]+=1
    for root in adj:
        def dfs(u,seen,path):
            for v,e in adj[u]:
                if e in path:continue
                if v==root:
                    if not path or path[0]<e:replay((*path,e))
                elif v>root and v not in seen and len(path)+1<limit:
                    dfs(v,seen|{v},(*path,e))
        dfs(root,{root},())
    return cycles,dict(sorted(found.items()))

def main():
    checked=0
    box3=tuple(bits(rect(0,0,3,3)))
    for count in (2,4,6,8):
        for cells in combinations(box3,count):
            u=sum(cells)
            if not g.connected(u):continue
            hist=Counter()
            for chosen in combinations(cells[1:],count//2-1):
                a=cells[0]|sum(chosen);b=u^a
                if g.connected(a) and g.connected(b):hist[edges(u)-edges(a)-edges(b)]+=1
            _,proof=equal_bonds(u,edges(u))
            assert proof==hist
            checked+=1
    print("dual vs direct full equal-cut histograms, all even connected subsets of 3x3",checked,flush=True)
    # If the spanning district is a strip, Ferrers is immediate. Else at L<=17,
    # it has perimeter 26, and both complementary corner districts have perimeter 22.
    left=small_at_corner(False);right=small_at_corner(True)
    histogram=Counter();non=[]
    for b in left:
        for c in right:
            if b&c:continue
            a=g.all^(b|c)
            if (a&257)!=257 or perimeter(a)!=26 or not g.connected(a):continue
            s=(a,b,c)
            assert length(s)==17
            ideals=sum(map(ferrers,s))
            histogram[ideals]+=1
            if not ideals:non.append(s)
    print("perimeter-22 anchored catalogs",len(left),len(right),"spanning-p26 fixed top side, counts by Ferrers multiplicity",dict(sorted(histogram.items())),flush=True)
    rows=["A"*9]*3+["B"*5+"C"*4]*3+["B"*4+"C"*5]*3
    s=tuple(sum(1<<i for i,z in enumerate("".join(rows)) if z==s) for s in "ABC")
    assert all(a.bit_count()==27 and g.connected(a) for a in s) and length(s)==16
    for a,b in combinations(s,2):
        size=edges(a|b)-edges(a)-edges(b)
        cycles,hist=equal_bonds(a|b,size)
        print("energy16 pair, cut length / dual cycles through this length / equal bonds",size,cycles,hist,flush=True)
    for s in non:
        tested=[]
        for a,b in combinations(s,2):
            size=edges(a|b)-edges(a)-edges(b)
            if not size:continue
            _,h=equal_bonds(a|b,size)
            tested.append((size,min(h)))
            if min(h)<size:break
        print("non-Ferrers",s,"pair original and minimum",tested,flush=True)
if __name__=="__main__":main()

