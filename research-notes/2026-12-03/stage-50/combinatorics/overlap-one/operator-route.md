# A fixed positive transfer with a vacuum return

Put d=a+b+g. Encode the state s=b+t after r appends by the monomial x^(rd-t)y^t, so that the initial polynomial is 1. Write Nx=x∂x, Ny=y∂y, and define

    B_g F(x,y) = E [ (binom(Nv+g,g) F(x,v)) evaluated at v=(1-U)y+Ux ],
    U ~ Beta(g,1).

Here the binomial of an Euler operator is its polynomial in the indicated operator. A single time-independent operator gives the complete recurrence:

    L F = x^(a+g) binom(Ny+b,b) B_g [ y^b binom(Nx+d-b+a,a) F ].
    m_r = (L^r 1)(1,1).

Indeed the beta-binomial formula gives B_g(y^s)=sum_{i=0}^s binom(i+g-1,g-1)x^i y^(s-i). The first diagonal factor is binom((r+1)d-s+a,a), the final diagonal factor is binom(s-i+b,b), and the new index is t'=s-i. Hence the coefficients are exactly the integer recurrence in hankel.py, including the initial and terminal functionals.

In the basis e_{ij}=(x-1)^i(y-1)^j, L has nonnegative coefficients. Each Euler factor N+c has the form ((x-1)+1)∂x+c or its y version, with c positive here. All multiplications have nonnegative translated coefficients, and the beta average substitutes a convex combination of the translated variables. Thus, with M indexed by the nonnegative quadrant and its columns giving the images of the basis, one has the all-orders return formula

    m_r = (M^r)_{(0,0),(0,0)}.

Every finite power applied to the initial vector has finite support. Unlike the original time-dependent row sums, this gives a single fixed production matrix and an actual return entry.

There is a structural obstruction to a positive diagonal change of basis giving a self-adjoint operator. The coefficient M_{(d,0),(0,0)} is positive: choose i=b when applying the formula to 1. In the reverse direction the first Euler factor differentiates in x at most a times. Subsequent steps cannot remove the resulting (x-1)^(d-a) factor since only the y variable undergoes substitution or differentiation. Thus M_{(0,0),(d,0)}=0. A positive diagonal change preserves both zero patterns. This excludes diagonal detailed balance, while leaving open a different inner product, a different basis, or a network proof of Hankel positivity.

The minimal interior case (a,b,g)=(1,1,3) also excludes a planar production proof based on total nonnegativity of this matrix, even allowing independently chosen row and column orders. Label the three states 0=(0,0), X=(1,0), Y=(0,1). Use the ordered row pairs (0,X),(0,Y) and the ordered column pairs (0,Y),(X,Y). The table of the four two-by-two determinants is

    [1125  -1275]
    [ 750    150].

These values follow by expanding L on 1,x-1,y-1. The product of the four determinants is negative. Every row-pair or column-pair reversal changes two signs, so under any two independent reorderings at least one minor remains negative. Thus even order-two total nonnegativity of the fixed production matrix is impossible in this positive basis. The return sequence itself can still be Hankel totally nonnegative.

## Exact phase factorization and the single-scan obstruction

On ordinary monomials B_g = B_1^g: distributing i transferred units over g ordered scans has binom(i+g-1,g-1) possibilities. In translated variables X=x-1, Y=y-1 a single scan has the exact formula

    B_1(X^u Y^v)=X^u (h_v(X,Y)+h_{v-1}(X,Y)),
    h_k(X,Y)=sum_{i=0}^k X^i Y^(k-i),   h_{-1}=0.

Indeed B_1 F is the divided difference [yF(x,y)-xF(x,x)]/(y-x). Thus the scan can optionally discard one Y, then successively transfer any number of remaining Y units into X. At fixed total degree the transfer portion is a one-dimensional cumulative triangular matrix, realizable by successive adjacent additions on each finite degree layer. The optional discard connects neighboring layers. Even this one scan has no simultaneous planar path-matrix realization with each boundary state a single terminal in some linear order (ordered sources and sinks on opposite sides). Label the six states 0,X,Y,X²,XY,Y² in that order. Take row pairs (X,Y),(X,X²) and column pairs (X,Y²),(Y,XY). Their two-by-two determinants are

    [1  -1]
    [1   1].

Their product is -1 under every ordering, whereas an ordered planar network with nonnegative weights has nonnegative minors by the path-switching lemma. Therefore subdividing this scan into any number of ordered nonnegative bidiagonal planar layers, retaining one boundary terminal per translated monomial, is impossible. This rules out the direct height-state implementation at the scan boundaries. It does not exclude a branched Dyck representation using other boundary states or preserving only the vacuum returns.

The companion operator-route.py runs the translated operations with integers only. The diagonal binom(N+c,k) sends X^j to sum_h binom(j,h)binom(j+c-h,k-h)X^(j-h) by extracting the t^k coefficient of (1+t)^c ((1+t)X+t)^j. Actual output:

    integer return comparisons: 216
    literal poset comparisons: 4
    minimal block: [[25, 5, 50], [115, 53, 275], [10, 2, 50]]
    order obstruction: [[1125, -1275], [750, 150]]
    one-scan order obstruction: [[1, -1], [1, 1]]
