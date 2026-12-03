# False-twin expansions: a finite valley search and a one-bundle obstruction

A circle diagram stays a circle diagram on replacing each chord by a noncrossing bundle: list its replicas in forward order at its first endpoint and reverse order at its second. Between distinct bundles the crossing relation is complete or empty. Let A be the base crossing adjacency over F2. If a subset uses s_i>0 clones at each base site in R, its induced adjacency is U A[R] U^T, where U duplicates rows by bundle. The columns of U are independent. Thus U is injective and its transpose is surjective. The rank is exactly rank A[R]. The nullity is consequently nullity A[R] + sum(s_i-1). The circuit polynomial, with the global x factor removed, is

$$P(x)=\sum_R x^{\nu(A[R])}\prod_{i\in R}\frac{(1+x)^{m_i}-1}{x}.$$

## Unboundedly cloning a single fixed chord eventually gives unimodality

Fix any circle graph and fix all multiplicities except one. For all sufficiently large values m of the remaining multiplicity, the circuit counts are unimodal. In fact this applies to an arbitrary fixed simple base graph under the same nullity counting rule.

Regard all other bundles as already expanded. Let F be the nullity polynomial over selections avoiding the distinguished vertex, and let H sum x to the nullity over selections using precisely one specific replica. The formula above gives

$$xP_m=(1+x)^m H + xF-H.$$

Both F and H have fixed nonnegative coefficients. If the distinguished vertex has a neighbor, then the selection consisting of it and that neighbor has nonsingular adjacency, so H has positive constant coefficient. Write L=xF-H. For each fixed k>=1, the coefficient of degree k on the right is a polynomial in m with leading term H(0)m^k/k!. Thus on the finitely many indices through degree deg L+2 the coefficients strictly increase eventually, starting with the zero constant coefficient. If the distinguished vertex is isolated, H=xF and L=0.

It remains to see that the binomial convolution G=(1+x)^m H increases, then decreases, including the transition region. Let d=deg H. Each translate of the binomial sequence is nondecreasing to the left of m/2 and nonincreasing to the right of m/2+d+1. For indices k in the intervening band enlarged by two on both sides, every translate indexed by j in [0,d] has strictly negative centered second difference for sufficiently large m. Indeed, its second difference divided by binom(m+2,k-j+1) has numerator (m-2(k-j))^2-m-2 and denominator (m+1)(m+2). The bounded-width band makes this numerator negative eventually. Addition with the nonnegative weights H_j preserves strict concavity in that band. Hence the first differences change sign at most once there. For large m the band lies above the fixed support of L. Together with the finite low-degree check this proves the assertion.

A related bulk barrier allows all multiplicities and the base graph to vary. If N is the total number of clones and the base adjacency rank is o(sqrt(N)), then the nullity of a uniform random clone subset differs from its Binomial(N,1/2) size by at most that rank. After centering by N/2 and scaling by sqrt(N)/2, the nullity converges in law to a standard normal. This latter statement gives no control over small local valleys.

## Reproduction

Run python stage-50/circles/clone_search.py. The exact valley objective at every interior index compares the coefficient to the maxima strictly left and strictly right, so it includes valleys with a flat bottom. Mutations of nonidentical bundle sizes retain a high-scoring parent, with random restarts and occasional downward moves. The base set includes full cliques, permutation chord diagrams and general double occurrence words. For five base diagrams an independent enumeration on explicitly expanded words verifies the complete output. The saved output gives the highest ratio and its entire coefficient sequence. A ratio above one would establish a counterexample.
