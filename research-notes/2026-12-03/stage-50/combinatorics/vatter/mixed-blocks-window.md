# Only a bounded number of central ranks can contain a valley

**Universal bound.** For a composition w of weight N and length n, f_k weakly decreases from rank floor((N+n)/2) onward. Together with the published increase through ceil(N/2), this confines every negative-to-positive change to the differences

    ceil(N/2) < k ≤ floor((N+n)/2).

The number of such differences is at most floor(n/2), independent of the size of the parts.

**Proof.** Assign each word to its lexicographically earliest embedding i_1<⋯<i_l. Put i_0=0 and let m_j be the maximum host part between i_{j−1} and i_j, excluding the two endpoints (empty maximum zero). The words in this class are precisely the tuples with m_j+1≤u_j≤w_{i_j}, independently in each coordinate. Discard empty boxes. The rank polynomial of a box is a product of interval polynomials, symmetric and unimodal about half the sum of the two total endpoints. That sum is

    l + ∑_j w_{i_j} + ∑_j m_j ≤ l + N ≤ n + N,

because the gaps are disjoint and exclude the used positions. Every such box thus decreases weakly from floor((N+n)/2), including the case of a half-integral center (the two middle coefficients coincide). The empty word gives a separate singleton at zero. Sum the disjoint boxes. The first-half assertion uses the hereditary-pattern rank inequality. [Zhang–Zhang, Lemma 2.2](https://arxiv.org/html/2611.28619v2#S2)

## All-dilation decision algorithm for a given host

For a fixed base composition b of length n≥2 and weight B, there is a terminating exact procedure deciding the conjecture simultaneously for all positive dilations t b. It returns a finite counterexample or a finite polynomial certificate. This does not prove the conjecture for all b.

On either parity of t, the differences in the preceding window are at ranks k=tB/2+r, with fixed half-integer r of magnitude ≤n/2. A greedy box for length l has fixed lower weights L_j=m_j and upper weights U_j=b_{i_j}, giving integer intervals [tL_j+1,tU_j]. Its difference polynomial is

    z^{l+t∑L_j} ∏_j(1−z^{t(U_j−L_j)})/(1−z)^{l−1}.

For l≥2 each subset expansion term at k equals a sign times binom(k−tc−2,l−2), with c integral and the binomial zero below its support. If B/2=c then its argument is constant. Otherwise |B/2−c|≥1/2: for t≥4n+4 each cutoff has stabilized, so the coefficient on that parity is a polynomial of degree at most n−2 in t. The singleton length cases have only isolated endpoint terms and stabilize by the same inequality. The empty word contributes no difference at these ranks.

Compute exact central differences on the finite range below 4n+4. Starting at this threshold use n−1 consecutive samples on each parity to form all forward Newton coefficients. If all Newton coefficients of one polynomial have the same weak sign, it has that sign weakly at all subsequent integer arguments; the sign is strict after at most its degree many steps unless it is identically zero. Shifting the starting point further succeeds after finitely many trials because every nonzero derivative in finite-difference form eventually has the sign of the leading coefficient. Once all signs are certified, check the finite transition prefix and the eventual sign pattern for a negative followed by a positive. The code uses the exact earliest-letter recursion to obtain interpolation data independently of the degree proof.

All positive dilations of six heterogeneous profiles passed, including (2^9,3,1,2,1,4,2,2) and the alternating eleven-part profile (3,1,4,1,2,3,1,2,4,1,2). Their four other base words and the complete eventual signs are printed by the verifier. This is a finite exact certificate on infinite rays, separate from the asymptotic result for every ray. [Verifier](mixed-blocks-ray.py) · [All profiles at sufficiently large scales](mixed-blocks-ray.md)
