"""Verify completeness of the list of two-dimensional alternating pencils via orbit sizes."""
from math import prod
from symmetric import forms_graph
from triple import representatives

def main():
    gl=prod(64-2**i for i in range(6))
    seen=set();total=0
    for _,label,m in representatives():
        graph,colors=forms_graph(m)
        perm=graph.canonical_permutation(color=colors)
        image=graph.permute_vertices(perm)
        key=tuple(sorted((min(i,j),max(i,j)) for i,j in image.get_edgelist()))
        if key in seen:continue
        seen.add(key)
        aut=graph.count_automorphisms(color=colors)
        assert gl%aut==0
        size=gl//aut;total+=size
        print(label,aut,size)
    goal=(2**15-1)*(2**15-2)//6
    print(len(seen),total,goal)
    assert total==goal
if __name__=='__main__':main()
