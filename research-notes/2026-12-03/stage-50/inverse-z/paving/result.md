# Strict log-concavity for all paving matroids

Every loopless paving matroid has strictly log-concave inverse Z coefficients at every internal index. The first argument handles every odd rank and all except two reflected indices in even rank. The final hyperplane counting argument settles that pair.

Write r for the rank and n for the size. For r>=3 every (r-1)-subset spans a unique hyperplane. Put weight w_H=binom(h,r-1)/binom(n,r-1) on each hyperplane of size h (including ordinary h=r-1). These weights sum to one. Write E for this weighted average. For i below the midpoint, including floor(r/2) for odd rank, the uniform and relaxation formulas give

    y_i = binom(n,r-1) binom(r-2,i) (r-1)/(n-i) E[(n-h)/(h-i)].

Indeed the uniform coefficient divided by binom(n,r-1)binom(r-1,i) is (n-r+1)/(n-i). The subtracted hyperplane contribution, with the same normalization, is w_H (h-r+1)/(h-i). Subtraction and cancellation give the display, including zero contributions of ordinary hyperplanes before cancellation. Sources: [Gao–Ruan–Xie, Theorem 1.1](https://arxiv.org/html/2507.01332v1), [Gao–Li–Xie, Theorem 1.7](https://arxiv.org/html/2601.17314v1).

For consecutive uncorrected terms, R_i=y_(i+1)/y_i is (r-2-i)/(i+1) times (n-i)/(n-i-1) times a weighted mean of (h-i)/(h-i-1), with positive weights proportional to w_H(n-h)/(h-i). Hence

    (r-2-i)/(i+1) (n-i)/(n-i-1) <= R_i
    <= (r-1-i)/(i+1) (n-i)/(n-i-1).

The lower bound for R_(i-1) exceeds the upper bound for R_i since (n-i)^2 > i+1 for every relevant i (equivalently compare (i+1)((n-i)^2-1) with i(n-i)^2). For odd r=2m+1 the lower bound at i=m-1 is (n-m+1)/(n-m)>1. Palindromy completes all indices, including the two middle positions. Rank one is immediate.

For even r=2m>=4 the same proof covers i<=m-2. Put B=binom(n,r-1)binom(r-1,m). The published middle correction divided by B for each H is w_H(h-r+1)/((h-m)(h-m+1)), by cancelling factorials. Therefore

    (y_m-y_(m-1))/B = (n-r+1)/((n-m)(n-m+1)).

This proves strict central growth. What remains for general even rank is exactly y_(m-1)^2 >= y_(m-2)y_m. Loopless rank two simplifies to a uniform rank-two matroid on its parallel classes, which has the known inequality.

## Completion of the even case

For every even r=2m>=4 the remaining inequality holds strictly as well. Thus every loopless paving matroid has a log-concave inverse Z polynomial with positive coefficients. Rank two has coefficients (s-1,s,s-1), where s>=2 is the number of parallel classes. Rank zero and one have no internal index.

Set B as above and X=E[(n-h)/(h-m+1)]. Then y_(m-1)/B=m X/(n-m+1). The exact ratio formula at i=m-2 and the bound h<=n-1 give

    R_(m-2) >= m/(m-1) (n-m+2)/(n-m).

Indeed the weighted mean of (h-m+2)/(h-m+1) is at least (n-m+1)/(n-m). By the middle increment formula, R_(m-1)=1+(n-2m+1)/(m(n-m)X). It therefore suffices to show

    X > T := (m-1)(n-2m+1)/(m(n+m)).

Let b be the largest hyperplane size and d=n-b>=1. If b <= (n+2m-2)/2, then every summand (n-h)/(h-m+1) is at least (n-2m+2)/n, by monotonicity. This exceeds T.

Otherwise write b=d+2m-2+z for z>=0, and fix a largest hyperplane H. Each other hyperplane meets H in at most r-2 points, since every (r-1)-subset spans a unique hyperplane. Thus each other hyperplane has size <=d+2m-2. The summand for H is a=d/(b-m+1), and on all other hyperplanes it is at least c=(d+z)/(d+m-1)>=a.

Put k=2m-1. A uniform random k-subset lands in the H block with probability binom(b,k)/binom(n,k); denote the complementary probability by p. Counting subsets with exactly one element outside H implies

    p/(1-p) >= d binom(b,k-1)/binom(b,k) = kd/(d+z).

Consequently X >= L=((d+z)a+kd c)/(d+z+kd). To verify L>T, multiply L-T by the positive product (d+z+kd)(b-m+1)(d+m-1)m(n+m), substitute m=x+2,d=y+1. The resulting integer polynomial in x,y,z has 55 nonzero monomials, all with positive coefficients and positive constant term. The complete polynomial grouped by powers of z and a short exact symbolic verification are saved in central-output.txt and central.py. All three variables are nonnegative. This completes the last inequality and hence the theorem.

