# Exact mixtures on three feedback vertices

The test graphs have three distinguished terminals. Each independent batch takes k wires from terminal a and k from b toward distinct terminals c and d. It either uses k separate two-in/two-out switches, each fed by one wire of each color, or one common vertex of in/out-degree 2k. Additional directed arcs run directly between terminals. Removing the three terminals eliminates every directed cycle. An explicit loop at each of the three certifies feedback vertex number exactly three, since the three loops are vertex-disjoint.

Before the exchange the k wires from a go to c, the others from b to d. For j colors sent the other way the separate switches have binom(k,j) settings. A pooled vertex has binom(k,j)^2(k!)^2 settings: choose j of each group to cross, then biject the two incoming groups designated for each destination to its k output arcs in k! ways. For a batch the total therefore equals 2^k or (2k)!, respectively. Independent batches multiply these multiplicities. For each exchange vector the code compresses all routed paths to a balanced 3-by-3 terminal multiplicity matrix. The interior has no circuits, so this compression preserves the number of circuits at every terminal transition setting.

The existing directed.py triangle formula evaluates the loopless terminal graph. Each of the L loops at a terminal of loopless outdegree d contributes the successive factors x+d through x+d+L-1. The weighted sum over exchange vectors gives the whole graph polynomial. All coefficients use exact integers. For each graph the sum is checked against the product of vertex-degree factorials. For 54 small networks a second computation expands every labelled arc and uses directed.py's independent direct enumeration over every local transition, comparing the entire circuit sequence.

The grid of parameters includes all six terminal routing permutations, exchange on all three color pairs, pool widths up to 13, configurations with and without completing each pair batch to a full permutation, and examples with singleton terminal loops or initial directed 3-cycles. Seed 580403 additionally gives 700 asymmetric two- through four-batch assignments with potentially different permutations, pool sizes and exchange rules. The count is for parameter instances; isomorphic networks can recur. Only the number with three explicit loops is certified to have feedback number exactly three. The script records the strongest tested log-concavity ratio and tests every internal coefficient against the maximum strictly to each side, including flat-bottomed valleys.

Run from the repository root with:

```
python stage-50/three-terminals/exchanges.py
```

See exchanges-output.txt for the exact totals and extremal coefficient triple.

The 874 instances all had log-concave coefficient sequences. Of these, 416 had a direct loop at every terminal. The largest attained circuit count was 78, and the largest graph had 42 vertices. The greatest adjacent product divided by the squared central coefficient was 0.9632599203761162, at index 35 for 13 independent identity-routing exchanges on each pair and no direct arcs. This extremal instance also has feedback number exactly three: assign each terminal its own distinct incident switch and take the directed two-edge circuit between them. The three chosen circuits are vertex-disjoint. It is additional to the 416 certified by direct loops. No actual valley or log-concavity failure was found; the search does not cover all three-feedback-vertex networks.
