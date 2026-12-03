import sys,pathlib,ast,functools,itertools,time,random
from collections import Counter
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'local'))
from packed import adjacent
from forms import coefficients,valley
base=ast.literal_eval((pathlib.Path(__file__).resolve().parents[1]/'local'/'pencil-witness-data.txt').read_text().splitlines()[0])
def counts(f):
 n=len(f); adj=adjacent(n,f)
 red=sum(1<<i for i,a in enumerate(adj) if a>>i&1)
 # 64 bits per digit, 64 columns.
 @functools.lru_cache(maxsize=200000)
 def rec(mask):
  if not mask:return 1
  bit=mask&-mask
  i=bit.bit_length()-1
  rest=mask^bit
  return rec(rest)+(rec(rest&adj[i])<<(64 if red&bit else 4096))
 v=rec((1<<len(adj))-1)
 rec.cache_clear()
 out=Counter(); m=(1<<64)-1
 while v:
  p=(v&-v).bit_length()-1;p//=64
  c=(v>>(64*p))&m
  out[p%64,p//64]=c
  v-=c<<(64*p)
 return out
def main():
 dlist=list(itertools.product(range(4),repeat=6));random.Random(122).shuffle(dlist)
 dlist.sort(key=lambda x:sum(bool(v) for v in x))
 for i,d in enumerate(dlist):
  f=[r.copy() for r in base]
  for j,v in enumerate(d):f[j][j]=v
  c=counts(f)
  for t in (4,8,16,32):
   s=coefficients(c,t);k=valley(s)
   if k:
    print('WITNESS',d,t,k,s[k-2:k+1],c,flush=True);return
  if i%20==0:print('done',i,flush=True)
if __name__=='__main__':main()
