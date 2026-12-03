import itertools

def shapes(m,d,t):
 L=[m+d-2*t]+[d-2*t+1]*t; M=[d-2*t-1]*t+[0]
 cells={(r,c) for r,(a,b) in enumerate(zip(L,M)) for c in range(b,a)}
 assert len(cells)==m+d and all(0<=M[r]<=L[r] for r in range(t+1))
 assert all(L[k]>=L[k+1] and M[k]>=M[k+1] for k in range(t))
 trans={(c,r) for r,c in cells}
 assert len(trans)==len(cells) and {(c,r) for r,c in trans}==cells
 if t==0: assert cells=={(0,c) for c in range(m+d)}
 if (m,d,t)==(1,5,1):
  assert cells=={(0,2),(0,3),(1,0),(1,1),(1,2),(1,3)}
  assert trans=={(2,0),(3,0),(0,1),(1,1),(2,1),(3,1)}
 out=[]
 for flip in (0,1):
  C={( (-r if flip else r),(-c if flip else c)) for r,c in cells}; r0=min(r for r,c in C); c0=min(c for r,c in C); C={(r-r0,c-c0) for r,c in C}; rows=max(r for r,c in C)+1
  assert len(C)==m+d
  if flip and (m,d,t)==(1,5,1): assert C=={(0,0),(0,1),(0,2),(0,3),(1,0),(1,1)}
  ends=[max(c for r,c in C if r==k)+1 for k in range(rows)]; starts=[min(c for r,c in C if r==k) for k in range(rows)]
  for x in range(3):
   a=[z+x for z in ends]; b=[z+x for z in starts]
   for y in range(3):
    for top in itertools.combinations_with_replacement(range(a[0],a[0]+3),y):
     pad=list(reversed(top)); aa=pad+a; bb=pad+b
     if sorted(aa,reverse=True)!=aa or sorted(bb,reverse=True)!=bb: continue
     out.append((aa,bb,(flip,x,y,top)))
 return out

def vectors(m,d,t,n):
 return [(tuple(a+[0]*(n-len(a))+b+[0]*(n-len(b))),meta) for a,b,meta in shapes(m,d,t)]
def solve(m,d,i,j):
 n=d+4
 vs=[vectors(m,d,t,n) for t in (i,j,i-1,j+1)]
 by={}
 for v,meta in vs[2]:
  for w,meta2 in vs[3]: by.setdefault(tuple(a+b for a,b in zip(v,w)),[]).append((v,w,meta,meta2))
 for a,ma in vs[0]:
  for b,mb in vs[1]:
   for c,e,mc,me in by.get(tuple(x+y for x,y in zip(a,b)),[]):
    good=True
    for x in range(len(a)):
     for y in range(len(a)):
      if not min(c[x]-c[y],e[x]-e[y]) <= a[x]-a[y] <= max(c[x]-c[y],e[x]-e[y]): good=False; break
     if not good: break
    if good:return ma,mb,mc,me
 return None
for d in range(5,9):
 for m in range(1,4):
  for i in range(1,(d-1)//2+1):
   for j in range(i,(d-1)//2):
    r=solve(m,d,i,j)
    print(m,d,i,j,r,flush=True)
