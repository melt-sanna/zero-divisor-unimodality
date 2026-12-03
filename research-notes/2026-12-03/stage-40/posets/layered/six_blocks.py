"""Exhaust all pure 2+2+2 quotient posets with multiplicity 1 or 4, modulo swaps within ranks."""
from itertools import permutations, product
from layered import twin_counts, trial

patterns=[tuple(tuple(j for j in range(2) if mask>>(2*i+j)&1) for i in range(2))
          for mask in range(16)
          if all(mask & row for row in (3,12,5,10))]
seen=set()
count=0
for pair in product(patterns,repeat=2):
    pred=((),(),*pair[0],*(tuple(j+2 for j in p) for p in pair[1]))
    for sizes in product((1,4),repeat=6):
        if sum(sizes)<14:continue
        def key(swaps):
            old=tuple(2*l+(i^swaps[l]) for l in range(3) for i in range(2))
            return (tuple(sizes[i] for i in old),
                    tuple(tuple(sorted(old.index(j) for j in pred[i])) for i in old))
        normal=min(key(swaps) for swaps in product((0,1),repeat=3))
        if normal in seen:continue
        seen.add(normal)
        trial("pure 2+2+2 quotients",sizes,pred,twin_counts(sizes,pred))
        count+=1
print("pure 2+2+2 quotient presentations modulo swaps; sizes 1 or 4; total size >=14",count)
