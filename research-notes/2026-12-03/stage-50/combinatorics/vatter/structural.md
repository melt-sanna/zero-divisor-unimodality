# A terminal rank bound and an obstruction to weighted-slope induction

Let w = X M Y, with M a largest part, S = wt(X)+wt(Y), N = S+M. Both arms can be empty, nonmonotone, or have ties with M. Write A=F_X, B=F_Y, P=AB, and p_i=[z^i]P, extending coefficients by zero.

**Theorem.** If M<S then the entire sequence from rank S through N is weakly decreasing. For every host, the rank sequence is unimodal whenever M ≥ S−3. There is no bound on the number of descents, number of parts, or either arm's maximum other than being at most M.

**Proof.** Write Δf_k=f_k−f_{k−1}. The maximum decomposition in Zhang–Zhang, Lemma 2.1, gives

    Δf_k = z^k(A+B) + 2p_{k−1}−p_k−p_{k−M−1}.

Consequently Δf_k=−p_{k−M−1}≤0 for k≥S+2. At k=S+1, if both arms are nonempty, Δf_{S+1}=2−p_{S−M}. For 1≤d≤S−1, at least two decompositions d=i+j lie in the rectangle 0≤i≤wt(X), 0≤j≤wt(Y). Each gives a positive contribution to p_d since each arm has a subword of every feasible weight. Thus Δf_{S+1}≤0 when M<S. For exactly one nonempty arm, F_w=1+(z+⋯+z^M)P, so Δf_{S+1}=1−p_{S−M}≤0 in the same range. This establishes the terminal bound.

By the hereditary-pattern inequality (Zhang–Zhang, Lemma 2.2), ranks weakly increase through ceil(N/2). If S−3≤M<S, this is at least S−1, and the terminal bound applies from S: only the step from S−1 to S could have either sign. If M=S, ranks increase through S and decrease from S+1, again with at most one undetermined step. For M>S, ceil(N/2)≥S+1 so the two certified ranges already overlap. This proves the theorem. The exact tail also gives f_k = ∑_{j=k−M}^S p_j at k≥S+1 (empty sum zero), by summing differences from the right. In particular a counterexample must have M≤S−4 and contain a negative difference followed by a positive difference strictly after ceil(N/2) and at ranks at most S.

This proof uses the published maximum decomposition and first-half bound. The arbitrary-arm dominance corollary covers, for example, arbitrarily long alternating arms at a sufficiently large peak, outside the one-descent and bitonic hypotheses. A first-publication claim has not been established. [Zhang–Zhang, Lemmas 2.1–2.2 and Theorem 1.1](https://arxiv.org/html/2611.28619v2) · [Vatter, Conjecture 2.6](https://dmtcs.episciences.org/en/articles/17543/download)

## Failure of the proposed propagation for an arbitrary arm

Take X=(1^18,4,2,1,3,3,2,1,3,1) and Y=(1), and let p be the **reversed** coefficient vector of F_X F_Y in this section. For u_j=max(p_j−p_{j−1},0), p_{−1}=0, the positive entries, starting at zero and followed exclusively by zeros, are

    1,10,49,157,367,660,938,1064,960,677,361,139,38,11,6,3,2,1.

The first maximum of 2^j u_j occurs at j=10. Yet u_13=11 < 6+3+2+1=12, the sum of all subsequent positive differences. Thus even the *tail-sum consequence* of Proposition 5.18 fails for two nonempty general arms, one of which is a singleton. They are permissible arms for a strict peak M=5. Concretely p_{13+5}−p_13=12>u_13 since p_13=5432 and p_18=5444. Thus the actual finite window, as well as the bound by all later gains, fails this comparison.

The script checks the displayed data by two separate recurrences: the published maximum decomposition and a first-letter greedy recursion assigning each next letter to its earliest admissible host position. Up through weight 14 it also checks the terminal bound for every word to which it applies and unimodality for 4,222 dominant-peak words. [Exact script](structural_check.py)


## Removing a small single-part arm in a minimal counterexample

Suppose F_X is unimodal, M is at least every part of X, and Y has interval polynomial B=1+⋯+z^b with 1≤b≤min(M,3). Then F_{X M Y} is unimodal. This gives a hereditary reduction for unrestricted X; in particular a shortest counterexample cannot have an exposed maximum with a single part of size at most three on one side. An exposed maximum here means the indicated largest part, with that singleton constituting the entire arm on the chosen side. The case of an empty arm follows directly from the append formula and convolution by an interval.

Indeed, write F=B+A K with K=1+(S_M−1)B. Its coefficients vanish at ranks zero and one. For 2≤k≤b they equal k−1. At k=b+1 they equal min(M,b+1). From there they form the plateau and decreasing tail of the ordinary interval product S_M B. For b≤3 this sequence is log-concave: the only possible offending inequality is at k=b, where (b−1)^2 ≥ (b−2)min(M,b+1) for b=2,3. For b=1 its nonzero coefficients consist of a plateau and final one, or just one when M=1. At b+1 the sequence reaches a maximum of the interval product, so that junction is log-concave as well. Discrete strong unimodality therefore makes A K unimodal. From degree zero through b the sum A K+B increases weakly; at b+1 the coefficient of B drops by one but K_{b+1}−K_b≥1 and K is nondecreasing up to that index, so the change of A K compensates. Above b+1 the sums agree with A K. The same calculation proves the hereditary reduction for every b=M, with arbitrary b, because the problematic inequality becomes (b−1)^2≥(b−2)b.

The restriction on the kernel argument is genuine: for M>b≥4 one has K_{b−1}=b−2, K_b=b−1 and K_{b+1}=b+1, violating log-concavity. Thus convolution with this relative kernel cannot preserve unimodality of every conceivable input polynomial, though ideal rank polynomials are a more restricted class.
