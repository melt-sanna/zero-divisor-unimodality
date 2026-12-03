# All ordinary three-strand strips satisfy the nonlinear signature conjecture

Place any finite word of ordinary quartic switches on any of the three strand pairs, then join the two ends of the third strand. Whenever the four-terminal zero-loop routing count is nonzero, its signature satisfies the Ge–Štefankovič conjecture. There is **no mixing condition, no threshold, and no upper bound on consecutive equal gates**. More strongly, the sorted raw counts satisfy A(B-C)<=C². For C>0 and A>C this puts the signature strictly inside the nonlinear bound.

The longer-word certificate proves more: keep the first and last *two runs* with distinct pair names inside each block, but allow an arbitrary nonnegative six-terminal matching distribution between these two blocks. The center need not itself be a strip or even realizable. The four effective end switches may have weights (I,X,E)=(1,1,k) for independent real k>=1. Counts identically zero have no normalized signature.

**Run compression.** At a fixed pair the zero-loop Brauer operations satisfy X²=I, XE=EX=E, E²=0. Therefore k consecutive ordinary switches equal 2^(k-1)(I+X+kE). Discard the positive scalar and write the effective switch as G+zE, where G=I+X+E and z=k-1>=0. Every word with four or more runs can be cut after its second and before its penultimate run. If the two blocks meet, the central matching is the identity. Fewer than four runs are handled separately, also for arbitrary run lengths.

**Polynomial certificate.** For each choice of ordered distinct pairs on the left and on the right (six choices per side), and each of the fifteen labeled central matchings j, expand the output vector in the four z variables:

    v_j(z)=sum_(e in {0,1}^4) v_(e,j) z^e.

Each coefficient counts actual four-site routings: at e_i=0 allow an ordinary G; at e_i=1 force E. Join the bypass and drop any configuration with a detached circuit. For a nonnegative central mixture (d_j), the output v(z,d)=sum_j d_j v_j(z) follows by linearity.

For each of the 36 end patterns there exists a choice of pivot channel a and ordering x,y of the other channels such that:

1. Either a-x or a-y has nonnegative coefficients in z and d.
2. Both 2[x²-a(y-x)] and 2[y²-a(x-y)] have nonnegative coefficients. More precisely the expansion as a sum over ordered d_j d_k uses symmetrical coefficients, all nonnegative separately.

The choices are made once per end pattern, independently of z and d. For example, the symmetric coefficient at a fixed power z^g for the first quadratic is

    sum_(e+f=g) [2 x_(e,j) x_(f,k)
       - a_(e,j) (y_(f,k)-x_(f,k))
       - (y_(e,j)-x_(e,j)) a_(f,k)].

The [integer verifier](nonlinear_three_runs.py) compares all v_(e,j) from matching-diagram composition to an independent direct union-find enumeration before verifying these signs. There were 138,240 physical routings traced and 1,312,200 selected quadratic coefficients tested. The pivot had to vary with the pair labels (20,8,8 patterns for the three alternatives). The 22 patterns with zero to three runs were tested by the same coefficient criterion, now with zero to three independent run variables and no central mixture. All finite integer operations have ample range: the counts in a four-site coefficient never exceed 81, and summation of at most 16 signed products per output coefficient is far below 2^63. [Saved output](nonlinear-three-runs-output.txt)

**Passage to the sorted nonlinear bound.** Put m=min(x,y), M=max(x,y). Item 1 gives a>=m, so the least count is C=m; item 2 gives a(M-m)<=m². When a>=M this is A(B-C)<=C² directly. Otherwise M(a-m)<=a(M-m), which gives the same result. For 0<C<A, atanh(C/A)>=C/A yields B<=C+C²/A<=(A+C)atanh(C/A). If A=C the equal triple belongs to S. If C=0 and the counts are nonzero the polynomial inequality forces B=0, the pure vertex of S. [Original definition of S](https://arxiv.org/pdf/1009.5019#page=13).

The [ordinary short-window certificate](nonlinear-three.md) gives a strictly positive explicit polynomial margin when all four end runs have length one. The present result concerns three through strands and one bypass; it does not address every four-terminal graph.
