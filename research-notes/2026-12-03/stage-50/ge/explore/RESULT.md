# Irreducible macrograph searches for Ge–Štefankovič Conjecture 1

We found no counterexample. The exact discrete experiment covers 167,961,600 assignments to ten particular randomly generated macrograph instances; an independent numerical optimization over a broader local weight set approached 0.993764 of the permitted asymmetry on a ten-site macrograph. The threshold for an actual violation is strictly above 1. Neither experiment proves Conjecture 1.

The source normalizes the three counts of transition settings with precisely two open routes covering every edge, with no extra closed circuit. For descending raw counts A,B,C and A>C, its inequality is equivalent to

    B/(A+C) <= atanh(C/A).

This follows by moving the exponential to one side and taking logarithms. In particular A(B-C)<=C² is a stronger sufficient inequality, from atanh(t)>=t. Positive finite odd partial sums of the atanh series can certify cases beyond this sufficient inequality. [Ge–Štefankovič, §5.2](https://arxiv.org/pdf/1009.5019#page=13)

## Exact realizable substitutions

Generate simple 4-regular graphs and cut two vertex-disjoint edges, obtaining four terminals. Require at least three-edge-connectivity of the remaining internal graph; consequently it cannot separate into two nonempty macrograph sides along a two-edge join. At each site choose any permutation of (5,4,3), independently. This triple is exactly realizable up to scale by a six-vertex ordinary four-regular gadget. Two-gluing uniform vertices with their first channels aligned gives (2,1,1) up to scale, and gluing once more gives (3,1,1). Permute each of two copies to (1,3,1) and two-glue them: equations (9)–(11) give (8,6,10), equivalent to the desired triple. Thus complete substitutions produce actual 48-, 54-, or 60-vertex gadgets. Three-edge connectivity is asserted for the macrograph; each substitution gadget does contain natural two-glues.

For four 8-site instances, four 9-site instances and two 10-site instances, exhaust all 6^n independent choices. All resulting descending counts satisfy the stronger integer inequality A(B-C)<=C². Counts are computed by contracting a three-output Boolean tensor that traces all 3^n macro-level transition settings. Trace from terminal 0, then from one of the remaining two ends. Exactly 2n local pairs must be traversed by the two routes, or a closed component remains and the setting is excluded. The terminal paired with 0 selects the output. Contraction uses integer arithmetic; the coefficient sum is at most 12^10, below signed 64-bit overflow, and the potentially larger final cross-products switch to Python integers if necessary. Counts refer to labelled weight assignments; the number of nonisomorphic resulting gadgets was not computed.

## Broader local weights close to the conjectured boundary

Use all distinct permutations of rational triples obtained by rounding the smaller coordinate upwards from f(beta) on the program's grid, together with the uniform triple. Rational partial sums certify that every rounded triple belongs to S. Theorem 6 provides arbitrarily accurate ordinary gadget approximants. The proof does not claim exact realization of each rounded triple. On four independently generated instances at each order 8,9,10,11, try six random starts and coordinate-ascent sweeps. Compare by (beta-gamma)/(beta-f(beta)) with the normalized descending signature. The search evaluated 224,724 single-site candidate replacements, including repeats. The largest score was 0.9937642911. Its output counts were independently of floating-point scoring recontracted in integer arithmetic; a rational lower partial sum of atanh certifies strict containment. The full winning edge iteration order, terminal order, local triples, and integer counts appear in the saved output.

Reproduce with Python, NumPy 2.5.5 and NetworkX 3.7:

    python stage-50/ge/explore/discrete.py
    python stage-50/ge/explore/macro.py

[Exact output](discrete-output.txt) · [Optimization output and strongest signature](search.txt)
