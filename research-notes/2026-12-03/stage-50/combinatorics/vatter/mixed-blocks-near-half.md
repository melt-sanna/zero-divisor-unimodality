# The two large parts at the half-weight boundary

**Theorem.** Write w=A L B M C with M≥L≥max(A,B,C), after reversing the word if necessary. Put h=wt(A)+wt(B)+wt(C), N=L+M+h and n=length(w). If

    ceil(N/2) ≥ h+2,       floor((N+n)/2) < L+M+2,

then F_w is unimodal. The condition is satisfied along every sequence with fixed n and exactly two macroscopic parts tending to one half of the total each. In particular no such sequence can be a sequence of counterexamples.

**Proof.** Below A,B,C denote the three rank polynomials; P=ABC, D=AB(1−C), E=C(A+B−AB), S_j=z+⋯+z^j. Applying the exact maximum decomposition first at L and then at M yields

    F_w = G + S_L D + S_M E + S_L S_M P,
    G = C + (1−C)(A+B−AB).

All of G,D,E,P have degree at most h. Using (1−z)S_j=z−z^{j+1}, at every rank k with h+2<k<L+M+2 the unshifted terms and the final double shift in (1−z)^2 F_w vanish. Thus

    Δ²f_k = −[z^k] ( z^{L+1} AB T(C) + z^{M+1} C Q(A,B) ),
    T(C) = 1−z+(2z−1)C,
    Q(A,B) = (1−z)(A+B)+(2z−1)AB.

Both T and Q are nonnegative coefficientwise. For T, when C is a nonempty host its coefficients at zero and one vanish; at k≥2 they are 2 c_{k−1}−c_k≥0 by lowering the last part by one (deleting a last one), with at most two preimages. For an empty host T(1)=z. Alternatively T counts possible next-letter thresholds. For Q, take an auxiliary peak m≥max(A,B) arbitrarily large. The identity for (1−z)F_{A m B} gives Q−z^{m+1}AB. Through rank m its differences are nonnegative: for an old word entirely in A append 1; otherwise take its longest prefix fitting in A and increase the next letter by one, which fits at m for input weight <m. The increased next letter is at least two, and a word obtained by appending one either remains wholly in A or has first failing letter one. These cases give an injection including empty arms. Taking m arbitrarily large proves Q≥0 at all ranks. Hence Δ²f_k≤0 on the displayed rank interval.

