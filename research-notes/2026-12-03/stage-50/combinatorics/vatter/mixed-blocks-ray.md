# Eventual unimodality under a common dilation

**Theorem.** For every fixed composition b=(b_1,…,b_n) of positive integers, there is a threshold T(b) such that the principal ideal of (t b_1,…,t b_n) is rank-unimodal for every integer t≥T(b). This prevents arbitrarily large common dilation of a fixed heterogeneous pattern from giving counterexamples.

Up to length three every host is monotone or has at most one descent, so the published theorem suffices. When 2 max b_i≥B=∑b_i the dominant-peak theorem proves the result for every t. Assume henceforth n≥4 and 2 max b_i<B. By the greedy-box bound and hereditary-pattern increase, it suffices to show that the first differences are nonincreasing on the central rank window from ceil(tB/2) to floor((tB+n)/2). Its length is bounded independently of t. [Zhang–Zhang, Theorem 1.1 and Lemma 2.2](https://arxiv.org/html/2611.28619v2) · [Greedy-box window](mixed-blocks-window.md) · [Dominant-peak proof](structural.md)

**Orders of magnitude.** Let f_t(k) be the total rank count and Δ the backward difference. The full-length stratum contributes the single box ∏_{i=1}^n(z+⋯+z^{t b_i}). All shorter strata split into finitely many greedy boxes independently of t, by the same earliest-embedding construction: each coordinate ranges from tL+1 to tU for fixed L<U. For a box of dimension l≥3, the coefficients of its second difference are O_b(t^{l−3}) everywhere. Indeed, multiplying its generating function by (1−z)^2 leaves a finite alternating sum of terms z^{l+tc}/(1−z)^{l−2} with c an integer depending only on the box and the subset. Each binomial coefficient is O_b(t^{l−3}) on the support of the complete word. For l≤2 the expanded second difference has finitely many terms with bounded coefficients. Thus on the central window all shorter strata together contribute O_b(t^{n−4}) to Δ²f_t.

Let h be the convolution of the indicator functions of [0,b_i]. For the full-dimensional box the coefficient of the second difference is

    ∑_J (−1)^|J| binom(k−t∑_{j∈J}b_j−3, n−3),

where the binomial vanishes below its support. The leading scaled term is t^{n−3}h''(k/t), with error O_b(t^{n−4}). Indeed h'' is the alternating sum of (x−∑_{j∈J}b_j)_+^{n−3}/(n−3)!, as follows by integrating translated powers when successively convolving intervals. The binomial-to-power error is uniform including at knots, since a cutoff can differ from its continuous approximation only for bounded arguments. Since n≥4, h'' is continuous.

**Strict curvature.** Center all intervals about zero and let a≥d denote the two longest lengths. Write g for the centered density of the remaining intervals. Taking two derivatives of the corresponding sliding integrals gives

    h''(B/2) = 2(g((a+d)/2)−g((a−d)/2)) < 0.

Here are details of strictness including unequal widths. A centered convolution of interval indicators with total width s and largest width b is positive in the interior of its support. It is constant up to radius max(0,2b−s)/2 and strictly decreases thereafter up to the boundary. To see this, remove the longest interval b. On the positive side the derivative of the resulting sliding integral is the remaining density at x+b/2 minus that at |x−b/2|. The remaining plateau radius is at most b/2. For x strictly inside the support above the claimed plateau radius, the smaller argument is strictly within the remaining support, and the larger one lies past its plateau. This gives a strict decrease by induction. For x below the claimed radius the whole remaining support is inside the window. Start with a single interval (constant up to its boundary); endpoint choices for its indicator do not affect the integral. In the displayed formula strict balance gives (a−d)/2 < (B−a−d)/2, so the smaller argument is strictly inside the support. The larger exceeds the remaining plateau radius, which is at most d/2. The density g is continuous because it has at least two interval factors. These facts prove the strict inequality.

On the bounded central rank window k/t→B/2 uniformly. There h''(k/t) is bounded above by a negative constant for large t, while the combined error is O_b(t^{n−4}). Thus Δ²f_t<0 throughout the only window where a valley could occur. This proves eventual unimodality. An independent exact procedure can decide *every* positive scale on any one specified profile. [All-dilation certificates](mixed-blocks-window.md)

The asymptotic proof does not give a numerical T(b) uniform over hosts. No first-publication claim is made.
