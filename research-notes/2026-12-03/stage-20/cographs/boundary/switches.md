# Boundary switches for the induced-edge polynomial

Write P for Samanta's induced-edge polynomial. A first collision means a nonisomorphic equal-P pair of minimum vertex order amongst cographs.

## A two-terminal Whitney twist cannot be a first collision

First, if two vertex-deleted cards of a cograph are isomorphic, an automorphism takes one deleted vertex to the other. Induct on the order. Complementation preserves the assertion and permits treating the disconnected case. If x and y lie in one component A, cancel the other connected components from the two cards and apply induction to A. Otherwise let A and B be their respective components. After cancelling all untouched components the card equation is
[
(A-x)sqcup Bsimeq Asqcup(B-y).
]
The connected component A on the right is too large to occur inside A-x, so it must be isomorphic to B. Cancelling gives A-x isomorphic to B-y. Transfer y along an isomorphism from B to A and use induction inside A to obtain an isomorphism from A to B sending x to y. Swap the two components by this isomorphism and its inverse. This includes singleton components.

Now suppose two induced pieces A and B meet in exactly two terminals x,y, agree on whether xy is an edge, and have no edges between their interiors. Compare the two ways of matching the terminals. Conditional subset sums for selecting neither or both terminals are unchanged by the twist. Selecting x alone or y alone gives the exact identity
[
 u(P_{m straight}-P_{m twisted})
 = (P_{A-y}-P_{A-x})(P_{B-y}-P_{B-x}).
]
Indeed, each gluing product counts a selected terminal twice; multiplication by u clears the correction, and the contributions of subsets omitting both terminals cancel in each difference. The induced edge xy affects neither surviving state.

If both outputs are cographs and both interiors are nonempty, equality therefore forces two smaller cographs (the two deletion cards of one piece) to have equal P. In the absence of a smaller collision they are isomorphic. The card lemma supplies an automorphism exchanging the roles of x and y only if it swaps the pair as a set. The card lemma by itself only sends x to y. For cographs this gap is filled by the following involution lemma.

**Involution lemma.** Any two vertices in one automorphism orbit of a cograph are interchanged by an involution. Work on the reduced cotree. In the first node where their child branches differ, the two child subtrees are isomorphic by a rooted isomorphism sending x to y, because a cotree automorphism sending x to y fixes their least common ancestor: it must fix this ancestor since its image is the unique ancestor of y at that depth. Exchange the branches by that isomorphism and its inverse, fixing everything else. Thus the two gluings are isomorphic, ruling out a first collision. Complementation also covers the case of all edges between the interiors by applying the same argument to the complementary output pair.

## Four modules with crossed partners

Let J(X,Y) denote join and consider
[
 J(A,C)sqcup J(B,D), qquad J(A,D)sqcup J(B,C).
]
Their polynomials are equal exactly when P_A=P_B or P_C=P_D. This holds for arbitrary finite simple graphs. Write a_i,b_i,c_i,d_i for the rows in u of their respective P, and let r and s be the first rows in which a differs from b and c differs from d. The polynomial of a join is the bilinear form with kernel M_ij = u^(i+j) v^(ij). The difference between the displayed products is a 2 by 2 determinant. Expand by the Cauchy–Binet formula; its terms use an ordered pair of row indices and an ordered pair of column indices. The smallest weight of a nonzero row minor is uniquely attained at (0,r), because a_0=b_0=1 and all previous entries agree; analogously for (0,s). Thus the first nonzero coefficient of the difference, in degree r+s, equals
[
 (b_r-a_r)(d_s-c_s)(v^{rs}-1).
]
It cannot vanish. Equal constituent polynomials give the converse by bilinearity. This excludes all four-module crossed-partner constructions as first cograph collisions.
## Three terminals with a fixed third terminal

For pieces meeting exactly in x,y,z, suppose the common terminal graph is invariant under interchanging x and y. For each piece let F(T) be the raw weighted sum over all subsets containing T. Set D1=F(x,z)−F(y,z) and D0=F(x)−F(y)−D1. These differences cancel terms selecting both x and y. Writing e for the common adjacency of z to x and y, the swap difference is
[
 (P_{m straight}-P_{m twisted})
 =D_{A0}D_{B0}/u+D_{A1}D_{B1}/(u^2 v^e).
]
The divisions remove the duplicated contributions of the shared vertices and edges. Thus pieces with two nonzero states can match only if the product of their D1/D0 ratios is −u v^e.

The search checks all 5,546,476 eligible triples in cographs of orders 3 through 11 (x,y unordered). Two field evaluations discard unequal ratios. It checks that every double-zero signature (1,458,040 triples) admits an actual terminal swap fixing z, via the colored reduced cotree. There are no pieces supported only on the 0-state, so complementary single-state supports cannot match. For the remaining ratio matches, no pair permits both gluings to be cographs. This excludes a nonisomorphic collision in this particular construction with both pieces of order at most 11; the glued graph may have up to 19 vertices.

The structural gluing test records which three-terminal neighborhoods occur among each piece's interior vertices and which such neighborhoods give a cograph on adding one new vertex. Every vertex of either interior must be an admissible extension to the other piece in both orientations, which is necessary. It is sufficient too: an induced P4 meeting both interiors either uses a single interior vertex from one side, or uses two from each side and then has no cross edges. To check a new extension, an induced P4 has the new vertex as an endpoint either in the graph or its complement. Its neighbor on that path must distinguish two adjacent outside vertices. Testing this condition in both graphs is exact.

Source and transcript are three.cpp and run11.txt. The earlier run9.txt counted matches before checking cograph compatibility. No general cograph counterexample was found.
