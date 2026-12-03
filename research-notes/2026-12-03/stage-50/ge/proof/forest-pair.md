# A coefficientwise two-root forest, tree and unicycle inequality

Let G be any finite undirected edge-labelled multigraph with two distinct vertices a,b. Parallel edges carry independent indeterminates, and loops are allowed. Use the product of the variables of the **included** edges as weight. Let T count spanning trees, F count spanning forests with precisely two components separating a and b, and U count connected spanning unicycles whose unique cycle contains both a and b. A pair of parallel edges counts as a cycle of length two. Then

    T² − 2 F U − F² ∑_{e directly joining a and b} x_e²

has nonnegative integer coefficients. On a graph consisting only of the roots and arbitrary parallel edges between them the polynomial is zero, so the direct-edge correction can be attained with equality. This is a standalone graph-polynomial result. The [source audit](forest-pair-sources.md) records related forest identities and the limits of the literature search; priority is not established.

## A squarefree partition inequality

Consider a q-vertex M with exactly 2q−2 individually labelled edges. Let t(M) count ordered red/blue partitions of all edges into two spanning trees. Let f(M) count partitions into a distinguished separating forest and a distinguished unicycle as defined above. We prove D(M)=t(M)−2f(M)>=0 by reducing the number of nonroot vertices. Loops force both counts to vanish: neither tree nor forest can use a loop, and a loop that is the unique cycle cannot contain both distinct roots. If M is disconnected, neither type can use all edges since both require a spanning connected factor. Below assume the graph connected and loopless.

In both factors of either partition, each nonroot vertex v must have positive degree. This holds in F because every component contains exactly one of the roots, so an isolated nonroot is impossible. Thus degree below two at a nonroot forces both counts to vanish. There are two exact reductions.

- If v has degree two, each factor receives one of its incident edges, as a leaf edge. Removing v leaves a partition of M−v into the same types. Conversely each reduced partition extends in two ways, distinguished by which labelled edge the first factor receives, even if the two neighbors coincide. Consequently both counts, hence D, double.
- If v has degree three, one factor takes a single edge at v and the other takes the remaining two. For each of the three choices of singleton remove v, delete its singleton edge and replace its other two edges by one new labelled edge between their other ends. In any reduced partition the factor containing the new edge tells which original factor contained the two-edge path. Subdividing the new edge and attaching the omitted leaf edge to the opposite factor gives the inverse. Subdivision at a nonroot preserves acyclicity, the root-separating components, and membership of both roots on the unique cycle. A virtual loop yields no valid reduced partition: before suppression there would be a two-edge cycle through the nonroot v and at most one root. Thus both original counts are the sums of their corresponding three reduced counts, as is D.

After these reductions all nonroots have degree at least four. The degree sum is 4q−4, so deg(a)+deg(b)<=4. If either root has degree below two, the two trees cannot each use a root edge, and the unicycle cannot have that root on its cycle. Otherwise both roots have degree two. Write the incident labelled edges of a as ax,ay, allowing x=y. Delete a and those two edges to form N. Define t(N) as an ordered spanning-tree pair count without root conditions; the one-vertex empty graph has one such partition.

For tree pairs of M, each tree must attach a by one of its two edges, so t(M)=2t(N). In a forest/unicycle partition both edges at a must be on the unicycle; a is consequently isolated in the forest, and the rest of the forest is a tree of N. Deleting a from the unicycle breaks its unique cycle and leaves a tree of N. In the reverse direction, start from an ordered tree partition (T1,T2) of N. Adjoin isolated a to T1 and both edges ax,ay to T2. The resulting cycle contains b exactly when b lies on the unique x-to-y path of T2, endpoints included. If x=y that path consists of x alone, agreeing with the two-edge cycle case. Thus f(M) is precisely the number of ordered tree partitions of N passing that test. In fact D(M) equals twice the number failing it. This exhausts the base situations, proves the squarefree inequality, and supplies a nonnegative recursion for its slack.

## Polarization recovers every coefficient, including repeated direct edges

All three products in the theorem are homogeneous of degree 2q−2 and have individual edge exponents at most two. In the correction this uses the fact that no separating forest contains a direct edge between the roots. Fix an exponent vector m of this degree, and replace edge e by m_e distinctly labelled parallel copies with variables y_ej (delete it if m_e=0). Write X_e=sum_j y_ej and let a tilde indicate graph polynomials of the cloned graph. Trees and forests cannot use two clones of the same original edge. Thus T̃=T(X) and F̃=F(X).

Any counted cloned unicycle using at most one clone per original edge contributes to U(X). If it uses two clones of one original edge, their parallel pair is already its unique cycle, so the original edge must directly join a and b. Removing the two clones leaves a separating spanning forest: the two ends of the cycle lie in different components, each with its attached branches. Conversely a separating forest uses no direct clone and any unordered pair from one original direct edge restores exactly such a unicycle. Therefore

    Ũ = U(X) + F(X) ∑_{e direct} ∑_{j<k} y_ej y_ek.

Take the coefficient of the squarefree product of all clone variables in T̃²−2F̃Ũ. It is nonnegative by the partition result (the clone graph has 2q−2 edges). In extracting this coefficient one can replace 2∑_{j<k} y_ej y_ek by X_e²: the omitted individual clone squares cannot contribute to a squarefree monomial. The resulting squarefree coefficient is exactly

    (∏_e m_e!) [x^m] (T²−2FU−F² ∑_{e direct} x_e²),

since the m_e-th power of X_e contributes each of its distinct clones exactly once in m_e! orders. Division by this positive integer completes the proof. Different original parallel direct edges generate no new correction terms between them; cycles on two different originals already belong to U(X).

## Independent executable checks

Run from the project root:

    python -u stage-50/ge/proof/forest_pair.py

The program separately classifies all edge subsets by connected components. For a spanning unicycle, its cycle edges are exactly the edges whose deletion leaves a spanning tree, providing an independent test for both roots. It compares **both** raw partition counts to the degree reductions and the root-path terminal case. With the labels of the vertices and roots fixed, it covers all edge multiplicity multisets, including loops, with q=2,3,4 and 2q−2 edges (6, 126 and 5,005 graphs). It also checks 375 generated instances at each of q=5,6,7. Parallel edges are distinguished in the counted partitions, even when a graph is represented by a sorted multiset.

Finally the program multiplies the original polynomials directly and checks the tree-pair polarization identity and the forest/unicycle surplus separately for every possible degree-2q−2 exponent vector on four specified examples. The 1,991 tested coefficients include 233 nonzero direct-edge corrections. [Checker](forest_pair.py) · [Actual output](forest-pair-output.txt)

**Stronger path-level result.** A labelled injection preserves both full ordered root paths, hence also the linked exit edges and arbitrary color multisets at the two roots. It yields a pointwise bound using the exit distribution and recovers the direct-edge correction. [Proof and independent refined checks](forest-path-pair.md)
