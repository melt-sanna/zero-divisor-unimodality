# Two obstructions to extending BKS Section 8

Write g for the endpoint gap, a,b for the external branch lengths, d=a+b+g and K=d+1. These computations concern the proposed proof method, not the packing conjecture.

## The natural factorial multiplier already fails for the minimal interior examples

Suppose a=b=1 and g>=3, so d=g+2. Direct extension of the normalization (8.5) leads, up to an irrelevant positive geometric scale, to R_n = ((dn+K)!/K!) g!/(gn+g)!. This is **not a Stieltjes moment sequence**.

By Gauss multiplication its geometric rescaling has moments formally equal to prod_{i=1}^d (alpha_i)_n / prod_{j=1}^g (beta_j)_n, with alpha_i=1+(i+1)/d and beta_j=1+j/g. In particular alpha_1>beta_1. Assume X has these rescaled moments. For all j<=g with alpha_j>beta_j, take independent U_j of law Beta(beta_j,alpha_j-beta_j), independent of X. The product X times all U_j has the same moments as Y, the independent product of Gamma(alpha_{g+1}), Gamma(alpha_{g+2}) and the factors Beta(alpha_j,beta_j-alpha_j) for j with alpha_j<beta_j. Equal pairs cancel. This law is Stieltjes determinate: the beta variables are bounded by one, and the two gamma factors give m_n^{1/(2n)}=O(n). Consequently the products agree in distribution. Every shape alpha_i is strictly greater than beta_1, so E[Y^{-beta_1}] is finite. But U_1 has infinite negative beta_1 moment and independence forces E[(X prod U_j)^{-beta_1}] to be infinite. This contradiction proves the claim.

A modified normalization using (gn+g+1)! in the denominator instead avoids this precise obstruction: its denominator shapes become 1+(j+1)/g, which now dominate 1+(j+1)/d for all j<=g, hence the multiplier is a product of gamma and beta moments. Positivity of the modified normalized trunk integral is an additional and unresolved condition.

## Higher-order propagation can destroy moment positivity even on a rising step

For the generalization h^{(g)}=z^g c(x)^g h with h(0)=1 and the next g-1 initial derivatives zero, let c(x)=1 on [0,1) and 2 on [1,2]. Put M_n=(gn)![z^{gn}]h(2). Matching the first g-1 derivatives at 1 gives
M_n=sum_{j=0}^{gn} binom(gn,j) 2^{gn-j-((-j) mod g)}.
Indeed, the j powers of length from the first interval require initial derivative order l=(-j) mod g on the second, whose coefficient uses the second speed only for the other gn-j-l powers. For g=3 the first five terms are 1,15,414,11502,310311; their order-three unshifted Hankel determinant is -1750329. Some smooth nondecreasing speeds also fail since finitely many power-series coefficients depend continuously on the speed in L1 under a uniform bound. Thus a direct higher-order version of the homogeneous propagation lemma with Stieltjes moments at multiples of g is false, even before gluing the two half intervals. The beta-shaped speed in the original problem is special, and neither calculation refutes the conjecture.

Source: BKS arXiv:2611.12829v1, Section 8, equations (8.3)-(8.9), https://arxiv.org/html/2611.12829v1#S8 .
