# Actual forest closures for the explicit two six-cycle matchings

The original graph has cycles L_i and R_i (i modulo six) and bridge L_0 R_0. On its 22 free ports let D1 use L_i R_i and L_i R_(i+3) except for the already installed bridge L_0 R_0. In D0 the two free ports at every vertex except L_0,R_0 are paired to each other, and the two remaining ports at L_0,R_0 are paired. Number both ends of each D1 edge consecutively, left first, in increasing i, taking j=i before j=i+3 and omitting the bridge. Then the alternating cycles of D0 union D1 are

    0,13,12,10,11,1
    2,4,5,15,14,16,17,3
    6,8,9,19,18,20,21,7

Hence the two closures have distance eight. An actual minimal supporting forest has eight quartic routing vertices and gives each prescribed matching mass 1/6561. For example take the following three components. Each bracket is a vertex. A negative label denotes the internal edge joining its two occurrences within a component.

    [-1,0,1,11] [-1,10,12,13]
    [-2,-1,2,3] [-2,4,5,15] [-1,14,16,17]
    [-2,-1,6,7] [-2,8,9,19] [-1,18,20,21]

The **full graph** polynomial for this example has coefficients, starting at one circuit,

    606368256, 1157577728, 985460608, 505129728, 176728832,
    45188480, 8807168, 1344384, 162704, 15392, 1072, 48, 1.

Its unique mode is two. Its sum is 3^20, accounting for all interior and exterior settings.

**Exhaustive over all three-component supports.** Consider all exterior forests that can route D0 and D1, with the three alternating cycles in separate tree components (discard isolated components without ports and suppress degree two). For each tree edge, some pair in each matching must cross its cut, exactly once each. Thus in the alternating cyclic order, the port set on one side is a single cyclic interval of odd size: exactly two cycle edges cross, one of each color. Conversely any odd interval has that property. A vertex of degree 2d>=6 has 2d incident branches with disjoint odd intervals in cyclic order. Resolve it by separating three consecutive branches at a new quartic vertex. Their union is an odd interval, so both matchings still route. Repeating reduces to quartic trees. Every such tree with at least two routing vertices has an end routing vertex adjacent to three ports, which form a consecutive triple. Thus recursively shrinking every possible consecutive triple exhausts the quartic cases, and contracting arbitrary internal edge subsets of those trees exhausts all allowed even-degree trees. Negative interior labels are canonicalized before deduplication.

There are 3,12,12 quartic choices on the three cycles, giving 432 labeled minimal forest closures. Equality in the general bound Q>=3^8 forces every branching vertex to be quartic and the sum of local capacities to equal eight. The tree degree sum then forces exactly 11-8=3 components. Each alternating cycle must lie in a single component since every pair is routed. This proves that these 432 are **all** minimal-support forests, up to degree-two vertices. Each had strictly unique mode two. There are 120 distinct circuit polynomials.

Allowing contractions gives 4,21,21 choices, i.e. **1,764 three-component forests** with 470 distinct whole-graph polynomials. All 1,764 have a unique mode at two and are unimodal. The 432 minimal examples are already included. At indices 2,3,4 the largest bilateral valley margin min(q2,q4)-q3 was -467306752. It was attained at (1127796736,1000600064,533293312).

**Some forests joining different alternating cycles.** Starting from the explicit representative, identify two branching vertices in different components, a branch vertex with a subdivision of another component's internal edge, or two such subdivision points. Also identify three such sites in three components when at most one site is a branching vertex. These are actual forests; both D0 and D1 still route using the prior local pairings at the joined vertex. The 79 tested closures gave 41 distinct circuit polynomials. All were unimodal with mode two. This sample does not exhaust connected or two-component forest supports.

**Exact computation.** The frontier program processes the full graph vertex by vertex. Past edges induce a matching on the open half-edges. Each local pairing either joins two open paths or closes a circuit, in which case its term is multiplied by x. Equal frontier matchings are merged. Counts are packed using more bits per coefficient than needed to hold the total number of local settings, and the final sum is checked against the product of all local double factorials. Each forest cut is separately checked for exact one-pair crossing by each specified matching. The minimum-support proof is in [the forest mixture result](tree-law-forest-mixtures.md).

Run [the exact calculator](tree-law-actual.py) with `--all-minimal`, `--coarse`, or `--junctions`. The recorded outputs are [minimal](tree-law-actual-minimal.txt), [all three-component supports](tree-law-actual-coarse.txt), and [vertex identifications](tree-law-actual-junctions.txt).
