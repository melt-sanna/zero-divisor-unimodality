# Rank-slab audit, sharpened constants and a four-gate exact result

Assume each slab separates the two end networks (no edge bypassing a cut). The topological ends may have arbitrary size. Write A for same-side terminal pairing, B,C for the two across-side pairings and T=B+C. The proposed first-good-slab involution and first-left-pairing count both hold. If T=0, any nonzero signature is pure A. In the following estimates take T>0.

**Counting the available completions.** Fix everything outside one slab in a through setting. On either side there are two distinguishable terminal-to-wire paths and m=(k-2)/2 ordinary paired wires. Any detached circuit would have invalidated the starting through setting. To finish the cap region of a rank-two slab, distribute the m existing pairs into an ordered list on each of the two terminal paths, choosing the orientation independently within each pair. Concatenating the two lists gives a permutation of the m pairs and a split into two lists, so there are (m+1)! 2^m choices on each side. These choices, and one of the two inter-side bijections, give distinct valid rank-two slab diagrams. A rank-zero completion on one side is a single path between its two terminals passing through all m pairs, with m! 2^m possibilities. Therefore the guaranteed numbers of compatible diagrams are

    g2 = 2 [(m+1)! 2^m]^2,      g0 = [m! 2^m]^2.

One designated setting per diagram gives a balanced subset of the through fiber. In fact, if rank-two diagram d has multiplicity n_d and its inter-side-swap has multiplicity n_d', one may retain min(n_d,n_d') settings on each and biject them arbitrarily. This designation is made inside each slab before considering the exterior. It is an involution when applied to the earliest designated slab of a through setting: the same slab remains designated, the two sides keep their incident cap pairs and the opposite through outcome remains valid. The conditional probability bound applies after excluding good settings at other slabs, because those restrictions are fixed when conditioning on every setting outside this slab. No independence of the valid slabs is assumed.

For the A lower bound, every compatible rank-zero completion joins the left terminals inside this slab; at its entrance those terminals were still separate since the exterior permitted a through completion. This first slab is unique, hence the A contributions for different slab choices are disjoint. For a slab of at most L ordinary switches the per-fiber balanced fraction is at least g2/(3^L-g0) and the per-fiber rank-zero/through ratio at least g0/(3^L-g0), since the designated rank-zero settings cannot be through. One may use the minimum of the actual ratios among fibers instead. With respective constants epsilon,delta this yields

    |B-C| / T <= (1-epsilon)^t,     A/T >= t delta.

If the combined nonempty graph has N quartic vertices the shared-vertex bound gives A/min(B,C)<=N once both crossed types are positive. Indeed two different positive terminal matchings force all four terminals in a common component; a nonempty routable graph cannot have an additional nontrivial component without terminals. The hypotheses t delta>=1 and (1-epsilon)^t<=1/(2N+1) suffice for A to be largest and A |B-C|<=min(B,C)^2. The original sorted nonlinear bound follows.

**An ordinary four-wire example.** Seven gates on the strand pairs

    01,12,23,01,12,23,01

give all 105 boundary matchings, including the 72 rank-two and 9 rank-zero matchings. Across the 36 separated outside cap pairs, the exact minimum balanced-through fraction is 1/2 and the exact minimum rank-zero/through ratio is 1/8. The pointwise rank-two designation used min(n_d,n_d') for each swap pair. Consequently t copies give the sufficient test t>=8 and 2^t>=2N+1. Direct exact transfer checked the two inequalities on all 36 fixed outside cap pairs at each t from 1 to 10. [Calculator](slab-four-audit.py) · [Actual output](slab-four-audit-output.txt)

## Four gates can remove the end-size dependence entirely

On four wires, the specific slab

    01,23,02,13

already forces **A>=B=C** for any end networks on opposite sides, with arbitrary nonnegative internal weights, provided the full signature is defined. No repeated slab, vertex bound, or even projective condition on the two end networks is needed. Relabeling the four wires and reversing the slab give equivalent versions.

Condition on both end settings. If a terminal pair has already joined, only A can complete. Otherwise each end has one pair of its four wires joined together; the other two wires lead to the two original terminals on that side. Swapping the terminal orders only exchanges B,C, so there are six outside cap choices on either side. Classify an end as 'same' if its two capped wires lie on the same adjacent gate, namely 01 or 23 on the left and 02 or 13 on the right. The exact four-site counts are

| Left | Right | A | B | C |
|---|---|---:|---:|---:|
| same | same | 16 | 8 | 8 |
| same | distinct | 20 | 12 | 12 |
| distinct | same | 20 | 12 | 12 |
| distinct | distinct | 22 | 22 | 22 |

The checker verifies all 36 pairings, without relying on reflection to identify them. Each gate is summed over its three ordinary transitions and a closed internal circuit is immediately discarded. Nonnegative mixing yields the assertion. In signed-transfer terms the first two disjoint gates symmetrize each pair of left strands. The surviving signed two-through subspace is one-dimensional: the two through labels must be in different pairs and summing freely over each pair leaves one signed orbit. Simultaneously swapping 0 with 2 and 1 with 3 reverses the sign of this vector by exchanging its two pairs of through-label choices. The second gate layer is invariant under that permutation on its input, hence kills the signed contribution exactly. The numerical rank-zero comparison in the table also prevents an excessive equal-largest crossed pair.

## What fails for general size-free smoothing arguments

There can be no upper bound on A/T depending solely on the intervening slabs, even when requiring B!=C. Given any ordinary strip completion W=(a,b,c) with b!=c (the seven-gate example has such completions), attach a four-port end macro in series. Use two doubled chains with triples (k,1,1), gluing in a small channel so that the resulting dominant end type is the desired serial cap. The elementary two-glue formula gives E_k=(k²+1,2k+2,2k), after a permissible labeling and common scale. In the serial coordinates x=A/(B+C), y=(B-C)/(B+C), glue gives x'=x_E+x_W, |y'|=|y_E y_W|. Therefore x' grows like k/4 while the crossed counts remain different. This refutes a uniform bound on A/T itself and does not refute the nonlinear bound.

There is also a precise barrier to proving that one fixed imperfect slab word works with all ordinary ends regardless of their size. If that word has even one elementary completion W with y_W!=0, one can attach an *arbitrary* ordinary four-port gadget E serially at that end. Membership of E glued to W in S implies the necessary reciprocal triangle inequality 4x'|y'|<=1-y'^2. Consequently it would prove the nontrivial graph-independent bound x_E |y_E|<=1/(4|y_W|) for every E. The exact four-gate construction above avoids that unresolved implication by annihilating y_W for every fixed through exterior.
