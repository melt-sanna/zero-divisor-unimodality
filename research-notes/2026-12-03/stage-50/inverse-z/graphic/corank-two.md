# An upper-half formula for every loopless matroid of corank two

Remove coloops first, recording an inverse-Z factor (1+t) for each by multiplicativity. Suppose the remaining matroid M has no coloops. Its dual is a loopless rank-two matroid with positive parallel class sizes l_i, total n, and e2=sum_{i<j} l_i l_j. The loopless assumption on M means n-l_i>=2 for every i. Write r=n-2, B_l=sum_{d>=1}(d-1)binom(l,d)t^d, and C_h for the inverse KL polynomial of the h-circuit as in [the theta calculation](theta.md). Define

    U(t)=(1+t)^n - n t(1+t)^(n-1) + e2 t²(1+t)^(n-2)
         - 1 + sum_i B_(l_i)(t) + t sum_i B_(l_i)(t) C_(n-l_i)(t).

Then [t^k]Y_M=[t^(2+max(k,r-k))]U(t) for every k. This applies also to the nongraphic members of the class. Coloops do not change corank; convolution of positive log-concave rows preserves log-concavity.

**Derivation.** For a proper flat F, let D be its nonempty complement, d_i the numbers of deleted elements from each dual parallel class, and d=sum d_i. The flat criterion is that the dual restriction to D is coloopless. When D meets at least two classes, the restriction M|F is Boolean by the dual rank formula. The corank of F is d-2. The magnitude of the Möbius invariant of M/F equals T_((M*)|D)(0,1), the alternating sum over independent sets of this rank-two matroid. Its value is 1-d+sum_{i<j}d_i d_j. This vanishes whenever that dual restriction has a coloop, so such subsets can freely be included. The generating series for the same expression summed over all subsets D is the first three terms of U. Subtract one for the empty subset, and remove the singleton-class subsets by adding sum B_i.

When D is supported on just one class i, it gives a flat precisely when d>=2. The contraction is a circuit of length d, with Möbius magnitude d-1. Its rank is d-1. The restriction to F is the circuit on the n-l_i elements outside class i, together with coloops on the remaining elements of class i. Indeed a subset of F can have nullity one only if it contains every element outside class i, by the dual rank formula. This contributes the final term of U after shifting by t². The omitted full flat contributes Q_M of degree <r/2. Palindromicity gives the formula from the upper half.

**Checks.** Independent flat-lattice enumeration reproduced all 51 class partitions with n<=8. Coefficients were positive and strictly log-concave for all 28,569 eligible class-size partitions with 3<=n<=30, with exact integer arithmetic. The all-size proof for class lengths (1,2,m) is [separate](theta.md). The general expression is a reduction to an explicit binomial inequality, not yet a proof for every partition. [Evaluator](corank_two.py) and [independent verification](corank_two_brute.py).
