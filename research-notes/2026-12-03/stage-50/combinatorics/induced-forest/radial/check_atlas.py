"""Check the dual covering characterization on biconnected atlas embeddings."""
from itertools import combinations
import networkx as nx


def main():
    checked = 0
    tight = 0
    for graph in nx.graph_atlas_g():
        if len(graph) < 3 or not nx.is_biconnected(graph):
            continue
        planar, embedding = nx.check_planarity(graph)
        if not planar:
            continue
        seen = set()
        faces = [embedding.traverse_face(u, v, seen)
                 for u, v in embedding.edges if (u, v) not in seen]
        radial = nx.Graph()
        blocks = []
        edge = lambda u, v: tuple(sorted((u, v)))
        for v in graph:
            blocks.append({edge(u, v) for u in graph[v]})
        for i, face in enumerate(faces, len(graph)):
            radial.add_edges_from((i, v) for v in face)
            blocks.append({edge(u, v) for u, v in zip(face, face[1:] + face[:1])})
        for k in range(len(radial)):
            found = False
            for deleted in combinations(range(len(radial)), k):
                sets = nx.utils.UnionFind(graph.edges)
                for i in deleted:
                    sets.union(*blocks[i])
                connected = len({sets[edge(u, v)] for u, v in graph.edges}) == 1
                forest = nx.is_forest(radial.subgraph(set(radial) - set(deleted)))
                assert connected == forest
                found |= connected
            if found:
                break
        checked += 1
        tight += 8*k == 3*len(radial)
        assert 8*k <= 3*len(radial)
    print(f"{checked} embeddings checked, {tight} exact equality cases")


if __name__ == "__main__":
    main()
