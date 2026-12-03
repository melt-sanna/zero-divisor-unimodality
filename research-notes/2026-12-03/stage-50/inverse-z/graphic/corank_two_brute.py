from corank_two import inverse_z,parts
from theta_brute import from_ranks
count=0
for n in range(3,9):
    for c in parts(n):
        if len(c)<2 or n-max(c)<2:continue
        labels=[j for j,l in enumerate(c) for _ in range(l)]
        ranks=[m.bit_count()-2+min(2,len({labels[j] for j in range(n) if not m>>j&1})) for m in range(1<<n)]
        assert from_ranks(ranks,n)==inverse_z(c),c
        count+=1
print('dual rank two, labelled flat-lattice cross-checks:',count)
