# Weakly superincreasing binary run lengths

Let B_d=1+z+⋯+z^d+z, D=1+z−z². Say a polynomial G has one sign change if no strictly negative coefficient is followed by a strictly positive one (zeros are allowed anywhere).

**Theorem.** Let the long 1-run lengths in a binary host be a_1,...,a_m, in any order that satisfies a_i≥Σ_{h<i}a_h for i≥2. Then its rank distribution is unimodal. There is no bound on m or any a_i. All short runs may be present with arbitrary multiplicity. The weak inequality, including equality of the first two lengths, is permitted.

**Induction invariant.** For the product Q of the lengths already appended, Q is unimodal and G=DQ has one sign change. If N=deg Q and d≥N then Q B_d is unimodal and G B_d has one sign change.

Here Q is a nonempty product of m factors B_a with a≥3; write q_j for its coefficients, zero outside [0,N]. Its two highest coefficients are q_N=1 and q_(N−1)=m, its lowest two are q_0=1 and q_1=2m, and q_(N−2)≥m from taking a deficit of 2 in any one factor. In particular G_(N+1)=1−m≤0 and G_(N+2)=−1.

The first difference of Q B_d is G−z^(d+1)Q. The subtracted part starts at or beyond N+1, where G is already nonpositive. The one-change invariant thus gives unimodality of Q B_d.

Write H=G B_d. At all k≤d, one has H_k≥0: multiply Q by DB_d and note that DB_d has nonnegative coefficients through degree d. (Specifically its only strictly negative coefficient is at d+2, for d≥3.) For k≥d+1 put u=k−d. As soon as k≥N+4, H_k equals the suffix sum S_u=Σ_(j≥u)G_j, because the additional term G_(k−1) vanishes and the moving interval includes the upper end of G. The S_u have at most one sign change: removing successively nonnegative entries makes the sums decrease until the nonpositive terminal segment is reached, at which point the sums are nonpositive. This proves the induction immediately when d≥N+3.

It remains to check the possible transition k=d+1,...,N+3 when d=N,N+1,N+2. The same computation gives H_k≥S_u+G_(k−1), with equality except when k=N+1 and the missing uppermost term is G_(N+2)=−1. Telescoping gives

    S_u = Σ_(j≥u)q_j − q_(u−2).

If u=1, S_1 includes q_(k−3), for the problematic indices k=d+1≤N+3, since k−3≥1 when N≥3 except N=3,k=4 where k−3=1 as required. As G_(k−1)≥−q_(k−3), this proves nonnegativity. If u=2, we have k=N+2 or N+3. For k=N+2, S_2=Σ_(j≥2)q_j−1≥q_(N−1) using q_N=1. For k=N+3 the needed lower bound S_2≥q_N follows from q_(N−1)≥1. Again H_k≥0. If u=3, necessarily d=N, k=N+3, and H_k=S_3−q_N=Σ_(3≤j≤N−1)q_j−q_1. When m≥2 we have N≥6 and this sum includes the two distinct entries q_(N−1),q_(N−2), each at least m. When m=1 and N≥5, the sum equals N−3≥2. This leaves only Q=B_3,d=3 and Q=B_4,d=4. In these cases H has coefficient sequences respectively

    1,5,9,8,5,1,−2,−1,−1
    1,5,9,8,7,7,2,−1,0,−1,−1,

both satisfying the invariant. This completes the transition. To initialize, a single B_a is unimodal and DB_a has the sign property just proved by direct expansion. The transfer lemma then applies to each needed prefix; the first prefix corresponds to a host 1^a, which is already unimodal. The available zero-, one- and two-length run lemma appends arbitrary short runs last. The order of long runs may be realized by equidistribution under run permutation.

**Starting from a nonsparse packet.** More generally start from any stem whose reversed host polynomial is unimodal, whose product Q is unimodal, and whose DQ has the sign property. The same proof appends any sequence of further lengths each ≥the total of all preceding long lengths, including the stem. Two convenient infinite classes of stems meet these requirements:

* Any three long lengths, without any relation. The four-factor proof (four-factors.md) proves G=DQ nonnegative through N−3 and nonpositive from N−1 onwards; N−2 is the only unconstrained coefficient. Its Q and its host are unimodal by the three-run results.
* Any combination of previously established log-concave packets with no residual lengths. The combined Q has interval support and is log-concave, its host is known to be unimodal by the packet construction, and DQ has one change. To see the last assertion, for k≥2 divide G_k by q_(k−2)>0. Before the boundary this gives r_(k−1)(r_k+1)−1 with r_i=q_i/q_(i−1), a decreasing expression because r_i decreases. Set r_(N+1)=0 to include the first boundary coefficient, then use G_(N+2)=−1. The first two coefficients are nonnegative.

This treats arbitrarily sparse long lengths and sparse tails of clustered stems. It leaves mixed intermediate scales open; it does not assume all principal binary downsets are known to be unimodal.
