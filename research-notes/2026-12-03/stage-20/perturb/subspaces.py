import itertools
from native_diagonal import *
def matrix(basis, f):
 def bil(x,y):
  z=0
  for i in range(6):
   if x>>i&1:
    for j in range(6):
     if y>>j&1:z^=f[i][j]
  return z
 return [[bil(x,y) for x in basis] for y in basis]
def spaces(n):
 for k in range(1,n+1):
  for piv in itertools.combinations(range(n),k):
   free=[(j,i) for j,p in enumerate(piv) for i in range(p+1,n) if i not in piv]
   for bits in range(1<<len(free)):
    b=[1<<p for p in piv]
    for h,(j,i) in enumerate(free):
     if bits>>h&1:b[j]|=1<<i
    yield b
def check(f,label,seen):
 c=native(f)
 key=tuple(sorted(c.items()))
 if key in seen:return False
 seen.add(key)
 for t in (4,8,16,32):
  s=coefficients(c,t);k=valley(s)
  if k:
   print('WITNESS',label,t,k,s[k-2:k+1],f,flush=True);return True
 return False
def main2():
 seen=set()
 for i,b in enumerate(spaces(6)):
  f=matrix(b,base)
  if check(f,('subspace',b),seen):return
 print('all subspaces',i+1,'distinct counts',len(seen),flush=True)
 for mask in range(1,64):
  for v in (1,2,3):
   f=[[x^(v if mask>>i&mask>>j&1 else 0) for j,x in enumerate(row)] for i,row in enumerate(base)]
   if check(f,('rankone',mask,v),seen):return
 print('all rankone 189; unique cumulative',len(seen),flush=True)
if __name__=='__main__':main2()
