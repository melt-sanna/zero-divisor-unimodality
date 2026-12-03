import os
from subspaces import *
sys.path.insert(0,str(pathlib.Path(os.environ['TEMP'])/'perturb-igraph'))
import igraph
from blocks import pencils,glue
def gens(f):
 n=len(f);size=(1<<n)-1;edges=[]
 for layer in range(2):
  binary=[[(x>>(layer))&1 for x in r] for r in f]
  adj=adjacent(n,binary)
  off=(layer+1)*size
  for i,mask in enumerate(adj):
   edges.append((i,i+off))
   for j in range(i):
    if mask>>j&1:edges.append((i+off,j+off))
 g=igraph.Graph(3*size,edges)
 res=[]
 for perm in g.automorphism_group(color=[l for l in range(3) for _ in range(size)]):
  cols=[perm[(1<<i)-1]+1 for i in range(n)]
  if any(perm[v-1]+1!=functools.reduce(int.__xor__,(x for i,x in enumerate(cols) if v>>i&1),0) for v in range(1,size+1)):continue
  res.append([sum((((x&m).bit_count()&1)<<i) for i,x in enumerate(cols)) for m in range(size+1)])
 return res
def run(n,with_rad=False):
 seen=set();cases=0
 for extra in (range(n+1) if with_rad else (0,)):
  for tags in pencils(n-extra):
   f=glue([b for a,b in tags]+[[[0]]]*extra)
   visited=set();gs=gens(f);count=0
   for a,b in itertools.product(range(1<<n),repeat=2):
    if (a,b) in visited:continue
    orbit=[(a,b)];visited.add((a,b))
    for x,y in orbit:
     for g in gs:
      key=g[x],g[y]
      if key not in visited:visited.add(key);orbit.append(key)
    h=[[z^((a>>i&a>>j)&1)^(((b>>i&b>>j)&1)<<1) for j,z in enumerate(row)] for i,row in enumerate(f)]
    count+=1
    if check(h,(tags,a,b),seen):return
   cases+=count
   print(n,','.join(a for a,b in tags),extra,count,'unique',len(seen),flush=True)
 print('DONE',n,cases,len(seen),flush=True)
if __name__=='__main__':run(6,False)
