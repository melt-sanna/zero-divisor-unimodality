# Graded width-two counterexample search

All root tests in the completed batch passed. No graded counterexample was found. The degree-17 Ohsugi–Tsuchiya example cannot be realized by any graded width-two poset, of any size.

## Exhaustive reduction

Every rank has one or two elements. Every maximal chain meets every rank, so a singleton rank splits the poset as an ordinal sum. Between two consecutive double ranks the bipartite cover graph has no isolated vertex. It has a perfect matching. Choose these matchings successively to label two rails A and B. A complete bipartite transition again splits the poset as an ordinal sum. Every remaining transition has either no extra cover (0), or one of the two cross covers (L or R). Conversely every such word describes a graded width-two poset. Singleton summands contribute 1 to W, and W multiplies over ordinal sums by using consecutive natural labels on the summands. Natural labelling does not affect W, as follows from the order-polynomial identity.

We exhausted all words up to 12 double ranks after quotienting by rail swap and reversal (duality). The 66,951 distinct W polynomials all have only real roots. This covers every graded width-two poset through 25 vertices, since no double-rank summand could contain 26 vertices. Another 200 sampled words had 16, 24, 32, 48 or 64 double ranks.

## Excursion formula

Give each rank consecutive labels, A first. An extension is a monotone path recording the two rail counts. A cross cover at index k imposes a one-sided inequality between those counts at time 2k. Decompose at visits to the diagonal. Between consecutive visits q and b a primitive excursion may be oriented on either side unless an internal cut forbids that side. Write s(q,b) for the number of permitted sides. A unit excursion has total descent weight 1+t. In a longer excursion, local peaks away from the diagonal on the chosen side are exactly the descents. Removing the first and last steps leaves a Dyck path of semilength b-q-1; its peak enumerator is t times the usual Narayana polynomial. Boundaries between excursions have no descents.

For G_b the gamma polynomial of the prefix with b double ranks, this gives G_0=1 and

    G_b = G_(b-1) + sum_(0 <= q <= b-2) s(q,b) z M_(b-q-2)(z) G_q,
    M_j(z) = sum_k binom(j,2k) Catalan(k) z^k.

Here the expression for M follows from the standard gamma expansion of the Narayana polynomial. Equivalently, G counts length-b Motzkin bridges on the integers, with horizontal steps of weight 1 and each matched up/down pair of weight z. At cut k impose the sign restriction specified by the word, allowing equality. Indeed these bridges have the same last-return recurrence. Adding a cross cover weakly decreases each gamma coefficient. The recurrence matched the independent extension DP on all 29,524 words through nine transitions. Adjacent-prefix W interlacing passed exact tests in all 29,523 nonempty words. General interlacing remains open in this calculation.

## An obstruction to inverse realization

A double-rank block of m ranks has W degree m (the all-descents-per-rank extension achieves m and the palindromic expansion above has constant gamma coefficient 1). Hence any width-two realization of a degree-17 target has exactly 17 double ranks across its blocks. With neither cuts nor restrictions the coefficient gamma_8 counts all bridges with 8 up, 8 down, 1 flat, hence is 218790. At time j, let R_j count such bridges returning to zero there. With U(m,k)=binom(m,2k)binom(2k,k), R_j=sum_k U(j,k)U(17-j,8-k). Reflection shows a one-sided cut leaves (218790+R_j)/2 bridges. An ordinal split requires a return at that cut. The maximum R_j for 1<=j<=16 equals 102960. Consequently every restricted realization has gamma_8 at most 160875. The target coefficient 3 times 4^8 = 196608 lies strictly inside the gap. This rules out decomposable realizations as well. The bound is attained with a single cross cover at cut 2 or 15.

## Purifying Stembridge's seeds

The ordinary ideal DP reproduces all 29 published nondual naturally labelled examples and detects nonreal roots in each original. For rank padding we temporarily adjoin global minimum and maximum, assign increasing integer ranks and subdivide each cover with its own unit-step chain, then remove the artificial endpoints. All 768 assignments at minimum height gave real-rooted W (31–41 vertices). Sampling one or two extra ranks tested another 300 and 321 assignments successfully; respectively 4 and 9 exceeded the ideal budget. Counts refer to assignments, without quotienting by isomorphism.

All 29 distributive lattices of ideals of those seeds passed. So did 9,077 rank selections of those lattices, including rank deletions, intervals and seeded samples. These are graded by chain extension through every retained rank. Counts across seeds may include isomorphic posets.

## Replay

Use Python with python-flint 0.9.0. From this directory run:

    python width_words.py --max 12 --samples 40
    python renewal.py 9
    python target17.py
    python padding.py --extra 0 --limit 300000
    python padding.py --extra 2 --samples 12
    python order_lattice.py 300000
    python selection.py 100

The matching text logs are checked in alongside the scripts. The generic ideal DP stores both the current ideal and the last natural label. For palindromic W with nonnegative gamma, exact Sturm counting on the square-free part of gamma suffices: each negative gamma root lifts to a reciprocal negative pair under t/(1+t)^2, and the unused degree contributes roots at -1.

## Sources

- [Stembridge's original data](https://websites.umich.edu/jrs/data/pocon/)
- [Alexandersson–Jal on the width-two ultra-log-concavity result](https://arxiv.org/abs/2410.00127)
- [Braun–Jal on real-rootedness for generalized snakes](https://arxiv.org/abs/2607.00922)

