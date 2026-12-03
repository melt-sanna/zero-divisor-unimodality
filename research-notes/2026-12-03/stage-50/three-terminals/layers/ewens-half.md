# The undirected marked-cycle closure is always unimodal after one linear factor

Let T be a sum of b independent Bernoulli variables with arbitrary probabilities. Put h_t=Pr(T=t), c_t=(2t−1)!! h_t, with (−1)!!=1, and

$$P_t(x)=\prod_{i=t}^{b-1}(x+2i),\qquad F(x)=\sum_{t=0}^b c_t P_t(x).$$

Then **(x+2)F(x) is unimodal**. If h_1 ≥ h_0 then **F itself is unimodal**. In particular for a ≥ b, the restored polynomial B_a(x)F(x), where B_a(x)=∏_{i=0}^{a−1}(x+2i), is always unimodal. For a ≤ 1 this follows directly from b ≤ 1. Normalizations by factorials are immaterial.

**Variation in a nested polynomial basis.** Suppose consecutive members of a list from low to high degree are obtained by multiplying by x+c with c ≥ 0, starting from a product of such factors. Any linear combination in which the scalar coefficients are first nonpositive then nonnegative has ordinary coefficients with the same allowable sign order. Indeed the higher polynomial H equals the lower polynomial L times a polynomial with nonnegative coefficients. The coefficients of L are log-concave with interval support, so for u>v we have H_u L_v ≥ H_v L_u, by expanding H_u as a nonnegative combination of shifted L coefficients and using the monotonicity of consecutive ratios, with zero extension. Sum these inequalities over positive and negative members with their absolute weights. If the net combination is positive at v it cannot become negative at a later u: when the negative sum at v is positive the cross-product inequality proves this directly; when it vanishes, positivity at v means some higher polynomial is positive at v, so any lower polynomial positive at u would have to be positive at v as well or violate that same inequality. Repetitions of a factor, including x, are allowed.

**First differences.** Assume first 0<p_i<1, b ≥ 2, and put c_t=0 beyond b. Write r_t=h_{t+1}/h_t for t<b, with r_b=0. Newton's inequalities for ∏(1−p_i+p_i z) give (t+1)r_t ≤ r_0 and also r_t nonincreasing. Since P_0=xP_1 and (x−1)P_t=P_{t−1}−(2t−1)P_t for t≥1,

$$ (x-1)F=c_0xP_0+(c_1-c_0)P_0+\sum_{t=1}^b \beta_t P_t,\qquad
\beta_t=c_{t+1}-(2t-1)c_t.$$

For t≥1 the sign of β_t is determined by comparing r_t with (2t−1)/(2t+1), an increasing threshold. Thus in increasing t the signs run from positive to negative. If h_1≥h_0 the whole displayed list, read from high to low degree, has that order. The basis is nested. Consequently the coefficients of (x−1)F pass from nonpositive to nonnegative, which says exactly that F is unimodal. Multiplying a unimodal nonnegative polynomial by x+c, c≥0, preserves unimodality by the first-difference criterion.

**The exceptional initial sign.** If r_0<1 then r_t<1/(t+1). In particular β_t<0 for t≥2. Multiply the first-difference identity by x+2 and use P_1=(x+2)P_2. The descending nested list becomes

| Basis polynomial | Scalar |
|---|---|
| x³ P_1 | c_0 |
| x² P_1 | c_1+c_0 |
| x P_1 | c_2+c_1−2c_0 |
| P_1 | c_3−c_2−2c_1 |
| (x+2)P_t, t=3,...,b | β_t |

The fourth scalar is negative: c_2/c_1=3r_1<3/2 and c_3/c_2=5r_2<5/3 (c_3=0 at b=2). Thus c_3−c_2<(2/3)c_2<c_1. The third scalar is unrestricted, and all subsequent scalars are negative. From (x+2)P_3 up to P_1 the missing factor is x+4, so this really is a nested list. The sign argument gives unimodality of (x+2)F. Arbitrary deterministic marks and nonmarks follow by continuity since the set of unimodal sequences of fixed length is closed. For the separate assertion when h_1≥h_0 at a boundary point, if h_0>0 approximate the odds from above to preserve their sum h_1/h_0 ≥1; if h_0=0 at least one certain mark exists and its approximating odds may be made arbitrarily large. The cases b=0,1 are immediate.

**Why a general log-concavity conclusion is false.** Take b=a=4 and all four odds equal z. Ignore the common normalization by (1+z)^4. The top minor of B_4 F, at index 7, is −2(z²−48z−172). At z=100 the final triple is (189832,424,1), violating log-concavity. Without B_4 the final triple is (184844,412,1). These probabilities establish a failure of the abstract stronger assertion. They have not been realized here as a quartic unweighted branch gadget.

**All even undirected multigraphs with a feedback set of at most two vertices.** Choose terminals u,v of half-degrees a≥b. Append isolated dummy terminals as necessary; isolated vertices have one empty matching. Cut at both terminals. Every matching at the remaining vertices pairs the 2a+2b terminal ends by paths, since the remaining multigraph is a forest. Treat every direct terminal edge and each loop at a terminal as a fixed length-one path. Different tree components need not attach to both terminals. A component containing no edge or terminal ends has one empty setting and is immaterial. As the two color totals are even, the number of mixed paths is 2t; there are a−t and b−t same-color paths. By the [forest stability theorem](../../undirected/closure/forest-stability.md), t has a Poisson-binomial law under uniform independent interior matchings. Its degree is at most b; pad with deterministic zeros.

For fixed interior choices, compress the paths. On 2t cross edges alone the two labelled terminal matchings have circuit enumerator (2t−1)!! B_t(x): fix the first matching in (2t−1)!! ways, then insert each next fixed pair into the other matching. Either it closes a two-edge circuit, or it is inserted into one of the i old pairs in either of two orders, giving x+2i. This works at t=0 with both factors equal to one. Adding one compressed local loop at a vertex of current degree 2i also gives x+2i: its two stubs are paired together or inserted into one of the i old pairs in either order. Restoring the local loops at u and v therefore gives the exact conditional enumerator

$$ (2t-1)!!\,B_a(x)\prod_{i=t}^{b-1}(x+2i). $$

Its value at x=1 is (2a−1)!!(2b−1)!!, independent of t. Multiplying B_a F by the actual number of interior settings gives the full enumerator. Any vertex-free circles in a diagram shift the whole polynomial by their fixed number. This proves unimodality for disconnected as well as connected graphs, including zero, one or two nonisolated terminals. Here forest means a multigraph forest; any remaining loop or pair of parallel edges already gives a cycle and is outside the hypothesis.

In the ordinary doubled theta graph, n branches u—w_i—v have two parallel edges on each segment. The middle vertex has three pairings, two through and one capped. Thus t is binomial(n,2/3) and h_1/h_0=2n ensures even the residual F is unimodal.

**Whole-graph audit.** [The independent enumerator](check_forest_closure.py) explicitly labels all edge ends, enumerates all local perfect matchings at every vertex, and traces each whole closed circuit edge by edge. For each individual interior setting it separately traces the mixed paths and checks every coefficient against the conditional formula. Eleven diagrams cover equal and unequal degrees, an eight-valent vertex, both one-tree and several-tree interiors, strictly monochromatic components, terminal edges and loops, six mixed paths, isolated vertices, empty graphs and free circles. [Exact output](forest-closure-output.txt).
