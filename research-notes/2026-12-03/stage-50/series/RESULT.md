# Directed medials of series-parallel plane networks

A complete state search through 12 edges found no violation of ABS Conjecture 58 in this class. A seeded search with products, self-products and high-curvature parents reached 160 edges. Together the larger run checked 184,754 networks or representative states, with repetitions allowed in the sampled part. All exact coefficient sequences were unimodal. Full graph coverage is claimed only through 12 edges within the two-terminal series-parallel class.

There is nevertheless an unbounded obstruction to a log-concavity proof. Take a plane cycle on n vertices and double each edge in parallel. Use its canonically directed medial as the Eulerian digraph. For a spanning edge subset A, the oriented smoothings follow the boundary of its plane ribbon neighbourhood. This neighbourhood has v-r(A) components, Euler characteristic v-|A| and genus zero. Hence its boundary has 2(v-r(A))-v+|A| components. Removing one global factor of x from the circuit polynomial leaves exponent r(E)+|A|-2r(A).

Let z count empty parallel pairs and d count doubly selected pairs. When z is positive the exponent equals z+d-1. When z is zero it equals d+1. A singly selected pair has two choices, so the shifted polynomial is

$$P_n(x)=\frac{(2+2x)^n-(2+x)^n}{x}+x(2+x)^n.$$

Its final three coefficients in increasing degree are

$$2^n-1+4\binom n2,\quad 2n,\quad 1.$$

Their adjacent-product to center-square ratio tends to infinity. At n=5 the triple is (71,10,1), still log-concave. At n=7 it is (211,14,1), already strictly non-log-concave. The directed medial is the graph to which the conclusion applies. The three decreasing coefficients give no valley.

## Independent recurrence audit

Retain separate packed polynomials C and D according as the terminals are connected or disconnected by the edge subset. Series composition identifies one vertex, so full and subset ranks add. The terminals are connected exactly when both pieces connect. Parallel composition identifies two vertices. Full rank falls by one relative to the sum. Subset rank falls by one exactly when both pieces connect. Thus CC terms acquire a factor x and every other term loses one x. The resulting terminals disconnect only for DD. This gives the series and parallel formulas implemented in search.py.

For every distinct state through seven edges, a separate routine parses its representative into a multigraph, enumerates every edge subset and computes rank and connectivity by union-find. Both state polynomials agree exactly. Higher-order enumeration glues every unordered pair of previously attained state sizes in both ways. Induction on the decomposition tree proves coverage. Equality of both state polynomials permits deduplication because the two operations use only these polynomials. Packing in base 2^w is exact when w exceeds the edge count, since all coefficients sum to 2^n. Each checked sum is independently asserted.

Reproduce from the project root with:

```
python stage-50/series/search.py
python stage-50/series/search.py --exhaustive 12 --max-edges 160 --trials 120000
```

The two output logs include exact triples, complete witness expressions and state counts. Search ranking uses floating point for parent selection only. All valley checks, reported record comparisons and coefficients are integer-exact. Neither the finite computation nor the infinite family resolves the full conjecture.
