# Inverse Z for arbitrary three-path theta graphs

Let the three internally disjoint paths joining the two junctions have positive lengths l1,l2,l3. Put N=sum l and r=N-2. The following reduction computes Y with binomial convolutions, irrespective of the number of labelled flats. In the subfamily (1,2,m) it proves strict ordinary log-concavity in every rank r=m+1. For m>=3 the graph contains a triangle of size below its rank, so these examples are outside sparse paving.

Write A_l=sum_{d>=1} d binom(l,d)t^d and B_l=sum_{d>=1}(d-1)binom(l,d)t^d. Let C_h be the inverse KL polynomial of a circuit of length h. Its coefficients for 0<=j<(h-1)/2 are (h-1-2j)binom(h,j)/(j+1). Indeed the proper-flat sum for the circuit is B_h/t, and subtracting opposite coefficients gives C_h by palindromicity. All other coefficients of C_h vanish.

The coefficient of Y at k is the coefficient at max(k,r-k) of the polynomial

    S=t^(-2)(product A_i - product B_i + sum_{i<j} B_i B_j)
      + t^(-1) sum_i B_i C_(N-l_i),

where the subscripts in products index path lengths. This uses the positive proper-flat sum defining inverse Z and the fact that the omitted full-flat summand Q has degree strictly less than r/2. [Gao–Ruan–Xie, Section 2](https://arxiv.org/abs/2507.01332)

**Flat classification.** Let d_i be the number of edges missing on path i. If no whole path is present, every such choice is a forest flat, counted by the product of the three binomials. Its contraction is the theta graph of lengths d_i and its corank is sum d_i minus two. The absolute Möbius invariant of this contraction is product d_i minus product(d_i-1). To see this, divide its chromatic polynomial by the color count x and distinguish equal or different colors at the junctions. For each path the numbers with endpoints fixed are ((x-1)^d+(x-1)(-1)^d)/x and ((x-1)^d-(-1)^d)/x respectively. Evaluate their products at x=0 with respective multipliers 1 and x-1.

If at least one path is full, each other unfinished path must miss at least two edges to give a flat. The contraction is a direct sum of circuits of those missing lengths, with Möbius magnitude product(d_i-1). For exactly one full path the restriction is again Boolean and the corank is sum d_i minus two. For exactly two full paths the restriction is their circuit plus coloops, and the corank is d_i-1 on the remaining path. These three cases give the displayed S.

## All lengths in the subfamily (1,2,m)

Here S=2mt(1+t)^m+(1+2/t)B_m+tC_(m+1). For k in the upper half, divide its kth coefficient by binom(r,k). The result is

    H(k,r) = (k²-k(r+1))/r + 2r+1 - 2(r+1)/(k+1),

plus 1/(k+1) only when 2k=r. This follows by inserting the displayed B and circuit coefficients. The upper coefficients are positive from the displayed sum for S. By symmetry it suffices to check upper interior inequalities and the comparison between the upper-middle term and its right neighbor. For the ordinary interior, clearing ratios of neighboring binomials gives

    (k+1)(r-k+1)H(k,r)^2 - k(r-k)H(k-1,r)H(k+1,r).

The even-r middle correction is added to H(k-1,r) if 2(k-1)=r. At the upper middle compare (k+1)H(k,r) with (r-k)H(k+1,r), adding the middle correction for even r. The [exact symbolic certificate](theta_short_proof.py) substitutes nonnegative slack variables into all four inequalities, expands rational functions and checks positivity of every nonzero numerator and denominator coefficient as well as the constant terms. For the generic upper interior the substitution is k=u+v+2,r=u+2v+3, i.e. u=2k-r-1 and v=r-k-1. The even-neighbor, even-middle and odd-middle substitutions cover the three boundary cases. This proves strict log-concavity including the two equal middle terms in odd rank.

## Independent and finite checks

[Direct flat-lattice computation](theta_brute.py) independently enumerated all labelled flats, their Möbius intervals and restriction Q polynomials for the 16 unordered triples with N<=8. All rows agreed. The [binomial evaluator](theta.py) checked strict log-concavity and positivity for all 6,145 unordered triples with N<=60. At (3,4,5) it gives the first half 36,350,1521,3880,6503,7638, followed by its reflection. No violation was found. The finite check does not prove log-concavity for all unrestricted triples or for all matroids.
