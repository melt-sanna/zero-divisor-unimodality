# Inverse Z after deleting one projective point

For every prime power (q) and rank r ≥ 2, the coefficient sequence of the inverse Z polynomial of a one-point deletion of (PG(r-1,q)) is positive and strictly log-concave. In fact, its termwise ratio to the coefficient sequence of the undeleted geometry is strictly concave.

Write (u=1/q), (G(r,k)={r\brack k}_u), and (P_r=Y_{PG(r-1,q)}), with (P_0=1). The flat formula gives ([t^k]P_r=q^{\binom r2}G(r,k)): a flat of corank (k) contributes the two absolute Möbius numbers of the complementary projective intervals, since inverse KL is constant on a projective geometry. By the inverse Z deletion theorem, for the deleted matroid (D),

\[
Y_D=P_r-(1+t)P_{r-1}+[r-1]_q tP_{r-2}.
\]

Indeed, among flats through the point only lines contribute a nonzero leading KL invariant, equal to one. There are ([r-1]_q=(q^{r-1}-1)/(q-1)) such lines. This is the same flat classification as for Proposition 4.4 in [Braden–Ferroni–Matherne–Nepal, Sections 3 and 4.3](https://arxiv.org/pdf/2510.01086).

Put (s_k=u^k+u^{r-k}). Dividing the recurrence coefficientwise by ([t^k]P_r) yields

\[
R_k=1+\frac{u^{r-1}}{(1-u)(1-u^r)}
\left(-1+2u+u^r-u s_k\right).
\]

To check this, the two adjacent rank-((r-1)) Gaussian coefficients divided by (G(r,k)) sum to ((2-s_k)/(1-u^r)). The rank-((r-2)) coefficient divided by (G(r,k)) equals ((1+u^r-s_k)/((1-u^r)(1-u^{r-1}))), including the endpoints. Since (s_k) is strictly convex, (R_k) is strictly concave with minimum (R_0=R_r=1-u^{r-1}>0). The Gaussian sequence is strictly log-concave, as its successive ratio ((1-u^{r-k})/(1-u^{k+1})) decreases. The product of the two positive log-concave sequences is strictly log-concave.

## Actual rank-19 normalized inverse-KL counterexample

Theorem 5.3 of the same paper specifies the **dual of a rank-two parallel-class matroid** with class sizes (4,4,4,3,3,3). Its inverse Z coefficients through degree nine are

    163, 3078, 27513, 154717, 613548, 1822689, 4205460, 7709364, 11389626, 13744874

The remaining ten reverse this list. The smallest interior log-concavity difference is 4,989,465. The accompanying compute.py uses the flat sum and palindromicity. For a complement of size (m) occupying at least two classes, the restriction to the flat is free and the contraction's absolute Möbius number is (1-m+#\{\text{cross-class pairs}\}), by dual Tutte evaluation at ((0,1)). For a complement within a single class, the Möbius number is (m-1) and the restriction is the circuit on the other classes plus coloops. The empty complement is the unknown top inverse-KL term, whose strict degree bound leaves the high half unchanged. Reflecting the high half and subtracting all proper-flat terms independently reproduces all ten published inverse-KL coefficients.
