# A long doubled path excludes a spread-nine valley

Suppose a connected quartic graph of spread nine contains a chain of five distinct vertices in which each consecutive pair is joined by two edges. Assume the exterior is nonempty and connected, and all four loose ends lead to exterior vertices. Then its undirected circuit histogram is unimodal. In particular this applies to the remaining four-edge-connected candidates: cutting off the five vertices exposes at most four edges, and each exterior component must receive at least four. Thus any spread-nine counterexample in the reduced range has no such chain. In the touch graph of any maximum partition, every subdivided kernel edge consequently has length at most four.

Write P for the circuit polynomial divided by x after replacing the chain by a single quartic vertex, and Q for the same normalization after capping the two ends separately at each side. Both graphs remain connected and branched. With y=1+x/2 the normalized original polynomial is
\[
16[P+(y+y^2+y^3+y^4)Q].
\]
Indeed the one-vertex operator is T=I+S+E and its fifth power is 16T+16(y+y^2+y^3+y^4)E by the parallel-chain identity from [the touch graph calculation](../touch/RESULT.md). At x=1 one extra quartic transition supplies exactly three choices, so P(1)=3Q(1). At any fixed exterior state the circuit counts of the three closures differ by at most one. Thus deg P <= deg Q+1. The displayed positive degree-nine identity implies deg Q <=5. The connected Martin expansion gives P=sum p_u y^u and Q=sum q_j y^j with nonnegative weights, 1<=u<=6 and 1<=j<=5.

At y=3/2 the two expansions have total masses in ratio three. Therefore the expression in square brackets is a nonnegative combination of the 30 rows
\[
L_{uj}=3(3/2)^{j-u} y^u +\sum_{t=j+1}^{j+4}y^t.
\]
Explicitly the multiplier of row (u,j) is q_j p_u (3/2)^u/P(1). Define D_i=[x^{i+1}]-[x^i] as a linear functional. The following exact extrema over u follow from D_i(y^t)=2^{-i-1} (binom(t,i+1)-2 binom(t,i)).

| j | min D0 | max D2 |
|---|---:|---:|
|1|3/2|-25/8|
|2|11/4|-33/8|
|3|29/8|-35/8|
|4|63/16|-27/8|
|5|109/32|-5/8|

The reduced coefficients increase strictly from index zero to one and decrease strictly from two to three. Every row y^t of degree at most nine is nonincreasing from index three onwards. Hence the only possible modes are indices one and two, including a tie. This is a structural exclusion, not a resolution of unrestricted span nine.
