# A size-independent six-terminal minor bound on three-strand strips

Group ports by the two ends of the strip. Let Q=(q_ij) be the 3 by 3 one-through weight matrix, P the total weight of the six permutation diagrams, and W=P+sum Q. For any word of two-strand switches in arbitrary order on three strands, with arbitrary nonnegative I,S,E weights, every 2 by 2 minor of Q has absolute value at most 7 P W. Thus after normalizing W=1 every minor is O(P), uniformly over lengths, positions, and weights, including ordinary four-terminal gadget substitutions. This conclusion concerns this specified terminal partition.

**Representation.** Write R for the weighted sum of the permutation matrices of the three-through diagrams (rows input, columns output), K=J-I for the 3 by 3 matrix of off-diagonal ones, and M=R+QK. Both R and M are multiplicative under concatenation. In fact Q for two concatenated strips equals R1 Q2 + Q1 R2 + Q1 K Q2. The last term uses that two one-through diagrams compose without a closed loop exactly when their internal free labels differ. K commutes with permutations, proving the representation formula. P also multiplies.

**Exterior square.** Use the signed cofactor matrix C(X), so C(XY)=C(X)C(Y) even for singular matrices. For a single switch of weights a,b,c and spectator 3 the matrices are

    M = [[a,b,0],[b,a,0],[c,c,a+b]]
    C(M) = [[a(a+b),-b(a+b),(b-a)c],[-b(a+b),a(a+b),(b-a)c],[0,0,a²-b²]].

Thus |C(M)| <= (a+b) M^T entrywise. Moreover M^T=K M K^(-1), as K R=R K and the single-gate Q is symmetric. Both identities respect relabeling. Multiplication and the entrywise triangle inequality now give |C(M_word)| <= P K M_word K^(-1). The intertwining identity is used on each factor separately, so the order is preserved. As K^(-1)=J/2-I, every entry on the right has absolute value at most P(sum M)/2 = P(3P+2 sum Q)/2 <= 1.5 P W.

**Recovering the desired matrix.** Every entry of R is at most P and every entry of M is at most W. In expanding a 2 by 2 minor of M-R the four mixed products have absolute sum at most 4PW. The determinant of the nonnegative 2 by 2 block of R has absolute value at most P². Hence |C(M-R)| is bounded entrywise by 6.5 PW. Since Q=(M-R)K^(-1) and C(K^(-1))=K/2 has column sums 1, the same bound applies to |C(Q)|. This proves in particular the announced constant 7.

**The linear order is sharp for actual ordinary networks.** Use two successive switches of weights (a,b,c)=(1,1,k), with spectators 1 and 2 respectively. This triple is realized by taking k ordinary quartic vertices in a two-wire chain and assigning the high-weight matching to E by permuting the four free ports. Indeed the raw two-wire chain (I+S+E)^k has coefficients 2^(k-1)(1,1,k) under the zero-loop rule. The common scale cancels. For spectator i use R_i=I+the transposition of the other two sites. In the two-gate composition,
Q=k e1 e1^T R2 + k R1 e2 e2^T + k² e1 e2^T.
Its only nonzero entries are q11=k, q13=k, q22=k, q32=k, q12=k². Thus one minor equals k², P=4, W=(k+2)², and the normalized minor divided by the normalized three-through probability tends to 1/4. This rules out any o(P) bound even in the ordinary class.

**Scope.** This calculation eliminates arbitrary repeated heterogeneous three-strand switch words as a route to unbounded minor/P. For a six-terminal core admitting no such decomposition, the gate cofactor estimate is an extra condition. The argument does not settle the original six-terminal inequality on those cores.
