# Uniform matroids: genuine Kronecker differences

For all ground sizes at each rank r<=10 the natural S_n action satisfies strong equivariant log-concavity. This computer-assisted conclusion extends to every subgroup and every action on that uniform matroid by pullback. The Boolean subfamily r=n has a direct all-rank proof below. At arbitrary rank and ground size neither the trivial nor the sign irreducible can witness failure. These conclusions concern the diagonal tensor product. No use is made of positivity after induction to S_(2n).

## Reduction and computation

Let C_i denote the coefficient at i. By the palindromy and equivariant unimodality of the uniform row, it suffices to test the adjacent differences with 1<=i<=j<floor(r/2). Indeed larger k telescopes into such unit steps and their reflections, or automatic steps: an interval straddling the middle expands by decreasing both factors in the representation order, and, at an odd middle pair, an expansion can leave one factor unchanged. Out-of-range coefficients are zero. Exact Schur decompositions come from [Gao–Li–Xie, Theorem 1.1 and Proposition 3.2](https://arxiv.org/abs/2601.17314). For n>r and i<=r/2 they are the multiplicity-one union of shapes

    A_x=(n-r+1,2^x,1^(r-2x-1)),  0<=x<=i,
    B_x=(n-r+2,2^x,1^(r-2x-2)),  0<=x<i,

omitting negative exponents. For n=r the row consists of (2^x,1^(r-2x)), 0<=x<=i.

For every cycle partition mu, [the calculation](kronecker.py) evaluates the ordinary Specht character by the Murnaghan–Nakayama rule on beta numbers. For each partition lambda of n it takes the exact scalar product

    (1/n!) sum_mu |class(mu)| chi_lambda(mu)
                   * (C_i(mu) C_j(mu)- C_(i-1)(mu) C_(j+1)(mu)).

All sums are integers, checked by divisibility. Every coefficient dimension at the identity is checked against the scalar uniform formula. These are classwise products on the same group S_n. [Through n=18](output.txt) · [Further consecutive n](output-extended.txt).

## Infinite ground sizes at fixed rank

For fixed r, all shapes above have tails alpha of weight <=r-1 and largest part <=2 whenever n>r. Those tails depend only on r and i. By the [Briand–Orellana–Rosas global stability theorem](https://arxiv.org/abs/0907.4652), the decomposition of each tensor product of two irreducibles indexed by alpha[n] and beta[n] is obtained from its stable decomposition by appending the variable first row, simultaneously for all components, as soon as n>=|alpha|+|beta|+alpha_1+beta_1. Hence n>=2r+2 suffices for every tensor product in this problem at rank r. Coefficients at all later ground sizes transfer from that threshold, with new irreducibles of multiplicity zero. This proves finite decidability for each input rank and the assertion through rank ten using all n<=22. No Lean verification has been performed.

## Trivial and sign components at any rank

For an unreduced left-half test put D_h=C_h-C_(h-1). The virtual difference equals D_i tensor C_j minus C_(i-1) tensor D_(j+1). Trivial multiplicity of the negative summand is zero since its two factors have disjoint irreducible supports. Sign multiplicity pairs transpose shapes. For n>r all C_h summands have second row of length at most two. The transpose of A_(j+1) has second row of length at least three, so cannot pair with C_(i-1); the same holds for B_j when j>=2. At j=1 only i=1 is possible and C_0 is a hook, whereas B_1 has a second row of length two and therefore cannot be its transpose. This proves both nonnegativities for all remaining left-half tests. Telescoping and the automatic/reflected tests give the full assertion.

## All Boolean ranks without tables

When n=r, a common sign twist turns each C_i into the permutation module of i-subsets (Pieri, or the uniform formula); the twists cancel in each tensor product. On ordered pairs of subsets, decompose the permutation module according to their intersection I and union U. For fixed I,U the orbit fibre at degrees (i-1,j+1) is a subset layer of the Boolean lattice of U minus I of degree i-1-|I|, while the target at (i,j) is the next layer. Because i<=j, the Boolean raising operator is injective between these layers, equivariantly for permutations of U minus I. One elementary proof uses the down operator adjoint to the up operator: on the l-th layer, DU-UD=(m-2l)Id for m=|U minus I|, and l<m/2. Combining all fibres gives an S_n-equivariant injection. This directly proves every adjacent gap (then every k) for a Boolean matroid of arbitrary size.
