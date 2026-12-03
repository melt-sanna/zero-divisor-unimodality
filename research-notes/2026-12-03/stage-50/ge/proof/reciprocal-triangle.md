# The reciprocal triangle bound: two replicas and the rooted-tree obstacle

For positive counts A,B,C the proposed weaker bound and its permutations are equivalent to AB,AC,BC being triangle side lengths. The exact region S implies the bound since atanh(r)<=r/(1-r²). I do not have a proof for arbitrary quartic gadgets. Two natural stronger intermediates fail, one already on an ordinary two-vertex graph.

## A sharper two-replica reduction

For a locally weighted vertex with transition weights w_0,w_1,w_2 satisfying the reciprocal inequalities, set

    t_i=(w_i w_j+w_i w_k-w_j w_k)/2    ({i,j,k}={0,1,2}).

These three numbers are nonnegative. A two-replica local transition pair (p,q) has weight w_p² if p=q; if p!=q its weight equals t_p+t_q. Expand every distinct pair by marking one of its used labels. Once the equal sites and both their common labels are fixed, smooth them identically in both replicas. Any internal circuit left isolated by that smoothing kills the contribution. At each remaining site fix the marked label r_i. Exactly one replica uses r_i, and the other uses either of the two alternative labels. The coefficient t_(r_i) is independent of which replica uses the mark or which alternative the other uses. For equal weights all these operations are a positive decomposition of the ordinary product.

Fix the resulting graph and the marked default setting r (it may have closed circuits). Let p_j(H) count zero-loop settings of terminal type j differing from r at exactly the subset H of sites. The two-replica counts in this stratum are therefore

    Q_ij = sum_(H subset E) p_i(H) p_j(E minus H).

If the three Q_ij satisfy their triangle inequalities for every such marked graph, summing these positive strata proves the desired result, even with arbitrary locally reciprocal-admissible weights. This reduces the switching target to complementary *activity subsets*, with the alternatives on each active site summed. It is stronger than merely restricting the two replicas to have different transitions at every surviving site. Neither stronger reduction is proved here.

**The complementary subsets must communicate.** An attempted involution that preserves the unordered pair {H,E minus H} cannot suffice. Take two quartic vertices 0,1 connected by two labeled parallel edges. Attach terminal edges numbered in the following complete edge order:

    (1,2),(1,3),(0,4),(0,5),(0,1),(0,1).

Terminals 2,3,4,5 are in increasing boundary-label order. At each vertex put the incident ends in increasing edge order (indices 0,1,2,3). At vertex 0 pair by XOR mask 3, at vertex 1 by mask 2, defining r. Write the three terminal types in order by the partner of terminal 2 being 3,4,5. Then

    p(empty)=(0,0,1),       p({0,1})=(2,0,1).

Thus the three product contributions on the unordered split {empty,{0,1}} are (0,2,0); the triangle bound fails there. The whole gadget has counts (4,2,2), which do satisfy the ordinary bound. This directly distinguishes a genuine obstruction to termwise switching from a counterexample to the problem.

**Finite check of a coarser stratum.** Fix only the disagreement positions, without fixing the distinguished local label. Whole position strata satisfied the product triangles on 12,661 occupied masks across 377 positive-signature fixed-seed graphs on one to seven sites. Equality occurred. This is a sampled check, not coverage of those sizes or a proof. [Code](reciprocal_overlap.py) · [Output](reciprocal-overlap-output.txt)

## Why the natural all-minors stability route loses the bound

Put an apex on the four ports with edge variables x_i, and use y_e on each original gadget edge. Take the weighted spanning-tree polynomial of the resulting graph and multiply it by the product over all internal vertices v of the sum of y_e over incident half-edges, counting a loop twice. Extract the coefficient of the product of all y_e. Both factors are real stable: for the tree factor this follows from the reduced Laplacian determinant (positive imaginary parts make it nonsingular on a connected graph); the vertex factors are positive linear forms. The coefficient extraction preserves stability by differentiation and real specialization. Its degree in the four x variables is exactly two.

Removing the apex from one chosen spanning tree gives two forest components, one rooted at each selected port. Every remaining internal vertex chooses one outgoing edge in the complementary edge set. Extracting exactly one power per y_e enforces complementary orientations as in [the common-grove identity](common-grove.md). The coefficient x_i x_j thus counts all admissible two-forests separating i and j, with weight two per complementary cycle. That coefficient is 2S plus the two allowed two-versus-two grove weights, hence is exactly the sum of the two routing counts not pairing i and j.

For A=12|34, B=13|24, C=14|23, the symmetric zero-diagonal coefficient matrix has opposite-edge entries B+C,A+C,A+B respectively. Its four eigenvalues are 2(A+B+C),-2A,-2B,-2C, by the four Hadamard sign vectors. Accordingly the Lorentzian signature of this particular quadratic holds for *every* nonnegative triple, even (3,3,1), which violates the reciprocal triangle. Real stability itself gives nothing stronger here: any nonnegative multi-affine quadratic with that inertia is stable, as follows from the reversed Cauchy inequality on the Lorentz cone, or by direct real-rootedness on every positive direction. Thus one cannot deduce the desired inequality just from the full four-port rooted-forest polynomial being stable.

## Larger-than-S closure under two-glue

The relaxed reciprocal region itself is closed under every two-glue, even for input triples outside S. Write s=b+c, x=a/s, y=(b-c)/s in the channel used for gluing. The three reciprocal triangles become

    1-y² <= 4x,          4x |y| <= 1-y².

The glued coordinates are x'=x_1+x_2 and |y'|=|y_1 y_2| by the original glue formulas. For the lower bound use (1-y_1²)(1-y_2²)>=0. For the upper bound put h_i=|y_i|; it follows from

    1-h_1² h_2² - h_2(1-h_1²)-h_1(1-h_2²)
       = (1-h_1 h_2)(1-h_1)(1-h_2) >= 0.

Degenerate pure-channel limits follow by continuity. This algebra alone does not cover a general ordinary graph. Existing compatibility results for Euler tours concern existence of tours that disagree locally, not the three boundary products with zero internal circuits. [Bouchet, compatible Euler tours](https://www.sciencedirect.com/science/article/pii/S0195669883710541) · [Ge and Štefankovič, original glue formulas](https://arxiv.org/pdf/1009.5019#page=11)
The stronger marked-default test was then run separately. It passed in all 24,846 tested marked strata on 200 fixed-seed graphs of sizes 2–10, with 7,710 nonzero equality cases. All default choices were checked on each sampled positive graph through size five; larger graphs used 150 sampled defaults. The two-vertex complementary-subset obstruction was also independently asserted in the same script.
