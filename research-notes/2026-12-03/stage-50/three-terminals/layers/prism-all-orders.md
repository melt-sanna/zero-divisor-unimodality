# All doubled-rung prism closures are unimodal at every length

Make the two-rail chain with n doubled rungs. At both sides allow any matching of its four loose ends, including the crossed (Möbius) closure. No such closure has a secondary peak, at any n ≥ 1. This also covers any interchanges of the two rails at intermediate seams.

**Three exact formulas.** A rung is a rotated two-vertex doubled-edge segment of signature (x+4,2,2), up to rail interchange. This follows by composing two single (1,1,1) vertices, then permuting their ports so the doubled edge is a rung. For a signature (a,b,c), its three scalar expressions a+b+xc, a+b and a−b are multiplicative under concatenation by the four-port composition rule. For one rung these are 6+3x, 6+x and 2+x. Write their nth powers as D,B,C. Closing the two left ends and the two right ends gives xD. The two other closures have polynomials

$$F_s=D-B+\tfrac12 x(B-s C)+\tfrac12 x^2(B+s C),\qquad s=1,-1.$$

This follows by writing the final signature as ((B+C)/2,(B−C)/2,(D−B)/x), then weighting the type matched by the closure by x² and the other types by x. A rail interchange swaps the sign of C. The cap closure has binomial coefficients times geometric factors, hence is unimodal.

**Low degrees, n ≥ 512.** Write b_k=[x^k]B and c_k=[x^k]C, with zero coefficients outside the support. The first summand D−B has coefficients (3^k−1)b_k. The other two summands are shifts of b_j ± c_j, up to a factor 1/2. All these component sequences increase weakly from k to k+1 for k ≤ floor(n/8). Indeed b_{j+1}/b_j=(n−j)/(6(j+1)) ≥ 7n/(6n+48) > 1.14 for 0 ≤ j ≤ floor(n/8), and c_j/b_j=3^{−(n−j)}. For either sign the extra successive factor from 1±3^{−(n−j)} is at least (1−3^{1−(n−j)})/(1+3^{−(n−j)}) > 0.99, since n−j ≥ 448. Initial zero entries for the shifted rows cause no issue.

**Middle and high degrees.** Put d_k=3^k b_k. For 0 ≤ k ≤ n, b_{k−1} ≤ 6n b_k and b_{k−2} ≤ 36n² b_k by the consecutive binomial ratio. Also 0 ≤ c_j ≤ b_j. Therefore for either sign

$$|[x^k]F_s-d_k|\le (1+6n+36n^2)b_k <44(n+1)^2 3^{-k}d_k.$$

For k ≥ floor(n/8), the relative error is less than 1/(10(n+1)). To see this, write n=512+8q+h with 0 ≤ h ≤ 7. Then 3^{64+q} > 440(521+8q)^3, by the direct check at q=0 and the fact that increasing q multiplies the left side by three and the right side by less than three. If consecutive d_k,d_{k+1} differ, their absolute difference divided by their sum is

$$\frac{|n-3k-2|}{n+k+2}\ge\frac1{2(n+1)}.$$

Consequently every strict rise or fall of D in this interval persists in F_s. D is binomial and has at most one adjacent equality at its mode, where either comparison still gives a unimodal sequence. At k=n the coefficient exceeds half of 3^n. The last two coefficients are (4n,1) for s=1 and (2n+1,0) for s=−1, respectively, so the descent continues. For n ≤ 511, [the finite integer check](prism_closures.py) verifies every coefficient for both signs by multiplying out the three binomials. This completes the proof for the whole family. The straight prism can lose log-concavity arbitrarily strongly in its tail, as in [the prism calculation](../../undirected/prism.py); the stronger failure does not produce a valley even after twisting its closure.
