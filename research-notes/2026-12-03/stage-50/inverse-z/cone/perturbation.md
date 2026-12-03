# First-order curvature at the edge of the cone plateau

Fix a rank-r positive-rank base M realizable along an infinite tower of fields of size q and put x=1/q. Write Y_k,Q_k for those of its full k-dimensional cone, divided by q^(kr+binom(k,2)). This same normalization on a restriction of rank h uses h in place of r. All normalized polynomials are ordinary polynomials in x by triangular induction on rank. Write u_F for the absolute upper Möbius number of the base flat F and c for its corank. The flat sum gives the exact identity

    Y_k = sum_(a=0)^k [k choose a]_x sum_F x^(ac) t^(k-a+c) u_F Q_a(M|F).

Subtract tY_(k-1). The Gaussian difference is x^(k-a)[k-1 choose a-1]_x. In the resulting sum a>=1, and every proper base flat has x-exponent k-a+ac>=k. Thus for k>=2 we have, coefficientwise,

    Y_k = tY_(k-1) + Q_k + x t Q_(k-1) + O(x²).

In particular at x=0 the low half of Y_(k-1) is carried unchanged into Y_k, adding a copy of its central value. For k=1 this also holds since all terms beyond tY_base and Q_1 have a positive power of x. In these statements “carried” follows by taking the upper half, dropping the low-degree Q_k and reflecting. The leading normalized Q_k is the lower-half successive difference of the preceding folded row (up to its Q degree bound). In particular its nonzero leading coefficients do not extend past floor(r/2).

For clarity the *full* first-order shape of the Y coefficients is as follows. Start with the constant x^0 padded vector just described. For even r=2m, there is no order-x term if k<=1. For k>=2, the coefficients of x equal

    H_even = [t^m]Y_M - [t^(m-1)]Y_M

on m+1 <= i <= r+k-m-1, and are zero elsewhere. For odd r=2m+1 and k>=1 the same interval (with this odd r) has the constant value

    H_odd = sum_(rank-(r-1) flats F) ( [t^m]Y_(M|F) - [t^(m-1)]Y_(M|F) ),

and zero elsewhere. For r=1 use [t^(-1)]=0 and Q of the point equals 1.

Proof of the seed. For k=1 the equation is tY_M + Q_1 + sum_(F proper) x^c t^c u_F Q_1(M|F). Only hyperplanes can affect first order; u_F=1. The upper half can see tQ_1(M|F) only when r is odd and at the exact middle. Its leading uppermost coefficient is the stated difference from the rank-(r-1) hyperplane seed, by the preceding x^0 rule. For even r the next step k=2 first inserts the indicated value from the leading top coefficient of Q_1(M). Induction: tQ_(k-1) can reach the upper half only at the exact midpoint when r+k is even. Its leading coefficient there is zero once (r+k)/2-1 > floor(r/2). The preceding first-order vector is therefore simply padded thereafter.

Consequence: if H is strictly positive, at the first interior position i=m+1 of a plateau of length at least five (so the adjacent index toward the centre still has the same order-x correction), its normalized Turán gap is x H [t^m]Y_M + O(x²), strictly positive for sufficiently large q. The opposite edge follows by symmetry. Thus this particular near-flat index cannot provide an asymptotic failure through a bad primitive Q determinant if the stated centre difference is positive. The deeper fully flat indices still require higher orders. A second consequence is that under strict base log-concavity, the only unresolved asymptotic tests for k<=2 are midpoint monotonicity; these already follow whenever the scalar inverse-Z unimodality identity applies. The same holds for k=3 and an even base rank. No conclusion here is unconditional about strict positivity of H for arbitrary bases.
