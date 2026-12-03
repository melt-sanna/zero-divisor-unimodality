# Outer contact before pairwise adjacency

## All boundary contacts survive a one-move theta conversion

Let the boundary vertices form a simple cycle and suppose all three districts already hit it. If their adjacency is a path A-B-C, choose one boundary vertex in A and one in C. On each of the two arcs between these vertices, walk from A to C, stop at the first C, then take the stretch after the last A before it. This is a nonempty interval of B touching both A and C; emptiness would give an A-C edge. The two intervals are vertex-disjoint. Use them as the two initial paths in the one-move theta proof, then grow the two pieces of B, contract and apply st-numbering as in that proof. Each final district contains an outer vertex: A was fixed, and each new district contains its original B interval. Hence it suffices to reach an all-boundary state without controlling color adjacency during the route.

## A conditional two-terminal criterion for increasing boundary contacts

Write P for the district to split, D for its size-k partner, and F for the frozen district. Suppose P contains two disjoint connected sets each meeting the rim and adjacent to D. Assume that for every x in D each component of D-x has a neighbor in P. Then one can split P union D equally so both districts touch the rim. To additionally obtain pairwise adjacency with F, require that each seed is also adjacent to F, or that the enlarged pieces of P have that property before doing the contraction. Grow the seeds to a connected bipartition P1,P2 of P. Both still touch D. After contracting them to s,t, the terminals have an edge. Deleting either terminal leaves connected D and its neighbor. For x in D, the component condition is exactly the criterion for all of D-x to remain joined to the edge st. Thus the quotient is biconnected, and an st-order supplies the equal cut with both seeds preserved. This proof does not prescribe four unrelated terminals in an ordinary st-order.

If P is the only district on the rim of a square, the first (disjoint-seeds) hypothesis is automatic for *at least one* choice of D. Let U be the union of the two inner districts. From one topmost, bottommost, leftmost, and rightmost cell of U take straight rays outwards, excluding the starting cell of U. Each nonempty ray is in P, ends on the rim, and is adjacent to its starting color. The four rays are pairwise disjoint: each is in a different exterior strip along a side of the bounding box of U and has its other coordinate inside the box. Two have the same starting color. The component condition for that color remains unproved. A single contact from a component of D-x to F does not fulfill this condition.

## Exact board check

The 6x6 board has 20 perimeter cells, more than a district's 12, so a state with an interior district has exactly two exposed districts. All 10,646 such unlabelled states reach an all-boundary, pairwise-adjacent state in one move. Together with the first theorem, *every* state on this board is at distance at most one from an outer theta.

BoundarySix.cs checks every connected 12-subset of the 4x4 interior (1,236 sets). For each, generate all balanced connected splits of its 24-cell complement by growing the unique side containing the smallest vertex. Connected subsets are grown with a permanent exclusion set for earlier siblings so there are no duplicates. A disconnected complement cannot be split equally because its boundary-containing component has at least 20 cells. For each resulting plan, hold one exposed district fixed and test all balanced connected splits until finding one exposing all colors and realizing all three neighbor pairs. A disconnected union has no nontrivial ReCom move. Replay from this directory with PowerShell:

    Add-Type -Path ./BoundarySix.cs
    [BoundarySix]::Run()

## Small obstruction on a 3-connected plane graph

Start with K4 on 0,1,2,3 and put vertex 4 in the face 123 and vertex 5 in the face 013, each joined to all three corners. Choose triangular face 124 as the outer face. This graph is 3-connected, and adjoining a new vertex to all three outer vertices also yields a 3-connected plane graph. The initial districts are edges 01, 24 and 35. All pairs of districts are adjacent, but only two districts hit 124. The four states sharing any district with this partition (including itself) are:

    01 | 24 | 35
    02 | 14 | 35
    03 | 24 | 15
    05 | 13 | 24

Each has one district avoiding the face. A second move from the second state reaches 02 | 34 | 15, with all three touching the face and pairwise adjacent. Thus even for a triangulation it is false that two outer contacts always become three in a single move. This example has the minimum nontrivial equal district size, two. It does not disprove eventual reachability or the one-step claim on full square grids.

The bounded script boundary_probe.py checks the face tests by exact state-space BFS; boundary-probe.txt retains the graph, witnesses and actual distances.
