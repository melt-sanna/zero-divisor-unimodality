# Width-order transformations for undirected circuit partitions

Let a simple support graph have its edge $e$ replaced by $w_e$ distinguishable parallel edges, with all resulting vertex degrees even. Set $d_v=\frac12\sum_{e\ni v}w_e$, $B_a(x)=\prod_{j=0}^{a-1}(x+2j)$ and $B_0=1$. Write $J$ for the polynomial with coefficient of $x^k$ equal to the number of transition systems having $k$ circuits.

## One formula at every necklace width

For a cycle with widths $w_1,\ldots,w_n$ of common parity, let $m=\min_i w_i$. Then
\[
 \frac{J(x)}{\prod_v B_{d_v}(x)}
 =\sum_{\substack{0\le l\le m\\l\equiv m\bmod2}}
 h_l(x)\prod_i L_{w_i,l}(x),
 \qquad
 L_{w,l}(x)=
 \frac{w!}{2^{(w-l)/2}((w-l)/2)!\, B_{(w+l)/2}(x)} ,
\]
where $h_l(x)=\binom{x+l-1}{l}-\binom{x+l-3}{l-2}$, with the second term zero for $l<2$. This is an identity of rational functions. The normalized expression depends only on the multiset of widths. Reordering the widths in the full polynomial only replaces the product of vertex factors. In particular, any two cyclic orders with the same multiset of adjacent width sums give identical polynomials. Apparent poles of the formula must be cancelled before evaluating at a nonpositive even integer.

