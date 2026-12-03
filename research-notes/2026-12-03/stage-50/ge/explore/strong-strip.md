# Strong, nonperiodic three-strand strips lose the endpoint correlation

**Theorem.** Put any sequence of four-port switches on pairs chosen from three strands. Write the local weights as (i,s,e) for the identity, strand exchange, and cap. Normalize i+s=1 at each gate, which does not change the normalized global signature. Suppose each gate's normalized triple belongs to the projective region S of Ge–Štefankovič. Suppose that, for fixed constants independent of strip length,

1. i,s,e >= delta > 0 and e <= K;
2. every B consecutive gates use at least two distinct pairs of strands.

Close the third strand only at the end, retaining only routings with two open paths and no detached circuit. For the resulting normalized four-terminal signature v_n, there exist constants C<infinity and 0<q<1, depending only on delta,K,B, such that for all sufficiently large n,

    dist_1(v_n,S) <= C q^n.

The order of pairs and all weights can vary adversarially with position and n. In particular no such sequence has a limit point strictly outside S. This theorem does not settle whether some finite strip lies just outside S. It excludes a fixed-distance asymptotic violation. It applies directly to ordinary uniform quartic switches and bounded positive, exactly realizable macro switches. It uses no weak-coupling approximation.

## A one-through diagram is a two-glue state

Of the fifteen three-strand Brauer diagrams, six are permutations, and nine have just one through strand. Denote the latter by H_uv, where u is the top through label and v the bottom through label. Identify a fixed-top row of coefficients with a column vector x over its possible bottom labels. A gate on labels a,b with spectator r gives the following linear map R on that column:

    x'_a = i x_a + s x_b
    x'_b = s x_a + i x_b
    x'_r = (i+s)x_r + e(x_a+x_b).

The cap transition kills the input through r because that choice makes a detached circle. Otherwise it changes the bottom through label to r. A permutation diagram remains a permutation precisely on i or s, so its total surviving permutation mass after any number of gates equals its initial mass after our normalization. A one-through diagram can never return to being a permutation. The same formulas apply from the other end in reverse order because individual gates are invariant under vertical reflection. [All 81 single-diagram transition checks](strong_strip.py) · [Output](strong-strip-output.txt)

