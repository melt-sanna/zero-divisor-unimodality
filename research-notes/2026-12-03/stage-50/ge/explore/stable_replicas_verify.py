"""Exact eight-terminal exclusion for the full-support integer table."""
from itertools import product
from math import prod
from stable_replicas import poly,vecs

h=poly(vecs[0],vecs[0],(0,2),(7,11))
z=(1,-2,1,-2,-1,2,0,2)
co=[sum(w*prod(z[k] for k in m) for m,w in h.items()
        if (0 in m)==a and (2 in m)==b) for a,b in product(range(2),repeat=2)]
assert co==[-3360,10072,888,-17280]
delta=co[1]*co[2]-co[0]*co[3]
assert delta==-49116864
print('external labels:',(1,3,4,5,6,8,9,10))
print('constant, y, x, xy:',co)
print('Rayleigh difference:',delta)
