from itertools import product
from transfer import compilation, cycle, initial, operations, outer, signature, states, subsets

def check(word):
    face = outer
    edges = cycle(face)
    n=4
    scores = dict(initial)
    for op in word:
        name,added,table=ops[op]
        values={}
        for i,j,c in table:
            if states[i] in scores:
                values[states[j]]=max(values.get(states[j],-1), scores[states[i]]+c)
        scores=values
        if name[0]=='S':
            k=int(name[1])
            a,b,c,d=face[k:]+face[:k]
            edges.update({tuple(sorted((a,n))),tuple(sorted((c,n)))})
            face=(a,b,c,n)
        else:
            rings=tuple(range(n,n+4))
            edges |= cycle(rings)|{tuple(sorted(vw)) for vw in zip(face,rings)}
            k=int(name[1])-1
            face=rings if k<0 else (face[k],face[(k+1)%4],rings[(k+1)%4],rings[k])
        n+=added
    brute={}
    for s in subsets(range(n)):
        t=signature(s,edges,face)
        if t is not None:
            brute[t]=max(brute.get(t,-1),len(s))
    assert scores==brute, word
ops=list(operations())
for word in product(range(9),repeat=2):
    check(word)
print('81 distinct ordered pairs of operations verified by exhaustive vertex subsets; all boundary scores agree.')