The formula for R is exactly a two-glue on the triples (x_r,x_a,x_b) and (e,s,i), up to swapping the last two output labels. Consequently R takes projective S into S, by Theorem 7. This remains true starting from coordinate vectors, which are in the closed region S; with positive gate weights the normalization is defined. [Original two-glue formula and closure theorem](https://arxiv.org/pdf/1009.5019#page=11)

## Uniform block estimates

Take blocks of L=2B gates. The two successive B-gate intervals each contain two distinct strand pairs; their undirected edge sets are both connected on the three labels. Starting at a label, swaps and stays can reach at least two labels in the first interval. In the second interval a swap can reach the remaining label (stay on an appropriate already reachable label until its needed edge). All diagonals and allowed exchange entries are at least min(delta,1). Hence every entry of each block's one-through matrix R lies between some d>0 and D<infinity, uniformly over the allowed gates. Bounded length and bounded e give the upper bound.

Every gate has column sums >=1. For an initial coordinate vector, in the first B gates some switched pair contains its initial label. Following diagonal steps until that gate and taking its cap contribution increases total mass by at least min(delta,1)^B. Thus every block has minimum column sum at least lambda=1+min(delta,1)^B>1. The mass of newly created one-through diagrams in a block starting from a permutation lies between constants h>0 and H<infinity. For the lower bound choose the cap at the first gate, then the identity at all others; the first cap on a permutation creates one through strand without a circle. All statements remain uniform for block lengths between L and 2L, so a bounded remainder can be absorbed into one end block. Both directions of a strip satisfy the block bounds.

For a suffix of N blocks write Q=R_N ... R_1, 1=(1,1,1)^T, and T=|Q 1|_1. The total raw diagram mass obtained from **one permutation** entering that suffix is at most C_0 T uniformly in N and in the entering permutation. To see this, the surviving permutation mass is 1. The first block j in which it becomes one-through creates bottom mass <=H, and hence its contribution at the end is at most H times the induced 1-norm of R_N ... R_(j+1). But y_j=R_j ... R_1 1 is coordinatewise >=3d lambda^(j-1) 1, since the previous total mass was >=3 lambda^(j-1). Thus that suffix norm is <=T/[3d lambda^(j-1)]. Sum the geometric series, absorbing the surviving permutation mass using T>=3. The same estimate also holds for an empty suffix.

At a cut after m>=2 blocks, the bottom-label mass already in one-through diagrams is coordinatewise at least d h lambda^(m-2). Indeed restrict to one-through diagrams made in the first block; intervening blocks multiply total mass by at least lambda, and the last positive block spreads it over all three labels. Their subsequent contribution to the complete raw diagram mass is therefore at least d h lambda^(m-2) T. The mass still in permutation diagrams at the cut is exactly 1, whose entire subsequent contribution is at most C_0 T by the preceding estimate. Thus the normalized full-diagram law puts total mass O(lambda^(-m)) on settings which did not yet become one-through by the cut. This comparison is before applying the final bypass closure.

## Conditional bottom labels forget the top label

Products of k block matrices take *all* nonzero nonnegative vectors projectively within O(theta^k) of one another for some theta<1. Here is a direct estimate. Normalize two initial vectors to sum one. After the first block each coordinate ratio is in [d/D,D/d]. For later blocks each new coordinate ratio of Rx to Ry is a weighted average of the old ratios x_j/y_j. The weights for every output coordinate dominate (d/D) y_j/sum(y), a common subprobability vector. Therefore the oscillation of the ratios decreases by a factor at most 1-d/D each block. Their common lower bound remains positive; normalization then gives the same exponential estimate in 1-distance.

Cut halfway along the strip. Conditional on having become one-through by that cut, each active top-label row propagates through the same remaining sequence R. Each nonempty row after normalization is consequently exponentially close to q_n, obtained by starting that suffix on one fixed coordinate vector and normalizing at the end. By two-glue closure q_n belongs to S. Omitting the exceptional mass estimated above shows that the normalized joint distribution of (top label,bottom label) in the one-through sector is exponentially close to its top marginal times q_n. The permutation sector itself has exponentially small mass. Reading the strip from the bottom proves the symmetric statement with p_n in S and the bottom marginal. Taking marginals and applying the triangle inequality proves that the entire normalized diagram law is exponentially close to the one-through outer product p_n q_n^T. This conclusion does not assume that either marginal has a limit.

## Closing the bypass

Closing strand 2 on the product law p q^T gives the three unnormalized weights

    cap      = p_2(q_0+q_1) + q_2(p_0+p_1)
    straight = p_0 q_0 + p_1 q_1
    crossed  = p_0 q_1 + p_1 q_0.

Only H_22 is killed. This is again exactly a two-glue, so its normalized signature lies in S. The final positive block ensures all coordinates of each of p_n,q_n are at least d/(3D); hence the survival mass 1-p_2 q_2 is uniformly bounded away from zero. The closure before normalization is a substochastic map, and normalizing at this survival mass multiplies 1-distance by at most a fixed factor for all sufficiently long strips. Combining the two midpoint errors and converting block count to gate count gives the theorem.

For a positive periodic word using at least two distinct pairs, one may equivalently take positive Perron eigenvectors of the forward and reversed one-through block operators (or a positive power). Along whole periods p_n and q_n tend to these directions, and their bypass two-glue gives the limiting signature. The nonperiodic proof covers changing strengths and orders, without a shared eigenvector. A search for an asymptotic nonzero gap using this particular three-strand architecture must lose uniform positivity or uniform mixing of strand pairs; additional strands are outside this result.

## Strict finite-length conclusion for ordinary switches

**Corollary.** Assume in addition that the gate triples stay in a fixed compact subset of the relative interior of S in the probability simplex. Then there is a uniform N, depending only on the original bounds and that compact subset, such that **every allowed strip of length at least N is strictly inside S**. In particular this applies to *all nonperiodic orders of ordinary unweighted switches* under the stated B-window mixing condition. No value of N is computed here.

To prove strictness, consider a two-glue map on a positive input p in S and a gate g in the relative interior of S. Normalize i+s=1 and put u=(p_a+p_b)/2>0, v=(p_a-p_b)/2. Before normalization the output in the order a,b,r is

    (u+(i-s)v, u-(i-s)v, p_r+2eu).

If v is nonzero, varying i-s and e in a small open neighborhood in g's parameter plane varies the normalized output in an open set of the simplex: the sum of the first two unnormalized entries is the fixed positive number 2u, and their difference and the third entry are independent affine coordinates. By two-glue closure this open set is contained in S, proving that the output is interior. If v=0, the output is proportional to (1,1,y), with y varying in an open interval by varying e. For y>=1 all positive points of this ray are strictly inside S because the two smaller coordinates agree and f(b)<b for b>0. For 0<y<1 membership is equivalent to 1/(1+y)<=atanh(y). Its left side decreases strictly and its right side increases strictly. Hence the boundary value cannot have an open interval on this ray contained in S. The output is again strictly inside. This proves strictness for a positive input p and an interior gate g, including the singular case of the projective map.

Apply this first to the last gate in the construction of q_n. Its incoming normalized vector belongs to a compact positive subset of S: the preceding full positive block gives a coordinate lower bound, and the bounded number of subsequent gates with diagonals bounded below preserves a uniform positive bound after normalization. The last gate is in a compact interior subset by assumption. Continuity, compactness and the strictness lemma imply that q_n ranges over a compact interior subset of S. Apply the lemma a second time to the bypass two-glue of p_n and q_n, taking q_n as the interior gate. The resulting ideal signatures are a uniform positive distance from the complement of S in the simplex. The exponential approximation then transfers strict membership to all sufficiently long actual strips. The argument only needs the terminal gate used to form q_n to obey the uniform interior condition; the stated all-gate assumption is convenient.

Boundary gates cannot simply be declared strict: from the exponential weak-layer boundary family, aligned serial two-glues can remain on the same boundary arc. The main distance theorem covers such gates without using a uniform interior assumption. Neither theorem makes a claim for switches with unbounded strength ratios or arbitrarily long intervals using a single pair.
