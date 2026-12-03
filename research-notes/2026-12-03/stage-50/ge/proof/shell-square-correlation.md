# Two independent four-cycle exchanges can be perfectly correlated

Use the ten shell-stub labels from [the five-vertex shell](shell-ten-obstruction.md). Fix the common pair (6,7) separately; the correlator itself is a **connected eight-port** graph. On the remaining labels the targets are

    M = (0,3)(5,8) (1,2)(4,9),
    N = (0,5)(3,8) (1,4)(2,9).

Their union consists of two alternating four-cycles. Let H1,H2 exchange just one alternating four-cycle between M and N.

**A connected unweighted counterexample to the exchange principle.** Make an ordinary four-cycle with one red and one blue port at each vertex. In cyclic order use the red/blue label pairs (0,1),(3,4),(8,9),(5,2). Each vertex has exactly three ordinary pairings. Uniformly count all settings with no internal closed circuit. Then the eight-port counts of (M,N,H1,H2) are exactly (1,1,0,0).

To see this, condition momentarily on every terminal path being monochromatic. At each vertex the two distinct-color leaves must be sent to the two incident square edges. Those edges then receive different colors. A proper two-edge-coloring of an even cycle has precisely two possibilities, both realized uniquely. Their output matchings are M and N. Both hybrids are also monochromatic, so neither occurs. Unconditionally there are 3^4-1=80 valid settings; only the setting that pairs the two leaves at every vertex seals the interior square into a circuit. Hence the actual law assigns 1/80, not 1/2, to each desired matching. Erasing all mixed-color paths would artificially postselect away 78 actual routings.

**All four counts can be positive, with arbitrarily high odds ratio.** On the external wires labeled 3 and 5 attach an ordinary doubled chain of k quartic vertices with its dominant transition chosen to continue both labeled wires. Its effective weights, after dropping 2^(k-1), are k for continuation, 1 for permuting labels 3 and 5, and 1 for pairing those two outward ends. This follows by the zero-turnback/one-turnback count on a doubled chain. Interchanging 3,5 interchanges the two choices on the first alternating four-cycle and leaves the second unchanged. An outward cap (3,5) contributes to none of M,N,H1,H2. Consequently the exact relative counts become

    (k,k,1,1),
    P(M) P(N) / [P(H1) P(H2)] = k².

This defeats any graph-independent multiplicative upper bound, and also any positive lower bound for the total hybrid probability as a fixed fraction of the smaller target probability, even when every one of these four probabilities is strictly positive. The graph is connected and unweighted after replacing the macro by the doubled chain. The assertion concerns eight-port exchanges, not the four-port Ge–Štefankovič conjecture.

## All cut-certified double obstructions have square form

Suppose a connected even-degree eight-port network routes M,N. Suppose the absence of H1 and H2 is each witnessed by an edge cut that the prescribed matching would have to cross more often than the size of that cut. Then the graph splits into four (possibly internally disconnected) regions arranged on a square, each with one red and one blue external port and exactly two outgoing edges. No other edges run between regions. This is a statement about cut certificates; general multi-pair linkage failures need not have such certificates.

Indeed, a witnessing cut for H1 must see a strictly larger crossing demand than *both* M and N. On each alternating four-cycle the two internal choices can only differ in cut demand by two; this occurs exactly for a two-versus-two split that one choice respects. Thus on each four-cycle the cut must distinguish its two choices, and H1 takes the crossing choice twice, requiring four crossings, versus two each for M,N. The cut has at least two edges, less than four, and even size by degree parity (four terminals lie on its chosen side). Its size is two. For the other hybrid the two splits on each four-cycle are interchanged. The two cuts therefore yield four nonempty intersections, each containing one port of each color. Each such region has positive even degree to the other regions by connectedness and the even number of its ports. The two cuts together pay for at most four inter-region edges. Four regions of degree at least two require at least four, so all have degree two, no diagonal edge can have been counted twice, and their connected quotient is a four-cycle. An edge incident to a terminal itself is harmless: a region with a direct terminal-to-bond wire is an allowed four-port routing block.

Give each region arbitrary nonnegative effective four-port weights (a_i,b_i,c_i), where the first two assign its two colors to its two incident bonds in the orientations of the two global phases, and the third pairs its two colors together. Then

    U=product a_i,    V=product b_i,
    Z=product(a_i+b_i+c_i)-product c_i >= product(a_i+b_i).

Here U,V count the two targets and Z counts all valid exterior settings (ignoring positive factors internal to the four blocks). A detached square circuit occurs exactly if all four regions chose c. Generalized Hölder, or AM-GM on the terms with each fixed number of a factors, gives

    (U/Z)^(1/4) + (V/Z)^(1/4) <= 1.

Thus equal target weights give combined probability at most 1/8 even with arbitrary regional weights. This explains why the strong correlation in the example fails to concentrate the *unconditioned* matching distribution.

## The complete five-vertex shell is safe for every such square

Fix (6,7) as a direct common wire. Up to square symmetry, fix the cyclic red order (0,3,8,5). To route both targets, the two blue edges for M must complement the two red edges for M; those for N complement the red edges for N. The starting blue label can be 1,2,4,9, after which the N-partner, M-partner, and remaining label determine the rest. These four possibilities are all the alignments.

For every alignment and **arbitrary nonnegative regional four-port triples**, the normalized complete shell counts satisfy

    C²-A(B-C) >= 1829/654481 > 0,       A>=B>=C,  A+B+C=1,

whenever their total is positive. This rules out an original-conjecture counterexample throughout this cut-obstructed equality architecture, even for regional laws not themselves subject to the original conjecture.

For verification split each local nonnegative triple into the six possible coordinate orders. In a fixed order it is a nonnegative combination of the indicator of its strongest coordinate, the indicator of its strongest two coordinates, and the all-ones triple. By multilinearity the normalized shell output lies in the convex hull of at most 3^4 explicitly counted normalized outputs. Do this for all 6^4 regional orderings. In each of the six sorted output chambers, use middle coordinate b and least coordinate c. The normalized quantity C²-A(B-C) equals c-b+b². Its minimum on the clipped rational polygon occurs on its boundary since its derivative with respect to c is one. On each edge evaluate endpoints and the unique interior critical point of this quadratic when present. All computations are rational. The ordinary four-vertex square with the displayed alignment gives complete shell counts (2816,2816,2816).

[Reproducible calculation](shell_square_correlation.py) · [Four alignment results](shell-square-correlation-output.txt). The program independently enumerates all local settings, verifies the monochromatic law, and checks the positive four-count construction at k=1,2,5,31,257 in addition to the all-k argument above.
