# Uniform powers, arbitrary multiplicities and the remaining binary problem

**Theorem.** For every a≥3, the coefficients of B_a^n are log-concave whenever n≥4, where B_a=1+z+...+z^a+z. Thus every power B_a^n is unimodal; for n=1,2,3 one can use the established small-product results. The bound 4 for log-concavity is sharp uniformly: the coefficients of B_40³ at 42,43,44 are 1060,1089,1119, and 1089² < 1060·1119.

**Binary consequence.** Group long (length ≥3) runs by their length. Remove all groups with multiplicity at least four. If at most five individual long runs remain, then the binary host is rank-unimodal, regardless of its short runs, its number of long runs, or its number of distinct long lengths. In particular all binary hosts in which every long length repeats at least four times are covered. To prove this, start with the large groups, adding each group consecutively. At a completed group its product is log-concave. At any partial group, the previous completed products multiply a unimodal power B_a^j, hence the product is unimodal by strong unimodality of nonnegative log-concave sequences with interval support. For the final five residual runs only the products through the penultimate residual run are needed. These are a log-concave factor times a product of at most four B polynomials, unimodal by the independently audited four-factor theorem (four-factors.md). Apply the transfer lemma to each prefix and append short runs at the end using the short-run lemma. The full multiplicity-≥4 groups need not have size divisible by four.

## Finite integer certificates with no bound on a

It suffices to handle n=4,5,6,7: every larger integer is a sum of integers in this range and log-concavity is preserved by convolution. Put h(k)=[z^k] B_a^n, extended by zero. Expanding (J_a+z)^n gives

    h(k) = [k=n] + Σ_(1≤j≤n) binom(n,j) Σ_(0≤ell≤j)
             (−1)^ell binom(j,ell) C(k−(n−j)−ell(a+1), j−1),

where C(u,t)=binom(u+t,t) for u≥0 and zero otherwise. This identity includes the two endpoints.

For 0≤k≤na, put k=i(a+1)+r and a=r+s with 0≤i<n and r,s≥0 (all integers). Set cut=n+2 and split each of r,s into its individual values 0,...,cut−1 and the tail ≥cut. Singleton cells with a<3 can be discarded. On every resulting cell h(k+δ), δ∈{−1,0,1}, is a polynomial of degree at most n−1 in each free variable. Indeed in a cell with at least one free variable, a≥n+2. The sign of u=(i−ell)(a+1)+r+δ−(n−j) is fixed: i>ell makes it nonnegative, i≤ell−2 makes it negative, i=ell depends on r alone, and i=ell−1 depends on s alone. The small-endpoint cuts resolve the latter two signs. The isolated term k+δ=n is likewise constant on each cell since for i>0 one has k+δ≥n+2, and otherwise only small r can contribute. The implementation also immediately zeros coefficients outside [0,na]; at the top boundary k+δ−na can cross zero only for i=n−1 at individually fixed small s, and at the bottom only for i=0 at fixed small r.

The determinant h(k)^2−h(k−1)h(k+1) therefore has degree at most 2(n−1) in each free variable. In the Newton basis binom(r−cut,i)binom(s−cut,j), its coefficients are the forward differences on the (2n−1)-square grid starting at the cutoff, with one-dimensional grids for strips. Exact integer evaluation shows **every** Newton coefficient is nonnegative in every cell. This proves the determinant nonnegative for all a and k. The script pure-product.py records the full verification, including singleton cells; the cell counts for n=4,5,6,7 are 172, 290, 450, and 658. No SMT solver is required.

## Other exact searches

For each of 1,715 stem length multisets drawn from [3,9] with size 1 through 6, the search considers adjoining **every** possible longest length: when it exceeds the old support, the low-side first difference is fixed and the shifted negative term has disjoint support. No product failed. A separate seeded sample tested 8,000 products with lengths up to 120 and their dominant-longest appendages. These searches do not prove arbitrary mixed products unimodal. In particular the multiplicity theorem does not address an arbitrarily large set of mutually distinct long lengths.



## Independent four-factor audit

I re-ran four-factors.py and obtained both UNSAT results and 715 direct products. I independently expanded the left-boundary formula, including the cancelled U_(k−3) and the possible coincidences among the retained indices. The index k−3 is one of the moving-sum terms since c≥3. Each of the three selected terms with that index is omitted by the script. The top coefficients follow from the deficits 0,1,2,3 in the reversed factors; consequently G is negative from S−1 through S+2 and then zero. The sign of G at S−2 is immaterial. In the central region the symmetric interval expansion has centers ≤S/2, which establishes the needed reflected inequality when k+s≥S. For k=t+1 the sign comparison of the v terms is valid even on a flat mode. For k≥t+2 the mixed-increment certificate has precisely the required hypotheses. Both k+s and s are increasing; neither endpoint forces a return to a former region. I found no missing boundary or incorrect support claim.

## Mixed packets of four comparable lengths

**Theorem.** For any four integers a≤b≤c≤d with a≥3 and d−a≤5, the mixed product B_a B_b B_c B_d is log-concave. The blanket diameter bound 5 is optimal. At lengths (3,3,3,9), the three coefficients at degrees 8,9,10 are 133,128,125, with 128²<133·125. A distinct infinite family with growing gaps is B_a B_(2a) B_(3a) B_(4a), log-concave for all a≥3.

The script pure-product-packets.py gives independent exact certificates. For the first statement it uses 56 offset patterns; for the second it uses one slope pattern. Here is why its finite checks cover every integer a. Write each length as h_i(a+1)+e_i and represent k=i(a+1)+r, a=r+s, r,s≥0. The degree is H(a+1)+E where H=Σh_i and E=Σe_i, so i≤H+max(0,E) div 4. In the expansion into products of interval factors and singleton spikes let j be the number of interval factors and let L be a subset of those factors used in numerator inclusion-exclusion. The denominator coefficient has degree j−1, with truncated argument

    u=(i−Σ_(t∈L) h_t)(a+1)+r+δ−(4−j)−Σ_(t∈L)(e_t+1),

for δ=−1,0,1. The singleton term for j=0 requires k+δ=4. Split each of r,s into the individual values below C=8+Σ|e_i+1| and the single tail coordinate ≥C. In a cell with a free coordinate one has a≥C. If the slope difference in u is ≥1 or ≤−2 its sign is fixed; if it is 0 or −1 only r or only s can decide, and the cut resolves that decision. The j=0 term is constant on each cell by the same bound. Each coefficient h(k+δ) thus has degree at most 3 in each free variable and the log-concavity determinant at most 6. The exact direct-convolution values on a 7-point grid in each free direction suffice for the entire Newton expansion. All the Newton coefficients were nonnegative in all 91,365 cells for diameter at most five, and all 2,409 cells for the four distinct proportional lengths.

**Combined host criterion.** One may partition the long-run multiset into any number of (i) groups of a single length with size ≥4, (ii) four-element packets of either type just proved, and (iii) at most five residual individual runs. Then the binary host has a unimodal rank sequence. Reorder its runs by these groups and process the residual group last. Completed group products are log-concave. During a mixed four-packet only up to three factors are needed before completion, and through the penultimate residual run at most four factors are needed. Every prefix needed by the transfer lemma is consequently unimodal. This includes arbitrarily many *distinct* long lengths, e.g. every set of consecutive long lengths, by grouping four consecutive elements at a time.
