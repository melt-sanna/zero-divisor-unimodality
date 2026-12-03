# A synchronized binomial ratio bound in corank two

Remove coloops. Let n be the size, r=n-2, m the largest dual parallel class and h=n-m the girth. Write y_k=[t^k]Y. For every loopless coloopless corank-two matroid with **either m<=16 or h<=16**, and with no bound on rank, the following two linear inequalities hold simultaneously for 1<=k<=floor(r/2):

    (r-k)y_(k-1) <= k y_k <= (r-k+1)y_(k-1).                 (1)

At 2k=r the lower inequality is strict. The result implies strict ordinary log-concavity. Indeed the lower bound at k exceeds the upper bound at k+1 after taking ratios, and at the middle one uses the strict even-center comparison or the equal pair with strictly smaller neighbors in odd rank. Positivity follows from (1) and the positive constant coefficient. Adding back coloops preserves ordinary log-concavity and positivity by convolution. Independently of all class sizes the first seven internal Turán inequalities hold strictly, as do their reflections, for coloopless matroids.

## Reduction from arbitrary many small classes to one fractional multiplicity

For fixed n the upper-half formula in [corank-two.md](corank-two.md) is affine in the multiplicities of the class sizes since e2=(n²-sum l_i²)/2. More precisely define J(a)=B_a(1+t C_(n-a)), and A=(1+t)^n-nt(1+t)^(n-1)-1. Then U=A+e2 t²(1+t)^(n-2)+sum J(l_i). The inequalities (1) are linear in U.

In the balanced case the full row is the convex combination, with probabilities l_i/n, of fractional rows having n/l_i classes of size l_i. There e2=n(n-l_i)/2. This reduces *all* balanced partitions of a fixed n to testing one parameter l<=n/2. Fractional rows need not themselves be matroids. If m>n/2, or in general after singling out a largest class m, leave that class fixed and mix over the remaining sizes l_i with probabilities l_i/h. The corresponding fractional row has one class m and h/l other classes of size l. There e2=mh+h(h-l)/2. This is valid for every n>=h+l and every residual partition; no divisibility by l is required. This second reduction avoids extrapolating a homogeneous row past l=n/2, where (1) can fail even at n=5,l=3.

## Uniform polynomial certificates

Here is the derivation of the expressions checked in [dominant.py](dominant.py) and [balanced.py](balanced.py). Put d=n-k, s=n-2k. For c>=2, the circuit coefficient formula simplifies to

    1+t C_c(t) = sum_(j=0)^floor(c/2) (binom(c,j)-binom(c,j-1)) t^j.

For a dominant class m=n-h the contribution of J(m) to U_d/binom(n,k) is the sum over j<=h/2 of

    (d-j-1)(binom(h,j)-binom(h,j-1))(k)_(h-j)(d)_j/(n)_h,

where (x)_a is the falling factorial. This uses d-j>=2 in the symbolic region n>=2h+4. A term from J(l) for a small class, using degree b>=2 from B_l, is present precisely when s<=2b-l, in the symbolic regions where d-b>=0. Its contribution to U_d/binom(n,k) is

    (b-1)binom(l,b)(2b-l-s+1)(d)_b(k)_(l-b)/((n)_l(k+b-l+1)).

Cancel (k+b-l+1) from the falling factorial if b<l, or multiply by k+1 if b=l. The resulting identity is polynomial and includes zeros forced by out-of-range binomials. These two expressions plus the constant and e2 terms give the code directly. The certificate scales the normalized coefficient by 2l(k+1)(n)_h in the dominant case or 2l(k+1)(n)_max(2,l) in the balanced case, calling the result F(k). Thus it suffices to check that both expressions

    (n-k+1)k F(k) - (n-k-2)(k+1)F(k-1),
    (n-k-1)(k+1)F(k-1) - (n-k+1)k F(k)

are nonnegative. For each fixed parameter replace k and the slack s by independent nonnegative variables in the region of inactive small-class corrections, or fix s and replace k by its minimum plus a nonnegative variable. All cases below the range of this parametrization are checked as finite integer rows. The code verifies all coefficients are nonnegative over ZZ in each region and checks strictness at the even center. These are infinite-rank certificates, not a scan up to a maximum n. For m<=16 but m>n/2 use h<m and the dominant certificate. Both scripts pass as written for the inclusive bound 16. No universal coefficient-positivity statement in the parameters h,l is claimed.

## Size-independent outer coefficients

If 2k<h, all J(l_i) corrections vanish at degree n-k. Indeed their maximum degree is l_i+floor((n-l_i)/2). Direct binomial cancellation gives

    y_k = binom(r,k) (e2 - n(n-1)/(n-k)).

The factor in parentheses is concave and decreasing in k. If h>=17 then e2>=nh/2, since sum l_i²<=mn, and the factor is positive throughout the lower half. Thus the outer row is strictly log-concave at every internal index with 2(k+1)<h and k+1<=floor(r/2). For h>=17, n>=18, so this includes k=1,...,7. For smaller h the all-rank certificate already applies. Consequently any remaining coloopless corank-two counterexample must have m>=17, h>=17, and a failing index at least eight places from both ends.
