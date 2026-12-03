# Logarithmic differences of the actual overlap-one counts

Write p=a+b, n=r+1, and P_r(g)=(a!b!)^r A_r(g). The following is an exact polynomiality and limiting-result proof. No positive-law assumption enters.

Let D=(D_1,...,D_n) be Dirichlet with shapes (g+a+1,g,...,g,g+b+1) when n>=2. Set T_i=D_1+...+D_i for 1<=i<n. Applying the simplex beta integral to the trunk integral (BKS, Prop. 8.1) yields
P_r(g)=(ng+p+2)_{pr} E product_{i=1}^{n-1} T_i^a(1-T_i)^b.
Here the parentheses denote rising factorials. For n=1 set P_0=1. To check the prefactor, the endpoint gap exponents are g+a and g+b, and the n-2 interior gap exponents are g-1. Their gamma factors cancel the endpoint factorials and the (g-1)! in each interior trunk interval. The remaining factorial ratio is ((g+p)n+1)!/(ng+p+1)!.

Expand each T_i and 1-T_i as sums of gaps with coefficients one. Every monomial has degree pr. In taking a Dirichlet expectation, the common denominator is exactly (ng+p+2)_{pr}. Hence P_r is a polynomial in g with nonnegative integer coefficients, of degree pr. Its leading coefficient is (r!)^p: it counts choosing, for each of a copies at join i, one of i prefix gaps, and for each of b copies one of n-i suffix gaps. Equivalently, each degree-pr product of Dirichlet rising factorials is monic before summation.

It follows that for fixed r>=0 and k>=2, writing D_{r,k}(g)=(-1)^k Delta^k log A_r(g),
lim_{g->infty} D_{r,k}(g) = p*(-1)^k Delta^k log(r!).
This limit is strictly positive for p>0. Indeed the second log difference of r! is log((r+2)/(r+1)), the r-th moment of the density (1-t)/(-log t) on (0,1). Its successive signed finite differences insert the positive factor (1-t)^{k-2} into the integral. In particular **for any finite set of tested indices and orders and any fixed (a,b) with p>0, every one of the strict inequalities holds for all sufficiently large integer gaps**. This conclusion has no uniformity in r or k.

## Exact, gap-uniform bounds at minimal branches

For a=b=1, the polynomial difference
Q_{r,k}(s)=prod_{j even}P_{r+j}(s+3)^{binom(k,j)} - prod_{j odd}P_{r+j}(s+3)^{binom(k,j)}
has strictly positive power-basis coefficients for all r=0,...,12 and k=2,...,7. Thus the corresponding log differences hold for **every real gap g>=3** by polynomial interpolation, including every admissible integer gap. The companion script measure-log-polynomial.py reproduces the exact certificate with arguments 1 1 12 7. It obtains P by divided-power Volterra recursion, recovers it at an arbitrarily large integer from its exact Newton interpolation, then compares all coefficients via Kronecker substitution. The polynomiality theorem bounds the required interpolation degree. All coefficients of each separate product in s are nonnegative integers. Their sum equals that product at s=1, so choosing a digit base greater than both sums certifies that encodings of both products have no carries. No floating point arithmetic enters.

The test is finite in r and k; the affirmative cases do not imply infinite divisibility of the full packing moments.

## Rooted boundary as an exact check

For b=0, all integrands in the divided-power Volterra recurrence are monomials and A_{r+1}/A_r=binom(d(r+1)+a,a), d=g+a. Thus the second log differences have the explicit Hausdorff density sum_{j=1}^a t^{j/d}(1-t)/(-log t) on (0,1). Reflection gives the same claim for a=0. This proves the enhanced logarithmic criterion for the rooted boundary families, whose original Stieltjes property was known.

Source: BKS, arXiv:2611.12829v1, Section 8, https://arxiv.org/html/2611.12829v1#S8 .
