# The full nonlinear bound for all ordinary three-strand words with distinct neighbors

Any ordinary three-strand strip in which consecutive gates use different strand pairs satisfies the Ge–Štefankovič signature conjecture after closing the third strand (whenever a routing exists). **An explicit endpoint-window threshold is N=4.** The result proves the stronger polynomial bound A(B-C)<=C² for sorted counts A>=B>=C. The long case is strict.

In fact only the **first two** and **last two** gates need to use distinct pairs within their respective blocks. Between these four ordinary gates one may place *any* finite six-terminal routing network with nonnegative weights and a nonzero six-terminal zero-loop signature; its topology, width, length, and gate weights do not enter the certificate. It may equivalently be an arbitrary nonnegative formal mixture of the 15 boundary matchings. Diagrams producing internal closed circuits give zero contribution throughout. The two outer blocks are disjoint. This does not establish the result for arbitrary orders whose initial or terminal repeated runs prevent such blocks.

**Finite certificate.** Label the three strand pairs 01,02,12. There are six ordered two-gate blocks with distinct pairs, hence 36 choices of top and bottom blocks. For one such choice and one of the 15 central perfect matchings j, let (a_j,x_j,y_j) be the three counts after joining the bypass (cap, straight, crossed). The four physical gates give 3^4 settings. These three vectors were obtained in two ways: by composing matching diagrams and independently enumerating every setting using undirected components. In the latter calculation a setting survives exactly when all half-edge ends form two connected components after the bypass; with four terminal leaves these must be the two boundary paths.

For each of the 36 block pairs the following checks passed:

1. Either a_j>=x_j for every j or a_j>=y_j for every j; this choice is allowed to depend on the two blocks.
2. For (l,h)=(x,y) and (y,x), every ordered pair of center matchings j,k satisfies

       2 l_j l_k - a_j (h_k-l_k) - a_k (h_j-l_j) >= 128.

Both are exact integer tests. There were 43,740 directly traced settings and 16,200 quadratic coefficient checks; 128 was the actual minimum. Coefficients fit easily in int64, since every individual count is at most 81. [Verifier](nonlinear_three.py) · [Saved output](nonlinear-three-output.txt)

**Why these finitely many inequalities suffice for arbitrary centers.** Let d_j>=0 denote the unnormalized zero-loop weight of central matching j. Put a=sum d_j a_j, x=sum d_j x_j, y=sum d_j y_j, and let m=min(x,y), M=max(x,y). The first test ensures a>=m. Multiply the second test by d_j d_k and sum to get

    m² - a(M-m) >= 64 (sum_j d_j)² > 0.

Thus C=m, and if a>=M then A(B-C)=a(M-m). When m<=a<=M one instead has A(B-C)=M(a-m)<=a(M-m). This proves the stronger polynomial inequality. In particular it implies the actual nonlinear bound B<=(A+C)atanh(C/A) by atanh(z)>=z; the equal-coordinate case is immediate. The finite check of legal strip words of lengths zero to three examined 22 words. Twenty have nonzero signatures, and all pass the polynomial inequality. The other two have an independently closed unused bypass, hence undefined normalized signature.

Consecutive identical gates on one pair can be compressed: if I,S,E are straight, exchange and turnback on that pair, S²=I, SE=ES=E, E²=0. Hence (I+S+E)^k=2^(k-1)(I+S+kE). This identity shows why the four ordinary endpoint gates cannot simply be replaced by arbitrary repeated runs in the above calculation.

The [full run-parameter proof](nonlinear-three-runs.md) extends membership to every ordinary three-strand word, including all repeated initial and terminal pair runs. It chooses the pivot channel according to the two end patterns and verifies the quadratic signs coefficientwise in the four independent run lengths minus one.
