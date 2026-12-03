# Ambient transform and the binary complementary affine chart

For a spanning restriction N of PG(r-1,q), write k(U) for the rank of its trace F(U) on an ambient subspace, d=dim U, and u_m=q^binom(m,2). Assume every nonempty trace has deficiency at most one. Under that hypothesis Y is determined by Q_N and the numbers E_b of empty ambient b-spaces. No restriction Q or flat flags need to be enumerated.

Use Badalov's h_U=(-1)^k t^(d-k) Q_(N|F(U)), and R_U=sum_(T<=U) h_T. Write A_e=sum_(dim U=e)R_U. By the symmetry and midpoint computation in [Badalov, Ambient reconstruction lemma](https://arxiv.org/pdf/2609.13417), A_e is the sum, over ceil(e/2)<=b<=e, of

    E_b [r-b choose e-b]_q (t^b+t^(e-b)-1_(2b=e)t^b),

minus S_j t^j if e=2j. Here S_j is the sum of restriction top coefficients over deficient 2j-spaces of positive trace rank. The identity Q_N=sum_e (-1)^e u_(r-e) A_e recovers each S_j independently from the supplied Q_N. Alternatively geometry can provide S_j directly.

For a spanned flat F, its signed upper Möbius number is the sum of ambient μ(U,V) over U with F(U)=F. Indeed summing this expression over all F containing a fixed flat G gives the sum over U containing span G, hence zero unless G is the top. Substitution into the inverse Z definition gives

    Y_N=(-1)^r sum_U μ(U,V) t^(r-d) h_U.

Invert h from R on the ambient lattice, and count d-spaces above an e-space, obtaining

    Y_N=sum_e A_e (-1)^e sum_(d=e)^r [r-e choose d-e]_q u_(r-d)u_(d-e)t^(r-d).

[Exact transform](ambient_transform.py) · [rank-ten coefficients and all central gaps](ambient-output.txt).

## Full binary complementary partial-chart family

Take V=W direct sum X, dim W=k, and a hyperplane H of X. Delete every nonzero point of W, and any n points of X outside H. Empty spaces are subspaces of W and the n extra points, so E_0=1 and E_b=[k choose b]_2+n 1_(b=1) for b>=1. The only nonzero midpoint correction is S_1=n(2^k-1)+binom(n,2). Indeed a deficient plane with nonempty trace has two missing points and one survivor. Its missing pair either crosses the two deletion sets or consists of two chart points, whose sum lies in H. Within W the third point would also be deleted.

A space contained in X meets H in codimension at most one. If deficient, its nonempty trace spans the full projective hyperplane section and its inverse KL polynomial is constant, hence gives zero midpoint correction above dimension two. For a d-space T contained in neither W nor X, let a,b be its intersection dimensions with W,X. Then a,b<d and a+b<=d. For d>=3 the two intersections contain at most 2^(d-1) nonzero points in total. Equality requires dimensions d-1 and 1. If the trace fails to span, the missing points include an entire hyperplane complement (size 2^(d-1)), so equality is necessary and all nonzero points of the larger intersection must lie in that complement. This is impossible because a binary affine hyperplane complement contains no line. Thus mixed traces in dimension at least three always span. Nonempty planes have deficiency at most one. These arguments prove all hypotheses irrespective of the specific subset.

Consequently each Y coefficient is quadratic in n, for every r,k. The chart certificate sets D=2^(r-k-1), substitutes n=Ds/(1+s), and checks the quartic numerator of each log-concavity difference has strictly positive coefficients, including both endpoints. When k=0 lower D by one because the wholly deleted chart leaves only H. At (r,k)=(2,1) lower it by one for the same rank loss. For k>=1 and r>=3 the top is mixed and necessarily spans. The rank-losing cases reduce to projective geometries, including rank one. This verifies all chart subsets simultaneously over the stated finite range of ranks, independent of n's potentially very large magnitude. The chart calculation does not assume the inverse KL coefficients from the paper. [Bernstein certificate](partial_chart.py) · [Verified range](partial-output.txt).
