# All ranks and all page sizes for a book of uniform lines

Let n lines U_(2,a_i+1) share a single distinguished point e under parallel connection, with otherwise unrelated directions. Here a_i>=1 counts the other points on line i. Write b_i=a_i-1, and E_s for the elementary symmetric polynomial in the b_i, with E_0=1. Define D_s of degree s+1 by its palindromic coefficients

    [t^j]D_s = binom(s,min(j,s+1-j)).

Then the inverse Z polynomial of the rank-(n+1) book is

    Y = sum_(s=0)^n E_s (1+t)^(n-s) D_s.

In particular Y is strictly log-concave at every internal index for every finite list of page sizes. Equal triangle pages recover the thagomizer. A graph made by gluing triangles at a vertex alone has a direct-sum cycle matroid; thagomizer triangles share an edge.

## Two flat sectors and multilinearity

Flats avoiding e choose one outer point on each of some subset S of pages. Their restrictions are Boolean. Their contractions simplify to the book on the remaining pages: a selected page collapses onto e. The absolute top Möbius number of a book is the product of a_i. For instance represent the points as e and v_i+c e for distinct c in a sufficiently large prime field. For extension field size q, a linear functional avoiding all point hyperplanes has q-1 choices at e, then q-a_i choices independently at each v_i. Finite-field inclusion-exclusion proves the characteristic polynomial (t-1) product_i(t-a_i), including the empty book. Thus all e-avoiding flats contribute (product_i a_i) t(1+t)^n.

Flats containing e include entire pages in a subset S, with rank 1+|S| and book restriction on S. The contraction is Boolean after simplification. Therefore

    Y_n = (product_i a_i)t(1+t)^n + sum_S t^(n-|S|) Q_S.

The full S term is the only unknown at an induction step. It has degree strictly below (n+1)/2, so the remaining terms determine Y_n by reflection from the high half, and then determine Q_n by subtraction. Induction gives multilinearity in the independent b_i for both polynomials. In its full-support coefficient only the first term and Q_n can survive. The high half of that coefficient is therefore the high half of t(1+t)^n; its reflection is D_n. This includes n=0 directly, since the empty book is the single point e. For the coefficient supported on S, put every b_i outside S to zero. Each corresponding size-two page adds a coloop, contributing (1+t). This proves the formula.

## Why every nonnegative mixture here is log-concave

Write B_s for the coefficient row of (1+t)^s, extended by zeros, and TB_s for its one-place shift. Use the likelihood-ratio order f <=_lr g when f_i g_j >= f_j g_i for i<j. We have B_s <=_lr D_s <=_lr TB_s. Indeed D_s is the pointwise maximum of B_s and TB_s: up to the midpoint it equals B_s and afterwards equals TB_s. The ratio (TB_s)_i/(B_s)_i=i/(s-i+1) increases, with endpoint zeros interpreted by the defining cross-products.

Convolution with (1+t) preserves this order. Its two-diagonal matrix has nonnegative two-by-two minors, so the conclusion follows by expanding a two-by-two determinant of the product. Consequently every summand row p_s=(1+t)^(n-s)D_s satisfies B_n <=_lr p_s <=_lr TB_n. Both inequalities are linear in p_s, hence hold for Y. For internal index i=1,...,n they imply

    Y_i / Y_(i-1) >= (n-i+1)/i >= Y_(i+1)/Y_i.

Both inequalities are strict because the E_0=1 contribution (1+t)^(n+1) satisfies the respective cross-products strictly and all other contributions satisfy them weakly. All coefficients are positive.

Prior publications explicitly treat [equivariant inverse KL for triangle pages](https://arxiv.org/abs/2510.11322) and [hyperoctahedral-equivariant inverse KL for triangle pages](https://arxiv.org/abs/2602.10646). This is a scalar inverse Z proof allowing independently arbitrary page sizes. No priority claim is made.
