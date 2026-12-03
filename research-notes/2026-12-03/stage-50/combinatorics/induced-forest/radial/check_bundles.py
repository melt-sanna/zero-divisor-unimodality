"""Verify radial terminal-bundle models from their face lists."""
from itertools import combinations
import networkx as nx


def bundle(t, restore):
    h = nx.Graph()
    x, y = "x", "y"
    def face(label, corners):
        h.add_edges_from((label, v) for v in corners)
    for i in range(t):
        a, b = ("a", i), ("b", i)
        next_a = ("a", (i+1) % t)
        face(("X", i), [x, a, b])
        face(("Y", i), [y, a, b])
        if restore and i == 0:
            face(("S", i), [x, y, b])
            face(("T", i), [x, y, next_a])
        else:
            face(("S", i), [x, b, y, next_a])
    return h


if __name__ == "__main__":
    for t in (3, 4):
        for restore in (False, True):
            h = bundle(t, restore)
            assert nx.check_planarity(h)[0] and nx.is_bipartite(h)
            vertices = set(h)
            assert nx.is_forest(h.subgraph(vertices - {"x", "y"} - {("a", i) for i in range(t)}))
            assert all(not nx.is_forest(h.subgraph(vertices - set(s)))
                       for s in combinations(h, t+1))
            print(f"t={t}, restored={restore}, order={len(h)}, feedback={t+2}")
