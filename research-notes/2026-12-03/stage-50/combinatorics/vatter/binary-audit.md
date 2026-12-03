# Binary and insertion audit

I verified the central 1-run identity, the direct-limit injection, and the three-long-run proof in RESULT.md. In the insertion identity, a greedy prefix ending at the last position of u is precisely a member of the set difference counted by E(u). For an empty arm its sole prefix is the empty word and contributes 1. The difference argument isolates changed words uniquely by this prefix, since every remaining nonempty suffix fails to embed a further letter in u. For the direct-limit injection every fixed skeleton has finitely many gap coordinates. A chosen embedding provides an unbounded gap even when its middle block is unused. Coordinatewise downward closure preserves failure of unboundedness of every earlier coordinate after the chosen increment. Both degree-N leading coefficients are 1, including the two empty arms. In the three-run argument the overlap indices are correct, and the short-run tail corrections also preserve the single-peak condition. In the zero-long-run case use any actual short run for the starting word; even the empty host has a single length-zero run. I found no counterexample to either theorem.

## Four long runs, with arbitrary lengths and any number of short runs

**Transfer lemma.** Suppose the current binary host has reversed rank sequence R≥0 of degree W, and let P be the product of its factors B_a=1+z+...+z^a+z. Thus P=(1+z−z²)R+z^(W+2). If both R and P are unimodal, adjoining any new run d≥1 preserves unimodality of R.

Write t for a mode of R, m for a mode of P; coefficients outside their supports are zero. Except for a terminal negative monomial, the first difference of the new R equals

    T_k = P_k − R_(k−d−1).

Only k≤deg P requires inspection, since afterwards T≤0. In this range P_k=R_k+R_(k−1)−R_(k−2); indeed deg P≤W+1 for any nonempty run list (and for long runs deg P≤W). For k≤t, T_k≥0 by monotonicity of R. Set s=k−d−1. When s<0, T_k≥0. When s≥t and k≥t+2, T_k≤0 since R_k≤R_s and R_(k−1)≤R_(k−2). For d≥1, s≥t ensures this last k bound. The remaining region has k>t and 0≤s<t. There P_s=R_s+R_(s−1)−R_(s−2)≥R_s, so T_k≥0 whenever k≤m. Once k>m, P_k decreases weakly while R_s increases weakly up to t. The difference can change sign only from positive to negative. The discarded terminal negative monomial is beyond the support of P.

**Three-factor certificate.** For 3≤a≤b≤c write U_j=[z^j]B_a B_b. For every integer j, with y_+=max(y,0),

    U_j=(j+1)_+−(j−a)_+−(j−b)_++(j−a−b−1)_+
        +[1≤j≤a+1]+[1≤j≤b+1]+[j=2].

This expands J_a J_b+z(J_a+J_b)+z², including negative indices. The j-th difference of B_a B_b B_c is exactly V_j=U_j+U_(j−1)−U_(j−2)−U_(j−c−1). The certificate binary-audit.py asks whether there exist integers 3≤a≤b≤c and 0≤k<h≤a+b+c with V_k<0<V_h. It is a quantifier-free linear integer arithmetic satisfiability problem (only sums, ordered comparisons and if-then-else). Z3 5.4.1 returned unsat, with no bounds on the three lengths. Hence that product is unimodal. This is an SMT-based proof, not a Lean certificate.

Now take the first three long runs: their R is unimodal by RESULT.md and their P is unimodal by the certificate. The transfer lemma appends the fourth long run. The short-run lemma then appends all other runs. Thus every binary host with at most **four** runs of ones of length ≥3 has a unimodal rank distribution, without length bounds. In particular, a binary counterexample must have at least five long runs.

For more runs, the same transfer reduces the task to unimodality of the ordinary products of B factors. This is sufficient; failure of a product to be unimodal would not by itself disprove the principal-downset claim. For four factors the corresponding differences already have piecewise quadratic terms, so the linear-arithmetic certificate does not directly extend.

With the Python bindings for Z3 available, run `python stage-50/combinatorics/vatter/binary-audit.py` from the project root. The independent rerun with the Python package `z3-solver==5.4.1.0` returned:

~~~text
Z3 5.4.1
unsat
~~~
