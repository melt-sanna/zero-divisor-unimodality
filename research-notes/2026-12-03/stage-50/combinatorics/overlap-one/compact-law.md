# Compact normalization of the overlap-one counts

Set n=r+1, p=a+b, d=g+p, N=gn+p+1. Write H(r)=(a!b!)^n m(r)/[(an)!(bn)!]. The moment-root limit exists and equals

    R = d^d / (g^g a^a b^b) * [integral from 0 to 1 of x^(a/g)(1-x)^(b/g) dx]^g.

Use 0^0=1. Any representing positive measure has essential supremum exactly R, by the elementary limit of the increasing L^r norms. Thus H(r)/R^r is the precise Hausdorff candidate.

## Proof of the endpoint

By the [trunk integral](measure-log-structure.md), for r>=1,

    H(r) = a!b! (dn+1)! / [(an)!(bn)!N!] * E product over 1<=i<n of U[j_i]^a (1-U[j_i])^b,
    j_i = ig+a+1.

Here U[1]<...<U[N] are the uniform order statistics. Their selected spacings have exactly the Dirichlet parameters in the trunk formula.

Put f(x)=x^(a/g)(1-x)^(b/g), I=integral of f on [0,1]. Bound each U[j]^a above by the product of x^(a/g) over sample indices j,...,j+g-1. Bound each (1-U[j])^b above using indices j-g+1,...,j. The two unions are intervals, each missing exactly g+p+1 indices. Their intersection therefore misses at most C=2(g+p+1) indices. Dropping all unmatched factors gives an upper bound by the product of f over the intersection. In the unordered sample, sum over all subsets of its cardinality to bound its expectation by (N+1)^C I^(N-C) when N>=C.

For the reverse bound swap the two index blocks. Boundaries stay inside 1,...,N. Each coordinate in the resulting product has at most exponent a/g on x and b/g on 1-x. Consequently the resulting product is at least the product of f over all coordinates. Its expectation is at least I^N. Together these inequalities give the expectation's n-th root limit I^g. Stirling's formula for the factorial prefactor yields R.

## Beta products for large gaps and rooted patterns

For fixed a,b let L=g^p/(a^a b^b). For every fixed r, as g tends to infinity,

    H(r)/L^r -> product over c in (a,b), 1<=j<=c of (1)_r / (1+j/c)_r.

The outer product uses both entries, counting repetitions. Parenthesized factors denote rising factorials. This follows from the leading term (r!)^p g^(pr) in (a!b!)^r m(r) and the multiplication formula for (cn)!. The limit represents the product of independent Beta(1,j/c) variables. For p>0 its law charges every open subinterval of (0,1). For each fixed truncation degree the moment vector lies in the interior of the Hausdorff moment space (with zeroth moment fixed). Indeed a supporting hyperplane would give a nonzero nonnegative polynomial of zero integral. Hence for every fixed degree and sufficiently large integer g the compact-normalized moments through that degree admit a common measure on [0,L]. The threshold may depend on the degree.

For b=0, a>0, the [rooted ratio](measure-log-structure.md) gives exactly

    H(r)=(d/a)^(ar) product over 1<=j<=a of (1+j/d)_r / (1+j/a)_r.

Thus the law is the product of independent Beta(1+j/d,j/a-j/d) variables times (d/a)^a. Reflection covers a=0, and p=0 gives unit mass at one. The beta-product proof for both positive branches remains open at finite gap. The sampling identity uses N=gn+p+1 changing with the moment index.

## Degree-39 support test

The companion compact-support-test.py screens all 36 pairings of gaps 3,5,17,100 with branch pairs (1,1),(2,1),(4,1),(8,1),(20,1),(50,1),(6,3),(8,8),(20,4). For each, put h(r)=H(r)/R^r. For i,j=0,...,19 form A[i,j]=h(i+j) and B[i,j]=h(i+j+1). The largest eigenvalue of the pencil (B,A) is the minimum possible support endpoint for matching these 40 normalized moments: positivity of tA-B is necessary, and Gaussian quadrature for the truncated positive multiplication operator realizes the extremal endpoint. More explicitly the operator A^(-1)B on polynomials of degree below 20 shifts every monomial of degree below 19 into the next one. Its spectral measure at 1 therefore matches moments through degree 38 by pairing two such monomials, and degree 39 by inserting one multiplication operator.

At 120 decimal places, all largest eigenvalues lie between 0.817984427501 (50,1,100) and 0.994196181526 (1,1,3), rounded. The smallest generalized eigenvalues are also positive. An independent 180-decimal-place interval elimination using mpmath.iv encloses all leading pivots of B and A-B strictly above zero for every one of the 36 cases. This certifies existence of a measure supported strictly inside [0,1] for the first 40 normalized moments at each tested pattern, including all lower truncations by restriction. The displayed extremal-node decimal values are numerical estimates. Reproduce with python compact-support-test.py from this directory.
