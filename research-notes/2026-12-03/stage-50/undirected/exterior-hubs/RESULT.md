# Every two-hub exterior on the six-cycle bridge witness

Attach each of the 22 leaves independently to either of two vertices U,V. Add any number of U–V edges and loops at either vertex, subject to even degree. **Every resulting full circuit polynomial is unimodal.** Thus even arbitrarily high exterior degrees, arbitrary leaf colorings, and arbitrary multigraphs on these two exterior vertices cannot extract a counterexample. Degree-two subdivisions preserve the result. For zero added edges the full polynomial is in fact log-concave for every admissible coloring.

## Exact finite reduction for an infinite family

Cut the bridge and mark its newly exposed stub on each side. Use the existing six-cycle open-path enumeration. For every side setting let e be the color at the leaf paired to the marked stub, C the number of mixed-color paths among other leaves, and h its internal circuit count. Keep the two polynomials in z^C x^h indexed by e. When side signatures multiply, opposite marked colors contribute one additional z from restoring the bridge. Swapping the two leaves of an unmarked vertex does not change its signature. Enumerating its three color multisets, with multiplicities 1,2,1, and both choices at the marked vertex represents all 2048 side colorings. Each of 3^6 settings per coloring is counted exactly once. Integer packing uses 24-bit digits, exceeding 3^12, and a stride of four in h, exceeding its maximum of two.

Let the parity of the number of leaves of either color be r. Add 2k+r U–V edges. At k=0 the two hub half-degrees are a>=b, and a leaf-pairing with C mixed paths gives t=(C+r)/2. At general k, there are 2(k+t) mixed paths. The two-hub closure identity in [feedback-two](../feedback-two.md) gives the following contribution after division by the common positive scalar (2k−1)!! and the common polynomial B_(a+k)/B_a, where B_j is the rose polynomial:

    x^h B_a(x) · product_{j=0}^{t-1}(2k+2j+1) · product_{j=t}^{b-1}(x+2k+2j).

Every coefficient in x is a polynomial in k of degree at most b. All remaining common factors have nonnegative coefficients and preserve unimodality: a linear factor x+c preserves the single sign change of first differences by taking positive sums of consecutive differences. Inserting a loop at a vertex with current degree 2d contributes x+2d by either closing the loop separately or splicing it in either orientation at one of the d local pairs. This proof also covers d=0, with the empty transition polynomial normalized to one.

For each colored boundary signature the checker computes the b+1 integer samples at k=0,...,b of all consecutive coefficient differences in x. These determine their Newton forward polynomials exactly. At the left endpoint of an integer interval, nonnegative forward differences imply a nonnegative polynomial throughout the interval by Newton's binomial expansion. The corresponding test starting at the right endpoint uses reversed samples. Bounds on a finite interval of fewer than b+1 points need only its own samples. Negating all samples certifies nonpositivity. On each interval, the checker rules out a possibly negative coefficient difference followed by a possibly positive one. It covers all k>=0 by finite intervals and an infinite final interval; a failed certificate raises an assertion. The cap on the search for a tail certificate does not truncate the proved range. The tail test itself is on the entire half-line.

## Reproduction

Run Python 3 with SymPy installed (imported by the reused cycle enumerator):

    python stage-50/undirected/exterior-hubs/check.py
    python stage-50/undirected/exterior-hubs/infinite.py

The zero-extra-edge check covers 2,097,152 admissible labelled colorings, with 9,076 distinct full polynomials, all log-concave. It also checks their total numbers of transitions directly from the degrees. The infinite check covers **18,139** distinct (half-degree, parity, packed signature) triples from both parity classes. All sign certificates passed. Every leaf must attach to one of the two hubs in this theorem. Pairing some leaves directly while others attach to hubs is a further case, as are exteriors with at least three branching vertices. [Finite output](check-output.txt) · [Infinite certificates](infinite-output.txt)
