# Complete 11- and 12-vertex check for undirected spread nine

Every connected loopless quartic multigraph on 11 or 12 vertices whose maximum circuit count is ten has a unimodal circuit histogram. In conjunction with the prior reduction in ../nine-core.md, the remaining size interval for a spread-nine counterexample is 13 through 41.

## Coverage

Fix a ten-circuit maximum transition system. A circuit returning to a vertex twice could be split there to increase the count, so every circuit is simple, including two-edge circles of parallel edges. Each quartic vertex is a meeting of two distinct circuits. Their touch multigraph therefore has ten vertices, n edges, is connected and loopless, and every degree is at least two. The cyclic order of meetings on each circuit reconstructs the quartic graph: create one vertex for each touch edge and connect consecutive touch-edge occurrences at every touch vertex. Degree-two touch vertices give two parallel edges in this reconstruction. Cyclic orders can be reversed independently.

Suppress the degree-two vertices. The remaining connected multigraph has branch degrees 2 plus a partition of 2n-20. For n=11 and 12 these are exactly the two and five profiles respectively listed in output.txt. Kernel loops now are possible. Fix the cyclic orders by assigning consecutive cyclic stub labels at every branch vertex. Every kernel is given by a perfect matching of the stubs. Enumerate every matching and take one representative per orbit under rotations and reversals within each branch group and adjacent swaps of equal-degree groups. These generate the relabelings of fixed profile preserving the unoriented cyclic orders. Discard disconnected kernels. For each surviving representative enumerate all ordered positive edge lengths summing to n, requiring length at least two on each loop. A length is the number of touch edges after subdivision. Degree-two rotations have only one unoriented cyclic order. Thus every admissible original graph is represented. Distinct representatives with subdivisions can give the same original graph or circuit polynomial. A candidate already has ten displayed circuits, but it can have more, so the maximum is checked separately.

## Exact circuit recurrence

A length-l chain along a kernel edge has l quartic vertices, its adjacent vertices linked by two parallel edges. Its four boundary stubs have three matchings: straight I, crossed S, and cap E which pairs the two ends on each side internally. Multiplying matchings by concatenation, each detached circuit has weight x. Thus S²=I, SE=ES=E and E²=xE. One vertex has operator T=I+S+E. Induction using these identities gives

$$T^l=2^{l-1}(I+S)+\frac{(x+2)^l-2^l}{x}E.$$

For each kernel the program traces the circuit count for each pattern of boundary matchings and groups the resulting monomials by the set of cap edges. It then contracts this multilinear table with the exact chain weights. Evaluation at 2^32 packs the ordinary coefficients; each is at most their sum 3^n < 2^32, and that sum is checked for every assignment. Direct half-edge enumeration on explicit reconstructed quartic graphs provides a separate check for one graph for each attained pair (branch degree profile, maximum circuit count). For the target histogram a strict increase following any previous strict decrease triggers failure, including a flat-bottomed valley.

## Counts

At 11 vertices, 4 connected kernel representatives and 89 subdivision assignments gave 33 distinct target polynomials. All 89 assignments had maximum ten. At 12 vertices, 29 representatives and 4,170 assignments gave 351 distinct target polynomials. Of those assignments, 4,153 had maximum ten and 17 had a larger maximum. Every target polynomial on both sizes passed the unimodality test. Counts of assignments are before identification of isomorphic reconstructed graphs.

Run python stage-50/undirected/touch/enumerate_touch.py from the repository root. output.txt records the profile-by-profile results.
