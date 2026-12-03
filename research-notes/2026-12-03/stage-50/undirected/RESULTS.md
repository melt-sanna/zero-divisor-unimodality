# Undirected circuit partitions on cycles of parallel bundles

The undirected form of ABS Conjecture 58 counts local transition systems on distinguishable half-edges. At each vertex of degree 2d choose a perfect matching. Alternating these matches with the prescribed edge matches partitions all edges into closed trails. Each trail has no chosen starting point or orientation. Let J(x) count the systems by number of resulting circuits. [ABS, Conjecture 58](https://arxiv.org/pdf/math/0209045#page=20) · [Transition definition and polynomial normalization, §2](https://arxiv.org/pdf/2304.05299#page=12)

## An exact family obstruction

Let every edge of a simple n-cycle, n ≥ 3, have multiplicity two. The resulting polynomial is

$$J_n(x)=(x+2)^n-2^n+2^{n-1}(x+x^2).$$

Each degree-four vertex either pairs its two left stubs and its two right stubs (one choice), or connects the left stubs bijectively to the right stubs (two choices). With k ≥ 1 vertices of the first kind, each of the k cyclic intervals between successive such vertices forms exactly one circuit, including intervals of length one. This contributes the positive-degree terms of $(x+2)^n$. With no vertex of the first kind, the product of the n bijections on two strands is equally often the identity or the transposition. These cases give two or one circuits respectively.

**All these polynomials are log-concave.** Scale the coefficient of degree k by $2^{k-n}$. The positive part of the resulting sequence starts at $b_1=n+1$, $b_2=\binom n2+2$, and continues with $b_k=\binom nk$ for $k\ge 3$. Scaling by a geometric progression preserves log-concavity. At index 2 the strict inequality already holds with $\binom n2$ on the left since $\binom n2^2/\binom n3=3n(n-1)/(2(n-2))>n+1$. At index 3 for $n\ge 4$ the ratio $\binom n3^2/\binom n4$ is $\binom n2\,4(n-2)/(3(n-3))$, which exceeds $\binom n2+2$ because $\binom n2\ge 6$. All later indices inherit binomial log-concavity.

Already $J_4(x)=x(x+2)(x^2+6x+20)$ has the nonreal roots $-3\pm i\sqrt{11}$. A universal real-rootedness argument for Conjecture 58 therefore fails on a connected loopless 4-regular multigraph. Subdivision of each edge once gives the same polynomial for a simple graph, since the inserted degree-two vertex has a unique transition. This excludes every doubled cycle as a source of valleys. The source audit did not establish priority for these observations.

## Closing a distinguished vertex

Leave a vertex of degree 2d unpaired and fix all other local matchings. One obtains closed circuits away from the vertex and d paths joining its stubs in pairs. Closing the vertex contributes the rose factor $B_d(x)=x(x+2)\cdots(x+2d-2)$, independently of which pairing the paths induce. For a designated path ending at the vertex, pairing its ends together completes a circuit. Otherwise removing those ends and joining their partners gives a pairing of the reduced set with 2d−2 ways to reverse the operation. The resulting multiplier is $x+2d-2$. This proves the factorization and gives the quotient a nonnegative counting interpretation. The rose divisibility appears explicitly after equation (2.5) of Panzer and Yeats. [Rose recurrence and divisibility](https://arxiv.org/pdf/2304.05299#page=13)

If G−v is a forest (as a multigraph), every partial system has zero closed circuits. Then $J_G/B_d$ is the product of the numbers of local pairings at the remaining vertices. Thus graphs whose cycles can all be hit by a single vertex satisfy the stronger real-rootedness property.

## Unequal bundle widths

Let the cyclic widths be positive integers with the same parity. Keep the first vertex unpaired until the end and expose subsequent vertices in cyclic order. At a current vertex with incoming width r, outgoing width s and b incoming strands that still reach the first vertex, the other r−b incoming strands are paired by paths already exposed. Eliminating these $(r-b)/2$ loops produces the factor

$$\prod_{j=1}^{(r-b)/2}(x+r+s-2j).$$

Of the remaining b old stubs, t connect to outgoing stubs. The number of choices is

$$\binom bt\binom st\,t!\,(b-t-1)!!(s-t-1)!!,$$

for $0\le t\le\min(b,s)$ with both differences even, taking $(-1)!!=1$. The next state has t through strands. Old boundary stubs paired to each other remain open at the distinguished vertex. At the final closure every state receives the same rose factor. Thus the number of simultaneous states is bounded by one plus half the maximum width. No matching of the full set of boundary stubs needs to be retained.

Run <code>python stage-50/undirected/necklace.py</code> from the repository root. It checks the recurrence against explicit enumeration of every local perfect matching on six small examples and against the product of vertex matching counts at x=1 on every case. For the 700 cyclic-rotation classes of six widths from {2,4,6,8}, all coefficient sequences were log-concave. The unequal-width result is an exact evaluation algorithm and a finite test. General log-concavity for that family remains unproved.
## Thin bottlenecks with arbitrarily large neighboring bundles

**If the minimum bundle width is 1, 2 or 3, the entire circuit-partition sequence is unimodal.** This includes arbitrarily many cyclic bundles, including arbitrarily wide ones. The required parity condition is that all widths have the parity of their minimum m. The proof below also verifies real-rootedness for m=1.

Rotate so the first bundle has minimum width m. The number of through strands never increases. For m=1 only state 1 occurs. Every step has a positive scalar times a product of linear factors with nonnegative constant terms, and final closure does too. The result has only nonpositive real roots.

For m=2,3 the only possible through counts are m−2 and m. Write A and B for their current polynomials after stripping common factors, initially A=0,B=1. At a step with left and right widths r,s, strip the factor

$$ (s-1)!!\prod_{j=1}^{(r-2)/2}(x+r+s-2j)\quad(m=2),\qquad
 s!!\prod_{j=1}^{(r-3)/2}(x+r+s-2j)\quad(m=3). $$

Use the transition count above for each of the three nonzero entries. The remaining updates are

$$m=2: A'=(x+s)A+B,\quad B'=sB,$$
$$m=3: A'=(x+s+1)A+3B,\quad B'=(s-1)B.$$

At m=2 the quantity $xA+B$ multiplies by $x+s$ at every step. At m=3 the quantity $(x+2)A+3B$ multiplies by $x+s+1$. The final weights before closing the distinguished vertex are therefore

$$A+B = \frac{\prod_s(x+s)+(x-1)\prod_s s}{x}\quad(m=2),$$
$$A+B = \frac{3\prod_s(x+s+1)+(x-1)\prod_s(s-1)}{x+2}\quad(m=3).$$

Each product runs over all widths except the initially chosen minimum. The closing rose factor absorbs the displayed denominator in either case. The full polynomial is therefore the numerator times a positive scalar and a product of linear factors $x+a$, $a\ge 0$.

Divide the numerator by its positive leading product of constant factors, leaving
$$\prod_j(1+p_jx)+d(x-1).$$
Here $p_j=1/s_j, d=1$ for m=2, and $p_j=1/(s_j+1), d=\frac13\prod_j (s_j-1)/(s_j+1)$ for m=3. Thus $0<d\le 1$. If $e_k$ are elementary symmetric functions in the positive $p_j$, its coefficients are $1-d, e_1+d, e_2, e_3,\ldots$.

This sequence is unimodal. Its tail starting at $e_2$ is already log-concave by Newton's inequalities. If $1-d>e_1+d$ then $e_1<1$, whence $e_2\le e_1^2/2<e_1$ and the entire subsequent tail decreases. If $e_3>e_2$, the inequalities $3e_3\le e_1e_2$ and $e_2^2\ge(3/2)e_1e_3$ imply $e_1>3$ and $e_2>(3/2)e_1>e_1+d$. Those two inequalities follow respectively by expanding $e_1e_2$ and by Newton's inequality, with zeros appended if there are fewer than three variables. This excludes every possible strict descent followed by a strict ascent, including flats because the elementary-symmetric tail has no internal zeros and decreasing consecutive ratios. Finally multiplication by $x+a$ preserves unimodality of a nonnegative coefficient sequence: the new first differences are an a-weighted first difference plus its immediate predecessor, so at most the single boundary difference can have an undecided sign.

**A false shortcut is exposed at widths (2,8,8,8).** With m=2 the stripped numerator has coefficients $(0,704,24,1)$, with $24^2<704$. The full polynomial has a unique maximum at degree 2 and strictly satisfies every interior log-concavity inequality. Dividing it by the gcd 1157625 gives coefficients, from degree zero,

    0, 762996326400, 1209563873280, 806792331264, 304135516160,
    72925901824, 11809032448, 1333280192, 106567104, 6050160,
    242032, 6644, 116, 1

The implementation independently compares these closed forms for 768 sequences with the transfer recurrence. The argument establishes unimodality through minimum width 3 and leaves general log-concavity there, and both properties at minimum width 4 or higher, unresolved.
The targeted search <code>python stage-50/undirected/stress.py</code> checked 420 cases with two wide bundles and all other widths equal to m. The cycle lengths were 3,4,6,10,18, the baselines were 2,3,4,5,6,8,12, and the two wide widths were m+2h and m+4h for h in {10,30,80}. Every possible cyclic distance was included up to reversal. Every positive interior triple satisfied strict log-concavity. The program tests the inequality by integer multiplication and tests separately for a strict ascent after an earlier strict descent.

## Real-rootedness after deleting one vertex and inspecting the remaining cycles

Suppose deleting a vertex $v$ of degree $2d>0$ leaves a multigraph in which the simple cycles are pairwise vertex-disjoint. Loops and two-edge cycles of parallel edges count here. The graph may have arbitrarily many of these cycles. With $D_u$ denoting degrees in the original graph and $C$ ranging over those cycles, the full polynomial is
$$
 J_G(x)=B_d(x)\prod_{u\ne v}(D_u-1)!!
 \prod_C\bigl(1-p_C+p_Cx\bigr),\qquad
 p_C=\prod_{u\in V(C)}(D_u-1)^{-1}.
$$
Consequently its coefficient sequence is log-concave. Indeed a closed trail avoiding $v$ cannot use any bridge of $G-v$, since a closed walk crosses a cut an even number of times and a trail cannot repeat its only crossing edge. Removing those bridges leaves precisely the isolated cycles and isolated vertices. Each cycle produces one circuit exactly when its two prescribed half-edges are paired at every one of its vertices. Under independent uniform local matchings these events have probabilities $p_C$ and are independent, since different cycles use disjoint vertex sets. Closure at $v$ supplies the same factor $B_d$ for every partial system. All factors are linear with nonnegative coefficients, proving the claim by Newton's inequalities. A separate vertex-free loop multiplies the answer by $x$. No priority claim is made.

## An obstruction to loop-free four-valent replacement

For $2d\ge6$ labelled boundary stubs, consider any connected undirected gadget with internal vertices of degree four, allowing degree-two subdivisions. If every transition system is free of closed internal circuits, its boundary matching distribution has total variation distance at least $1-3/(2d-1)$ from the uniform matching. This bound applies to every distribution of transition choices on that fixed gadget.

Suppress degree-two subdivisions. A cycle in the internal multigraph, including a loop or parallel-edge cycle, can be made a closed circuit by pairing its two stubs at each visited vertex and filling the other pairs arbitrarily. Thus the internal graph is a tree. It has at least two four-valent vertices since there are at least six terminals. An end vertex has three boundary stubs and one internal stub. Every transition there pairs two of those three boundary stubs together. Under the uniform boundary matching, the three possible pair events are disjoint, each with probability $1/(2d-1)$. Their union proves the asserted distance bound. This excludes a direct analogue of the directed switch mixing proof which forbids internal circuits at every setting. It leaves open constructions with internal circuits, or averages over different labelled tree topologies.