For an integer $x\ge3$, take independent standard Gaussian vectors $Z_v$ in $\mathbb R^x$. Expand $\mathbb E\prod_{uv}(Z_u\cdot Z_v)^{w_{uv}}$ into coordinate labels. Wick pairings pair half-edges at each vertex. The free choice of a common label on each circuit gives this expectation exactly $J(x)$. Writing each vector in polar form yields its radial moment $\mathbb E\|Z_v\|^{2d_v}=B_{d_v}(x)$. The remaining integral uses independent points uniformly distributed on the unit sphere. This Gaussian vector model is standard. [Panzer and Yeats, Section 2.1](https://arxiv.org/pdf/2304.05299#page=16)

A bundle of width $w$ now gives the finite-rank integral operator $T_w$ with kernel $(u\cdot v)^w$ and uniform probability measure. For a homogeneous harmonic polynomial $H_l$ of degree $l$, Wick expansion of $\mathbb E[(u\cdot Z)^w H_l(Z)]$ pairs every index of the symmetric coefficient tensor of $H_l$ to a different linear factor, since any contraction of two of its indices is zero. The resulting coefficient is $(w)_l(w-l-1)!!$, times $H_l(u)$ for $\|u\|=1$, with $(w)_l$ the falling factorial and $(-1)!!=1$. It vanishes if $w<l$ or the parities differ. Dividing by the common radial moment $B_{(w+l)/2}$ in the nonzero case gives precisely $L_{w,l}$. Homogeneous degree-$w$ polynomials on the sphere decompose into the harmonic degrees $w,w-2,\ldots$, each of dimension $h_l(x)$. The image of $T_w$ is contained in those restrictions. The necklace integral is the trace of the product of the operators, so the displayed result follows. Infinitely many integer dimensions imply the rational identity. [Harmonic decomposition and dimensions, Appendix A](https://arxiv.org/pdf/1101.2380#page=33)

## Transformations beyond a single necklace

Along any path in the support graph whose internal vertices have support degree two, permuting its bundle widths preserves the normalized sphere integral with the endpoint vectors held fixed. Indeed its kernel is a product of the commuting $T_w$. This rule also applies when the two endpoints are identified. The graph outside the path can be arbitrary. The full $J$ changes only through its explicit vertex factors. A permutation must keep the resulting graph Eulerian, as holds for a path of widths of a common parity. The conclusion also applies simultaneously on the branches of a theta graph.

For an arbitrary tree support, all widths are even by cutting at each edge. Integrating a leaf against its parent gives the constant $L_{w,0}=(w-1)!!/B_{w/2}(x)$, so
\[
 J(x)=\left(\prod_e(w_e-1)!!\right)
       \frac{\prod_v B_{d_v}(x)}{\prod_e B_{w_e/2}(x)} .
\]
Root the tree anywhere and match every denominator with its child vertex factor. Each ratio is a product of linear factors $x+2j$ with $j\ge0$. Thus even arbitrarily branching, arbitrarily thick parallel trees have only nonpositive real roots and log-concave coefficients.

The raw normalized necklace expression is rational and its summands need not have nonnegative polynomial coefficients. The spectral formula and reordering identity alone do not settle unimodality for minimum width four or larger. No priority claim is made.

## Consequences for branching cactus supports

At a vertex shared by two edge-disjoint Eulerian graphs with no other intersection, integrating out all other unit vectors in either graph gives a constant conditional on that vertex vector, by rotation invariance. Their normalized sphere integrals therefore multiply. If their degrees at that vertex are $2a,2b$, this gives the vertex sum identity
\[
 J_{G\vee H}=J_G J_H\frac{B_{a+b}}{B_a B_b}.
\]
In particular, arbitrary vertex sums of real-rooted Eulerian graphs remain real-rooted. The left side is a polynomial, and all zeros of its numerator are nonpositive real if this holds for both input polynomials. Repeated use covers any tree of such blocks. On a cactus support this proves real-rootedness whenever every cycle has a minimum-width-one bundle and all bridges have even width. The cactus may branch at shared vertices. Each individual cycle then has only harmonic degree one in the formula above, so its polynomial is a quotient of products of nonpositive-rooted linear factors. Even parallel bundles also satisfy this property by the tree formula.

If the support has a single cycle, arbitrary even-width trees can be attached at any of its vertices while preserving unimodality whenever the cycle itself has unimodal coefficients. Attaching a leaf bundle of width $2b$ at a vertex of prior degree $2a$ multiplies $J$ by $(2b-1)!! B_{a+b}/B_a$, a product of linear factors with nonnegative coefficients. Grow the trees one edge at a time. This proves unimodality on the resulting graph for cycle minimum widths one, two and three.

## Exact reduction of thick paths with a unit bottleneck

Let an arbitrary Eulerian graph $H$ have its edges replaced by internally disjoint paths. On each path use positive odd bundle widths with at least one unit-width bundle, and call the resulting graph $G$. For every such path $P$ the spherical operator for its bundles is $c_P T_1$, where
\[
 c_P=x\prod_{w\in P} L_{w,1}(x).
\]
Indeed $T_1$ vanishes outside the degree-one harmonics and has eigenvalue $1/x$ there. Applying this equality with both endpoint vectors held fixed, followed by integration, yields
\[
 J_G =
 J_H\,
 \frac{\prod_{v\in G}B_{\deg_G(v)/2}}
      {\prod_{v\in H}B_{\deg_H(v)/2}}
 \prod_P c_P.
\]
The multiplier is in fact a polynomial times a positive constant. On each path choose one unit bundle as the pivot. Its denominator $B_1=x$ cancels the displayed $x$ in $c_P$. Assign every other bundle $w$ to its internal endpoint nearer to the pivot. This bijects the remaining bundles with the internal vertices on that path. At the assigned vertex, the adjacent width $w'$ is at least one, so its rose factor $B_{(w+w')/2}$ contains the denominator $B_{(w+1)/2}$. At each original vertex the degree only increases, so its new rose factor contains its old one. After cancellation only factors $x+2j$ with $j\ge0$ remain.

Thus the two polynomials have the same multiset of nonreal zeros, with multiplicities, and every unimodal $H$ gives a unimodal $G$. Multiplication by $x+a$, $a\ge0$, preserves unimodality because each new consecutive difference is a nonnegative linear combination of two neighboring old differences, with only one possible mixed-sign position. Any counterexample in this entire expanded family therefore descends to an unexpanded counterexample on $H$. The argument applies to graphs of arbitrary cycle rank and to parallel edges of the initial graph. For a loop the endpoints of the path are identified. Isolated vertices can be omitted.

There is also a fully combinatorial local proof of the unimodality reduction. Given consecutive widths $1,w=2b+1$, smooth their intervening vertex first. Every one of its $w!!$ local matchings sends the unit edge onward along one of the $w$ edges and pairs the others into $b$ loops at the far endpoint. Up to relabelling the remaining edges, each matching yields the same smaller graph with $b$ added loops. If the far endpoint has degree $2a$ in the smaller graph without those loops, adjoining the loops multiplies its polynomial by $B_{a+b}/B_a$. This is the single-loop recurrence of Panzer and Yeats applied $b$ times in the normalization $J=x\,m(x+2)$. Thus the local multiplier is exactly $w!!\prod_{j=0}^{b-1}(x+2a+2j)$. The surviving edge still has width one, so repeat on both sides of the pivot. [Panzer and Yeats, Lemma 2.3](https://arxiv.org/pdf/2304.05299#page=13)
