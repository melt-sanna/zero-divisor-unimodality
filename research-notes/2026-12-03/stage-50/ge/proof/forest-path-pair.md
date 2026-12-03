# The forest/tree injection preserves both entire ordered root paths

Use the [definitions and basic inequality](forest-pair.md). All paths below are simple paths from a to b, with labelled edge sequences oriented from a to b. Given a path P, let T_P count trees whose unique a-to-b path is P. For a simple cycle W through the roots let U_W count spanning unicycles with that specific cycle.

**Path-pair theorem.** For any two internally vertex-disjoint, edge-disjoint a-to-b paths P,Q, coefficientwise

    T_P T_Q >= F U_(P union Q).

Parallel direct a-to-b edges may serve as two distinct one-edge paths. The first tree receives P and the second receives Q, preserving the pairing of the two root exits. Summing over ordered pairs P,Q gives 2FU on the right. On the left it counts only tree pairs with edge-disjoint, internally vertex-disjoint root paths.

**Explicit injection for squarefree support.** Work on the subgraph M with all edges of a prescribed squarefree support, 2q−2 edges. An input consists of a partition into F and U, together with an ordering (P,Q) of the two cycle arcs. We produce an ordered pair of spanning trees partitioning the same edges, with *exactly* those two paths in that order. Use any fixed rule to select a lowest-labelled nonroot of degree at most three, independent of the input partition.

Such a vertex always exists unless only the two roots remain. Each root needs at least two incidences in U. When q>2, F contains a nonroot, and its path to the root of its component uses at least one further root incidence. Thus the two roots together have degree at least five; the sum 4q−4 would be exceeded if every nonroot had degree at least four. Each nonroot has degree at least two in a valid input. Loops are impossible in a valid input.

* If v has degree two, one incident edge is a leaf of F and one a leaf of U; neither lies on either arc. Delete v and recurse. Attach the F leaf to the first resulting tree and the U leaf to the second. Both paths are unchanged. Inverting on the image, the first tree identifies which leaf belonged to F.
* If v has degree three, call the edge isolated in one factor the singleton. Replace the two-edge passage in the other factor by one labelled virtual edge, and delete v and its singleton. Carry the ordered paths through this suppression; if a path uses v, it uses both edges of that passage. The reduced input is again a separating forest and a rooted unicycle with ordered arcs. Recurse, expand the virtual edge in whichever tree contains it, and append the singleton as a leaf of the opposite tree. Each root path expands back into its exact original edge sequence. In reversing the injection, the singleton is identified from the branch occupied only once at v in the output. It determines the same reduced graph; the inverse of the recursive map reveals which original factor contained the compressed passage. Thus different singleton branches do not collide.
* With only a and b left, the two labelled edges of the input unicycle must both directly connect the roots. Send its first ordered arc to the first tree and its second to the second tree. This is injective.

These operations prove injectivity on the whole squarefree support at once, including all choices of ordered arcs. An output need not be in the image. In particular, this argument does not assert a bijection.

**Arbitrary monomials.** Apply the injection on distinct parallel clones representing all occurrences of every edge in the desired monomial. Demand the two oriented arcs project to P,Q, respectively. They may not contain two clones of the same edge, since P,Q are edge-disjoint. Thus no extra clone-only two-cycle enters this restricted demand. A projected tree remains a tree; its path projects in the indicated order. Each original ordered tree pair or ordered forest/unicycle object of that monomial has exactly the common multiplicity product_e m_e! of lifts onto the labelled squarefree support: assign the distinct clones to the occurrences in the distinguished factors. Cancellation gives the stated coefficient inequality. This also gives a direct positive coefficient expansion for the unrestricted slack by summing the nonnegative fixed-path differences and the tree pairs whose paths do not form a cycle.

**Arbitrary exit colors and coupled exit pairs.** Color the labelled incidences at a and b separately, allowing unrelated edges to share a color. For an ordered tree pair record the ordered two pairs of colors

    ((a-exit of tree 1,b-exit of tree 1),(a-exit of tree 2,b-exit of tree 2)).

For each oriented choice of the first arc of a forest/unicycle object use that same convention. For every specified joint value, the tree-pair polynomial dominates the sum over all such oriented F/U objects coefficientwise. Indeed sum the path-pair theorem on matching ordered arcs, then add any other relevant tree pairs. Forgetting the relation between opposite ends, retaining only the unordered color multiset I at a and J at b, gives TT_(I,J) >= 2 (FU)_(I,J). This includes repeated *colors*; distinct physical cycle exits may have the same color. If the colors are distinct edge identifiers at each root, a genuinely repeated identifier rules out that unicycle sector. Thus two roots and both exit pairing bijections are controlled simultaneously, with multiplicity convention handled by orienting one of the two cycle arcs first.

**Pointwise consequence.** At nonnegative weights with T>0, draw two independent spanning trees from their weighted law. Let p_e, q_f be the two endpoint exit distributions of one root path, and r_ef their joint law, using actual edge identifiers. The mass of tree pairs with distinct exits at *both* roots is exactly

    T² (1 − sum_e p_e² − sum_f q_f² + sum_ef r_ef²).

It bounds 2FU from above, and the mass with disjoint entire paths as in the theorem is an even sharper bound. In particular, if d_a,d_b are the numbers of possible positive-probability exits, then 2FU/T² <= min(1−1/d_a, 1−1/d_b) by Cauchy–Schwarz. The original direct-edge correction follows as well: pairs where both root paths equal the same one-edge direct path are disjoint from the image. Removing that edge from each tree gives two arbitrary separating forests, contributing x_e² F².

**Relation to principal-minor inequalities.** Contracting the vertices of P to a root identifies T_P divided by its path monomial with the forest sum rooted at all vertices of P (one such root per component). Likewise U_W divided by its cycle monomial is the forest sum rooted at all vertices of W. Using the all-minors matrix-tree theorem, the fixed-path difference is a difference of products of principal Laplacian minors of the type in Hadamard–Fischer. Numerical positive semidefiniteness alone does not prove formal coefficientwise positivity. This connection warrants a more extensive priority check. No priority claim is made.

**Checks.** Run from the project root:

    python -u stage-50/ge/proof/forest_path_pair.py

For q=2,3,4 every root-labelled edge multiplicity multiset of size 2q−2 was checked, including loops and parallel edges. A further 150 generated supports at each of q=5,6,7 were seeded with a valid F/U partition. Every possible input on each tested support was mapped by the explicit recursion. For each image the independent checker verified the spanning-tree property of both factors, no edge collisions, the exact two oriented edge sequences, and uniqueness among the images on this support. It separately multiplied the original polynomials in four graphs and checked coefficients grouped by whole ordered paths, by linked exit-edge pairs, and by coarsened two-root color multisets, including monomials with repeated edges. The fourth test has a K_(2,2) middle and realizes both opposite exit bijections on identical unordered endpoint sets. [Program](forest_path_pair.py) · [Actual output](forest-path-output.txt)

