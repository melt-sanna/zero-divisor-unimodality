import sys, math
from mpmath import mp
def run(a,b,g,N):
 d=a+b+g; K=d+1
 mp.dps=N+70
 # integer divided-power coefficients up to overall constant a!b!, geometric factors immaterial for log second differences
 facts=[1]
 for i in range(1,d*N+K+1): facts.append(facts[-1]*i)
 u=[1]; off=g+a
 vals=[]
 for r in range(N+1):
  vals.append(mp.log(sum(t*(facts[d*r+K]//facts[off+j+b+1]) for j,t in enumerate(u))))
  v=[0]*(len(u)+b)
  for j,t in enumerate(u):
   i=off+j
   t*=facts[i+a]//facts[i]
   for h in range(b+1):
    v[j+h]+=t
    t=-t*(i+a+h+1)*(b-h)//(h+1)
  u=v;off+=a+g
 for k in range(1,N+1):
  vals=[x-y for x,y in zip(vals,vals[1:])]
  if k>=2 and min(vals)<0:
   j=min(range(len(vals)),key=vals.__getitem__)
   print('NEGATIVE',a,b,g,k,j,mp.nstr(vals[j],20),flush=True);return
 print('pass',a,b,g,N,mp.nstr(vals[0],8),flush=True)
if __name__=='__main__':
 run(*map(int,sys.argv[1:]))
