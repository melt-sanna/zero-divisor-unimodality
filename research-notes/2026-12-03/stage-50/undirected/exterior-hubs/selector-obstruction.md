# Two-point selectors have a quantitative obstruction even with internal circuits

Let A,B be two matchings of the same boundary. Their union decomposes into alternating cycles of length 2l_i, with common edges counted as doubled edges. Put d=sum floor(l_i/2). On each cycle color both ends of floor(l_i/2) nonadjacent A-edges red (nonadjacent in the cyclic list of A-edges); leave everything else blue. Thus there are exactly 2d red ends. The number T of red-blue paths divided by two is 0 at A and d at B, and lies in [0,d] everywhere. This coloring is available without knowing the gadget.

**At the evaluation x=2, arbitrary unweighted transition gadgets with any number of internal circuits have a uniform positive distance from the proposed selector.** Normalize the exterior signature evaluated at 2 to a probability measure Q, so each setting has weight 2^h, where h counts its closed internal circuits. By [disk contraction](../closure/disk-stability.md), T under Q is a sum of d independent Bernoulli variables (pad with zero probabilities when necessary). Write q_0,q_d for its endpoint probabilities. Hölder applied to the two-column array with rows (1-p_i,p_i) gives

    q_0^(1/d) + q_d^(1/d) <= 1.

Indeed the two terms are the geometric means of the two columns, and their sum is at most the product of the row sums raised to 1/d. Consequently a binomial law with common parameter p can dominate both endpoint masses: choose p anywhere in [q_d^(1/d), 1-q_0^(1/d)]. For target masses a=2/3 and b=1/3, data processing under T gives

    TV(Q, a δ_A+b δ_B) >= 1 - max_{0<=p<=1} [min(a,(1-p)^d)+min(b,p^d)].

For d>=2, split at u=1-a^(1/d) and v=b^(1/d). The objective increases up to u and decreases after v; on [u,v] it is convex. Thus the exact lower bound furnished by this projection is

    min{ b-u^d, a-(1-v)^d }.

This bound is sharp for the one-dimensional Poisson-binomial relaxation by the binomial choices at u and v. For d=2,3,4,5 the bounds are respectively about 0.299660, 0.331313, 0.333247, 0.333330 (see exact formula). In particular no nonzero common polynomial factor F(x) can make an exterior signature equal to F(x)(2 δ_A+δ_B) for d>=2: evaluation at 2 cancels F(2). The same distance bound holds when approximating polynomial signatures in their normalized evaluation at 2, even with unbounded numbers of closed circuits. It also holds at 1 for forests and, more generally, if the conditional expectation of 2^h is constant across boundary matchings.

**Ordinary transition probability at x=1.** Let P be the unweighted distribution, and suppose h varies over an interval of width H (a common deterministic number of loops drops out). For the interpolating T-levels, binomial expansion and the geometric-mean inequality applied to products of the odds p_i/(1-p_i) imply

    Q(T=j) >= binom(d,j) Q(T=0)^(1-j/d) Q(T=d)^(j/d).

Cases with deterministic Bernoulli variables follow by continuity. In particular

    P(0<T<d) >= (2^d-2) 2^(-H) min{P(T=0),P(T=d)}.

To see the conversion, use the unnormalized weights E_P[2^h 1_event]; these satisfy the same homogeneous inequalities. After shifting h to have minimum zero they dominate P at the endpoints and are at most 2^H P in the middle. If the raw boundary law is within epsilon in TV of the target, the endpoints are individually at least a-epsilon,b-epsilon, and interior probability is at most epsilon. Hence

    epsilon >= b (2^d-2)/(2^H+2^d-2).

Even without an a priori H, achieving epsilon<b forces E_P[2^(h-h_min) | 0<T<d] >= (2^d-2)(b-epsilon)/epsilon. Thus any sequence approaching this raw selector requires increasingly strong loop weights specifically among the rare intermediate boundary outcomes. It does not suffice to append independent loop-producing components; those cancel in the normalized signature. This does not exclude an asymptotic unweighted selector with unrestricted correlated loops or other mixtures that yield the desired valley.

