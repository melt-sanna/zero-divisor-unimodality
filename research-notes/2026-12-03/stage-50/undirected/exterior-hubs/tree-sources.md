# Tree percolation with independent bad marks: literature check

Checked 2026-12-02. Let T have vertex set V and independently retained tree edges and independently bad-marked vertices. Let X be the number of retained-edge components with no bad mark. Adjoin a root joined independently to each vertex when that vertex is bad. For the resulting fan-over-tree graph G and sampled edges A, X = k(V(G),A) - 1 = |V| - r_M(A), where M is the graphic matroid. The probability generating function is

P(t) = t^(-1) Σ_A t^{k(A)} ∏_{e∈A}p_e ∏_{e∉A}(1-p_e).

For 0<p_e<1 this is t^(-1) (∏_e(1-p_e)) Z_G(t,{p_e/(1-p_e)}), the multivariate random-cluster polynomial. Boundary probabilities follow directly or by continuity. Thus the question is coefficient shape *in cluster fugacity t*, or equivalently the rank distribution of an independently sampled set, with possible nonuniform p_e.

## What the primary theorems do and do not show

- Brändén and Huh, [Lorentzian polynomials](https://annals.math.princeton.edu/wp-content/uploads/annals-v192-n3-p04-s.pdf), §4, prove the homogenized multivariate Tutte polynomial is Lorentzian for each fixed 0<q≤1, with variables recording edge inclusion. Their [Hodge–Riemann relations for the Potts model](https://web.math.princeton.edu/~huh/HRPottsModel.pdf), Theorem 1, makes the variables and rank weighting explicit: Σ_A q^{-r(A)} ∏_{e∈A}w_e, with q fixed. Consequences for coefficient sequences in edge-set cardinality |A| are not automatically consequences for the distribution of r(A), or k(A), when q is the polynomial variable. Mason's theorem counts independent sets by size and likewise does not directly count all edge sets by their rank.
- Full Tutte rank-nullity polynomial T_M(x,y) records both rank and excess; along uniform p, the desired coefficients use Σ_A v^{|A|} t^{r(M)-r(A)}, equivalently a substitution relating x and y. This is not merely an ordinary row/column of Tutte coefficients. Nonuniform p requires the multivariate form. A related but different negative result is [Ferroni and Schröter, Valuative invariants for large classes of matroids](https://doi.org/10.1112/jlms.12984), Corollary 7.22: T_M(x+1,x+1) can fail log-concavity. It does not settle this t-distribution or the fan-over-tree subclass.
- [Sokal, The multivariate Tutte polynomial (alias Potts model) for graphs and matroids](https://arxiv.org/abs/math/0503607) is a primary reference for the partition-function formulation and distinction between q and edge weights. General statements about zeros in edge weight or chromatic-polynomial coefficients should not be imported into zeros in q.

## Status

Focused searches found no applicable theorem proving real-rootedness, log-concavity or unimodality for this precise fan-over-tree model with independently sampled nonuniform edges, and found no counterexample. This is not an exhaustive literature review or a claim that such a theorem is open. General matroid Lorentzian theorems above do not, by themselves, establish it. Any conjecture should explicitly specify uniform versus variable edge/mark probabilities and count the root component correctly.