The published first-half bound gives increase through ceil(N/2), and the greedy-box bound gives decrease from floor((N+n)/2). All potentially uncertain first differences have k between these endpoints, strictly above the first. The two numerical hypotheses make every relevant second difference fall inside the preceding interval. Thus the unknown first differences weakly decrease and cannot change sign from negative to positive. For two normalized half-size parts one has h=o(N), n fixed, hence both numerical hypotheses eventually hold. [Maximum decomposition and lower half](https://arxiv.org/html/2611.28619v2#S2) · [Universal upper half bound](mixed-blocks-window.md) · [Auxiliary nonnegativity](gadgets.md)

## Audit of the sharper finite cutoff

The root argument's stated cutoff is valid for n≥4:

    R=L+M ≥ h+n−3   implies unimodality.

Indeed only differences between two as-yet undecided adjacent first differences need checking. If j0=ceil((R+h)/2), those second differences start at j0+2, not j0+1. The hypothesis and n≥4 imply R≥h+1, so j0+2≥h+3, above every low term. At the upper endpoint,

    floor((R+h+n)/2) ≤ floor((2R+3)/2) = R+1,

strictly before the final positive block at R+2. This verifies both parities including equality in R=h+n−3. Reversing the word exchanges which outside arm is denoted A, so the displayed block decomposition earlier and the root's version are identical upon swapping the outside arm labels. The script checked all 9,989 qualifying hosts of weight at most 16, including 2,283 at equality, directly on the rank differences. [Exact checks](mixed-blocks-near-half.py)

## Audit of the compactness conclusion

With all strict interior and boundary cases as described below, **each fixed length has only finitely many counterexamples**, possibly zero. A sequence of increasingly heavy counterexamples with fixed n has a subsequence whose componentwise proportions converge, with fixed index order of the largest parts. At least one proportion is positive.

* If the largest proportion is greater than one half, the dominant-peak criterion applies eventually. If exactly two are positive and both equal one half, the explicit cutoff above applies eventually because h=o(N).
* If the largest equals one half and at least two further proportions are positive, use the root's C=(A−1)(B−1) expansion at a peak H. For k>1 its difference is A_{k−1}+B_{k−1}+2C_{k−1}−C_k−(AB)_{k−H−1}. In the possible central window the first two terms weakly decrease by the greedy-box bound. The last coefficient being subtracted weakly increases because k−H=o(N) and one arm has macroscopic weight; convolve that arm's increasing first half with the nonnegative other arm. Near total arm weight S, any contributing greedy box for C must retain all further macroscopic parts, including at least two. Their coordinate widths stay macroscopic since all skipped parts are microscopic. In reverse degree at indices S−k+O(1)=o(N), each such coordinate acts as an unbounded geometric series, with a possible nonnegative offset for each box. Thus e_s=C_{S−s} locally has nonnegative first and second differences (extend by zero for negative s). The expression 2e_{s+1}−e_s is nondecreasing in s. This proves that the full first difference weakly decreases on the window, including k>S boundary indices.
* If the largest proportion is strictly below one half there are m≥3 macroscopic parts. For clarity, a domination proof must control the microscopic factors relatively even when they grow at different rates. Set V equal to the product of all microscopic part sizes (empty product one). For an earliest-embedding box retaining all m macroscopic coordinates, their widths divided by N converge to the same positive vector of proportions, since all skipped parts are microscopic. Microscopic choices have total shift o(N). The second difference of the macroscopic box at every such shift is at most −c N^{m−3} per microscopic choice, uniformly, by the strictly negative centered curvature of the limiting interval convolution. When m=3 this follows directly from the alternating cutoff formula: throughout the central neighborhood all singles are below, and all pairs above, the normalized target one half, so the second difference is 1−3=−2. The full embedding alone has V microscopic choices. All other boxes retaining every macroscopic coordinate also have nonpositive second differences. A box with 3≤j<m retained macroscopic coordinates has second difference O(N^{j−3}V): differentiate two interval factors, sum over j−3 remaining macroscopic coordinates and determine the last one by the target weight. For j≤2 the bound is O(V) by applying differences to each available macroscopic factor before summing microscopic choices (for j=0 use the trivial four-term bound). This is negligible for m≥4. For m=3 and j≤2 these terms vanish exactly near the center: after the differences, each endpoint shift is, up to o(N), a subset sum of the three macroscopic weights. Even a skipped macroscopic weight giving a lower-coordinate bound belongs to its own disjoint greedy gap; no weight is counted twice. Strict triangle inequalities forbid any subset sum from tending to one half. The remaining microscopic widths are o(N) in total, so no such term reaches central ranks. There are at most 2^n greedy boxes, a fixed number. This establishes strict negativity in the central window after all error terms for large N.

For m≥4 the continuous negative-curvature argument uses the two largest interval lengths and the centered convolution of the rest, as in the dilation proof. The interval-knot binomial approximation is uniform also for the varying widths: normalized binomial powers evaluated on the finitely many subset sums converge to truncated powers of their limits, continuously because the exponent m−3≥1. This addresses interior ratio limits that are irrational and microscopic sizes that diverge slowly. [Curvature calculation](mixed-blocks-ray.md)

There is no remaining normalized case. Bounded total weight at a fixed length leaves finitely many integer hosts. This argument establishes no uniform numerical threshold in n and does not rule out an individual counterexample.
