"""Independent labelled flat-lattice check, using no theta counting formulas."""
from itertools import combinations_with_replacement
from theta import theta

def brute(lengths):
    edges=[];v=2
    for l in lengths:
        path=[0,*range(v,v+l-1),1];v+=l-1
        edges.extend(zip(path,path[1:]))
    ranks=[]
    for mask in range(1<<len(edges)):
        part=list(range(v))
        for j,(a,b) in enumerate(edges):
            if mask>>j&1:
                x,y=part[a],part[b];part=[x if i==y else i for i in part]
        ranks.append(v-len(set(part)))
    return from_ranks(ranks,len(edges))
def from_ranks(ranks,n):
    flats=[s for s,r in enumerate(ranks) if all(s>>j&1 or ranks[s|1<<j]>r for j in range(n))]
    mob={};q={}
    for top in flats:
        r=ranks[top]; h=[0]*(r+1)
        subs=[s for s in flats if s&top==s]
        for s in reversed(subs):
            mob[s,top]=1 if s==top else -sum(mob[t,top] for t in subs if t!=s and s&t==s)
            if s!=top:
                for k,x in enumerate(q[s]):h[r-ranks[s]+k]+=abs(mob[s,top])*x
        q[top]=[h[r-k]-h[k] for k in range((r+1)//2)] if r else [1]
        for k,x in enumerate(q[top]):h[k]+=x
    return h
if __name__=='__main__':
    count=0
    for ls in combinations_with_replacement(range(1,9),3):
        if sum(ls)<=8:
            assert theta(ls)==brute(ls)
            count+=1
    print('all labelled flat-lattice cross-checks passed:',count)

