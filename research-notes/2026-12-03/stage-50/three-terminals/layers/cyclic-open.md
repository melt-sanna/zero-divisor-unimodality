# Internal circuits invalidate the fixed-height Poisson-binomial hypothesis

In a connected unweighted open quartic graph let h count internal circuits and m count red-blue terminal paths. Put T=floor(m/2). On the slice **h=1**, T can have nonreal zeros and can even have a strict valley. The examples below are open diagrams conditioned on h; they do not give an unconditioned ABS58 counterexample.

**Construction.** Take two disjoint even n-cycles with vertices L_0,...,L_{n−1} and R_0,...,R_{n−1}. Add one red and one blue leaf to each left vertex. Add two red leaves at every even right vertex and two blue leaves at every odd right vertex. Remove one red leaf from each of L_0 and R_0 and put a bridge between those vertices instead. The resulting graph has cycle rank two. All internal vertices have degree four. Label every edge and give the three pairings at each vertex equal weight.

For n=4 the count vectors by increasing T are

| Internal circuits | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| h=0 | 32 | 1440 | 3344 | 1584 |
| h=1 | 2 | 48 | 70 | 40 |
| h=2 | 0 | 0 | 1 | 0 |
| All, ordinary | 34 | 1488 | 3415 | 1624 |
| All, weight 2^h | 36 | 1536 | 3488 | 1664 |

The cubic in the h=1 row has discriminant −4,483,520, hence exactly one real root. The h=0, ordinary and 2^h cubics have strictly positive discriminants and positive coefficients, so all their zeros are negative real. The actual discriminants appear in the output below. The weighting 2^h in the oriented forest argument counts the two choices of orientation around every internal circle. That full weighted assertion remains valid even here.

For n=6 the h=1 slice has coefficients **(2,120,480,286,408,160)**. In particular T=3 is a strict valley. The unconditioned histogram in this example is unimodal. The bridge belongs to no internal circuit; conditioning on exactly one circle allows the closed circle to lie in either of two differently colored blocks.

**Unicyclic boundary.** In a connected unicyclic interior, conditioning on h=1 does preserve the Poisson-binomial law. Its unique undirected cycle must be exactly the one closed circuit: every other internal edge is a bridge and cannot occur in a closed trail with distinct edges. Thus the two incident cycle stubs at every cycle vertex must be paired together. Conditioning fixes these pairs and leaves independent uniform pairings on all other incident stubs. Deleting the cycle edges gives a forest, to which the two-color forest theorem applies. The same reasoning covers a single internal loop or a two-edge cycle. Therefore the connected rank-two example uses the smallest possible cycle rank for failure on the h=1 slice.

[Reproducible tests](cyclic_witness.py) compare two independent integer computations: one traces all paths and circuits in all 3^8 and 3^12 labelled settings, and one contracts partial matchings, forgetting completed terminal paths except for their colors. The check compares the entire bivariate table. [Full outputs](cyclic-witness-output.txt). These calculations settle the h=1 hypothesis. They leave the universal unweighted and h=0 questions open.

For a bare cycle of length at most nine with two colored leaves at each vertex, we additionally enumerated every coloring having at least four leaves of each color, allowing either parity of the number of red leaves. After dihedral symmetry and global color exchange there were 1,013 coloring orbits. In every orbit, exact real-root isolation with multiplicity verified all roots real for each of the ordinary, 2^h, h=0, and h=1 polynomials. [Enumeration](simple_cycle_check.py) · [Counts by length](simple-cycle-output.txt).
