# Independent audit of the fixed-length theorem

I checked the version of fixed-length.md containing both the two-head decomposition and the compactness argument. I found no invalid inequality or misuse of uniformity. In particular:

* Lemma 2.2 of Zhang–Zhang explicitly gives the odd-N middle step up to ceil(N/2). The greedy-box upper midpoint bound gives nonincrease from floor((N+n)/2). Concavity need only compare successive still-undetermined differences; the first comparison is at ceil(N/2)+2. With H+K=T+n−3 the floor at the upper endpoint gives H+K+1 exactly.
* Re-expansion at the two selected maxima gives precisely the stated Q_H and Q_K, including all three empty-arm cases. The injection at an infinite peak uniquely distinguishes adding a one from increasing the first failed letter. Skipping a large letter inside an omitted-macro box can produce a large interval lower endpoint, but the proof bounds these boxes by absolute values of truncated binomials, without requiring their interval lower endpoints to be small.
* With m fixed and ≥4 the scaled truncated binomial has continuous limit at every knot because m−3≥1. For all-macro boxes, every skipped macro-free gap consists exclusively of micro positions. The sum of the chosen small letters and the sum of the skipped gap maxima are bounded by twice the total micro weight; the additional m one-units cost ≤n. This bound is independent of box, tuple, and central index. Full length contributes exactly the product of the micro widths in assignments, even if one or all widths equal 1. Omitted-macro boxes with 0,1,2 large intervals contribute a bounded number per coefficient after two differences. Constants depending on the selected subsequence are harmless in disproving the existence of an unbounded sequence of counterexamples.
* For strict negativity of curvature, let widths a≥b be the largest two, s the residual mass, and c its largest width. One has (a−b)/2<s/2 thanks to 2a<1. The second evaluation point (a+b)/2 exceeds the plateau radius since c≤b and (a+b)/2>b/2. If it reaches or passes the support endpoint, the positive first evaluation already gives strictness. The borderline m=4 has a convolution of just two remaining intervals; its continuous trapezoid gives the same result. The ordering of tied macro widths has no effect.

## Bonus: an effective (very inefficient) threshold algorithm

The compactness proof can be made constructive in the computability sense; no numerical threshold is claimed here. The following specifies a terminating procedure using quantifier elimination over real closed fields and dyadic rational searches. Fix n≥4. Discard the exactly settled two-head regime. Normalize parts by N, in decreasing order p_1≥...≥p_n. For N≥100 n² we have

    p_1+p_2 ≤ 1/2+n/(2N),  p_1 ≤ 1/2−1/(4n),  p_4 ≥ 1/(8n).

Indeed p_2≥(1−p_1)/(n−1) yields the second bound, and (n−3)p_4≥1−p_1−p_2−p_3 with p_3≤(p_1+p_2)/2 yields the third.

Start with τ_4=1/(8n). At each m=4,...,n the first m coordinates are ≥τ_m. Consider normalized macro-width vectors λ of length m with sum 1, coordinates ≥τ_m, and maximum at most 1/2−1/(8n). This is a rational compact polytope. For d=m−3 define

    K_d(x,t) = product(x+j t : 1≤j≤d)/d! if x≥0, else 0.

For central position y, translation b, and interval widths l_i, put

    U(y,b,l,t) = Σ_J (−1)^|J| K_d(y−b−Σ_{j in J} l_j,t).

At t=0,y=1/2,b=0,l=λ, strict negativity was proved above. As (x,t)→(x0,0), K_d(x,t)→(max(x0,0))^d/d!, including x0=0. By compactness, some rational η_m,β_m>0 give the following uniform certificate for every λ in the polytope:

    |y−1/2|, |b|, max_i|l_i−λ_i|, t ≤ η_m, t≥0  imply  U≤−β_m.

Search dyadics (both may decrease together) and test this rational semialgebraic sentence by real quantifier elimination. The search terminates. Set ε_m=min(η_m/32,1/(32n),1/8), and τ_(m+1)=ε_m/n. If p_(m+1)>τ_(m+1), continue; otherwise the omitted mass is ≤ε_m. At m=n that mass is zero and the procedure always stops in some certified layer. All constants can be computed before examining any particular host.

In the stopping layer write S for the sum of actual macro widths, so S≥(1−ε_m)N. Normalize macros by S. The resulting λ_i≥τ_m and their maximum is ≤(1/2−1/(4n))/(1−1/(32n)) < 1/2−1/(8n), as required. For all-macro boxes use y=k/S, b=total shift/S, l_i=integer interval width/S, t=1/S. If N≥32n/η_m, the displayed perturbation bounds hold: |k−N/2|≤n and N−S≤ε_m N; the translation is at most 2ε_m N+n, and each width differs from its macro part by at most ε_m N+n. The exact scaled second difference equals U, so the full-length box supplies at least β_m S^(m−3) times the product A of micro widths in negative magnitude, all other complete-macro boxes contributing nonpositively.

For the absolute contribution of all incomplete-macro boxes combined, 8^n A N^(m−4) suffices when N≥n. There are ≤2^n boxes, ≤A assignments each, ≤2^n binomial terms per assignment, and each nonzero truncated binomial of degree j−3≤m−4 is at most (2N)^(m−4). For j≤2 use the bounded coefficient of the numerator times (1−x)^(2−j), at most 4. The same 8^n bound covers those cases. Since S≥N/2, it suffices to take

    N > max(100 n², max_(4≤m≤n) [32n/η_m], max_(4≤m≤n) [16^n/β_m]).

The floor plus one is a computable threshold depending solely on n. This scheme provides neither practical values nor a claim that the remaining finite searches have been performed.
