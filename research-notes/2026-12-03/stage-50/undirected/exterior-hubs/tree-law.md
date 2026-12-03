# Clean components on marked percolation trees

A star has a unimodal clean-component count for **every number of leaves**, every center cleanliness probability in [0,1], and arbitrary leaf cleanliness probabilities in {1} union [0,1/3]. In particular this covers all realizable circle probabilities 3^(-a). The result below concerns the internal count before closure. Multiplying by the one-hub rose factor preserves unimodality because that factor is a product of nonnegative linear factors.

Write x for the variable and let the edge-merge probability be 2/3. For a leaf of cleanliness p_i, the probability generating polynomial for a clean isolated leaf is A_i=(3-p_i+p_i x)/3. Imposing additionally that the leaf cannot dirty the center component gives the unnormalized polynomial P_i=(1+p_i+p_i x)/3. Thus with A=product A_i, P=p_center product P_i, the full internal polynomial is F=A-P+xP. Any p_i=1 contributes a common linear factor, which preserves unimodality by the single sign change of first differences. Drop these leaves. Continuity handles p_i=0, so take 0<p_i<=1/3 for the remaining n leaves.

**Right tail.** A-P is a nonnegative sum of products of at most n such linear factors: telescope the product difference using A_i-P_i=2(1-p_i)/3, and include the center-dirty term. Every slope-to-constant ratio is at most 1/4. In a product of d<=n factors with these odds, the ratio of coefficient k to coefficient k-1 is at most (d-k+1)/(4k), by marking one of the k chosen factors. Thus every term of A-P and of xP is nonincreasing from k to k+1 for k>=(n+1)/5. For n<=4 this proves unimodality. The case n=0 is immediate.

**Remaining indices.** Let m=floor(n/5). Write A_k and P_k for coefficients, r_k=A_(k+1)/A_k, u_k=P_k/A_k. Every term contributing to degree k has n-k constant factors, whose P_i/A_i ratios are (1+p_i)/(3-p_i)<=1/2. Hence u_k<=2^(-(n-k)). Put E=2^(-(n-m-1)). For 0<=k<=m the neighboring u values are bounded by E. Newton's inequalities for A (all roots real negative) give r_(k+1)<=r_k (k+1)/(k+2). Now

    (F_(k+1)-F_k)/A_k = r_k-1 + 2u_k -r_k u_(k+1)-u_(k-1)/r_(k-1),

with the final term absent at k=0. A positive difference implies r_k>L=1-2E. A negative difference implies r_k<U=(1+E)/(1-E): if r_k>=1, use r_(k-1)>=1 in the displayed formula; if r_k<1 this holds directly. For n>=5 and m>=1, (4m+3)E<=1 because E<=2^(1-4m). This implies mU/(m+1)<=L by expansion. Thus if index k has a negative difference, every j with k<j<=m satisfies r_j<=m r_k/(m+1)<L. It cannot have a positive difference. Combined with the tail result this proves unimodality.

**Arbitrary trees.** Keep (a,b), the polynomials counting completed clean components outside the distinguished root component, separated by whether the latter is clean or dirty. Initialize a=p, b=1-p. At attachment of a child with state (c,d), omitting the common edge normalization of three, update by

    a' = a [(2+x)c+d]
    b' = b [(2+x)c+3d]+2ad.

Closure is xa+b. The accompanying fixed-seed test uses unnormalized integer leaf weights, checks a,b and xa+b on 20,000 random recursive trees, and finds all three log-concave in that sample. A deterministic star disproves general log-concavity. Take six leaves with cleanliness 1/27 and a clean center. Each leaf ring has three private quartic vertices, each carrying two external stubs. Enumerating whether a leaf joins the center and whether any private vertex breaks its ring gives the integer histogram \((x+80)^6+(x-1)(x+28)^6\). At degrees 2,3,4 it has coefficients 708442368, 19020800, 523280, so the middle square minus the product of its neighbors equals −8922889687040. All coefficients decrease, in agreement with the proved unimodality. [Integer calculation and small-graph path tracing](star-obstruction.py) · [Output](star-output.txt). General trees are still open here; see the [fixed-arm](tree-law-arms.md) and [bounded-mark](tree-law-sparse.md) results.
