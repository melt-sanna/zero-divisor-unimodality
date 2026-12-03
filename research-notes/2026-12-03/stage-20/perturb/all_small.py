from pencil_deformations import *
def radgens(f):
 n=len(f)
 active=max((i+1 for i,row in enumerate(f) if any(row)),default=0)
 if active==n:return gens(f)
 mask=(1<<active)-1
 core=[row[:active] for row in f[:active]]
 gs=[[g[m&mask]|(m&~mask) for m in range(1<<n)] for g in gens(core)] if active else []
 for target in range(active,n):
  for source in range(n):
   if source!=target:
    gs.append([m^(((m>>target)&1)<<source) for m in range(1<<n)])
 return gs
if __name__=='__main__':
 import pencil_deformations as pd
 pd.gens=radgens
 for n in range(1,7):run(n,True)
