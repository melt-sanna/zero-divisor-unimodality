from branch import *
from itertools import product
from collections import Counter
table=compile_template(C)
single=merge(table,[BASE]*5)
assert len(set(rotations(single)))==1
profiles=(BASE,single)
outcomes=Counter()
for ids in product(range(2),repeat=5):
    p=merge(table,[profiles[i] for i in ids])
    dominated=tuple(i for i,q in enumerate(profiles) if all(x<=y for x,y in zip(q,p)))
    assert dominated
    outcomes[dominated]+=1
print("boundary states",states)
print("base",BASE,"margin",margin(BASE))
print("one cube",single,"margin",margin(single))
print("dominance masks and counts for all 32 compositions",dict(outcomes))
