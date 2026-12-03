"""Direct IAS row-operation certificate for local complementation."""
from css_transversal import graph_triples,tensor
import networkx as nx
from itertools import combinations
import numpy as np


def main():
    graphs=[nx.wheel_graph(6),nx.wheel_graph(8),nx.cubical_graph(),nx.petersen_graph()]
    checked=0
    for graph in graphs:
        G=nx.convert_node_labels_to_integers(graph)
        root=len(G)-1
        cols=graph_triples(G,root)
        for v in G:
            H=G.copy()
            for x,y in combinations(list(G[v]),2):
                if H.has_edge(x,y):H.remove_edge(x,y)
                else:H.add_edge(x,y)
            cols2=graph_triples(H,root)
            for j,(p,q) in enumerate(cols):
                perm=(2,1,0) if j==v else ((0,2,1) if j in G[v] else (0,1,2))
                # The column triples are ordered I,A,I+A.
                r,s=cols2[j]
                assert tuple(z^(cols[v][1] if z>>v&1 else 0) for z in (p,q,p^q))==tuple((r,s,r^s)[k] for k in perm)
            checked+=1
    print('local-complement column identities at every vertex of four graphs:',checked)


if __name__=='__main__':main()
