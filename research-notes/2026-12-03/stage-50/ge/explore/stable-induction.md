# Six-terminal stability and all deterministic wire checks are insufficient

Two independent exact certificates settle this proposed implication in the negative. Positive signatures here are abstract matching measures.

## The positive integer table already works

Take the weights (1,12,1,5,5,85,5,8,9,5,2,9,1,8,4) in lexicographic matching order. All 15 wire closures lie strictly in S and the vertex on 0,1,2 yields (214,84,62) strictly outside, as shown in [the integer certificate](induction.md).

For its multiaffine polynomial H, each Rayleigh difference is a homogeneous quartic in the four remaining variables. Let z be the six squarefree pair monomials in these variables, in lexicographic order. For every one of the fifteen Rayleigh differences D the verifier constructs an integer positive definite 6-by-6 Gram matrix G with z^T G z=2D. Two free entries per Gram matrix are given explicitly. All other entries follow by coefficient comparison. The verifier compares every quartic coefficient and checks all 90 leading principal determinants with integer arithmetic. Thus every D is nonnegative at every real point. The multiaffine Rayleigh characterization implies H is real stable. See [Brändén, theorem 5.6](https://arxiv.org/abs/math/0605678) and [the Gram certificate](stable_induction_gram.py).

## A witness from five independent random transpositions

Start at matching (01)(24)(35). In order apply the following transpositions, with the stated probability of exchange and otherwise do nothing:

    (1,2): 7/9; (0,1): 1/2; (2,5): 2/7; (2,3): 8/27; (3,4): 4/17.

The starting polynomial is a product of three stable linear forms. Each exchange partially symmetrizes two variables of a multiaffine polynomial and preserves stability by [Borcea, Brändén and Liggett, theorem 4.20](https://arxiv.org/abs/0707.2340). In particular this certificate requires no optimization or matrix tests. The final integer weight vector is

    4328,5804,2720,2660,8645,0,2660,4760,1512,8645,4760,4914,0,1512,4914.

The descending star counts are (68560,41668,27812). For every wire closure with descending counts a,b,c the gap atanh(c/a)-b/(a+c) exceeds 1/2500. For the star the opposite gap exceeds 1/600. The [exact verifier](stable_induction.py) uses the first six terms of the atanh series and a geometric tail bound. A sixth partial symmetrization, exchanging 0 and 3 with probability 1/10000, gives full support and still has strict margins.

These constructions rule out deduction from these necessary conditions alone. They leave ordinary six-terminal graph realizability open.
