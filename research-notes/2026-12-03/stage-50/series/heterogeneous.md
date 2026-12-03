# Unequal bundles, unequal paths, periodic grids and cut vertices

Let a plane cycle consist of m parallel edge bundles of sizes b_i, and put N=sum b_i. Its plane dual consists of m internally disjoint paths of lengths b_i between two vertices. Complementing the selected edge subset in the dual preserves the diagonal Tutte exponent, so one calculation covers both. If q_b=((1+x)^b-1)/x then the shifted directed-medial polynomial is

$$P(x)=x\prod_iq_{b_i}+x^{-1}\left(\prod_i(q_{b_i}+x)-\prod_iq_{b_i}\right).$$

A nonempty bundle with k selected edges contributes k-1 to the exponent before the final correction. An empty bundle contributes 1. The correction is +1 when all bundles are nonempty and -1 otherwise, by the cycle rank formula. This proves the expression for arbitrary positive sizes.

## Gaussian bulk at arbitrary bundle sizes

For any sequence of these networks with N tending to infinity and a uniformly chosen smoothing, the shifted circuit count, centered by its mean and divided by its standard deviation, converges in distribution to a standard normal law. This excludes two asymptotically separated bulk concentrations on the standard-deviation scale in this class. It leaves open local decreases followed by increases.

Indeed, let independent K_i have the Binomial(b_i,1/2) laws and let Y_i=K_i-1+2 indicator(K_i=0). The shifted circuit count differs from their sum by at most one. With p=2^(-b), direct calculation gives Var(Y)=b/4-2bp+4p(1-p), at least b/8 (directly for b<=3 and by 2p<=1/8 otherwise). Consequently the standard deviation of the sum is at least sqrt(N/8). For bundles larger than N^(1/4), replace Y_i by K_i-1. The difference over all replacements has L2 norm at most 2N times 2^(-N^(1/4)/2), by the triangle inequality. Split each replacement binomial into independent Bernoulli summands and a constant. Every remaining centered summand has absolute value at most N^(1/4)+2. The total variance differs by a negligible relative amount, so this independent triangular array satisfies Lindeberg's condition. The central limit theorem and the bounded final correction prove the assertion. The same argument applies to a fixed number of blocks joined at plane cut vertices because their shifted degrees add independently.

## Exact finite checks

Run python stage-50/series/heterogeneous.py. The seeded output is

```
{'heterogeneous': (12861, 64), 'large': (4844, 245), 'blocks': (4280, 250), 'contracted_bridges': (4280, 250), 'periodic': (120, 90)}
```

Entries give sequence count and largest number of switches. All sequences passed an exact unimodality check. The first group covers every size multiset with 2 through 8 bundles of sizes 1 through 8. The larger sampled bundles have sizes up to 32. Plane blocks joined at a vertex multiply their shifted polynomials. Seven attached bridges supply a factor (1+x)^7. Contracting the bridges gives an actual graph carrying the quotient; the code checked each quotient and matched it to the directly constructed product. These quotient checks duplicate the 4,280 block products. Dividing arbitrary binomial factors without a graph operation does not establish graph realizability.

The periodic search includes east/north directed toroidal grids with width 2 through 5 and height 2,3,5,8,12,18, together with modified directed networks. Each horizontal row is a directed cycle crossing selected longitudinal wires. Closing the wires with a permutation creates an Eulerian digraph; arbitrary reordering need not preserve the torus embedding. If no switch exchanges at a row, it closes one horizontal circuit. Otherwise its selected wire positions undergo a cyclic permutation. The transfer calculation sums over these settings and then counts the closing permutation cycles. Through 12 switches the program independently enumerated and traced every transition system in each tested periodic graph. The largest periodic graph has 90 switches. These finite tests and the bulk limit leave ABS Conjecture 58 unresolved.
