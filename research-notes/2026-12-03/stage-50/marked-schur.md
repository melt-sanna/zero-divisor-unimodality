# A finite certificate uniform in the permutation size and in the probabilities

Let $K$ count cycles of a uniform permutation of $n$ elements avoiding all independently marked elements. At most $r$ of the marking probabilities may belong to $(0,1)$, with any number of deterministic marks and deterministic nonmarks. **The independent finite certificate below proves that for $r\le50$ the distribution of $K$ is log-concave, for every $n$ and every choice of those probabilities.** This bound is a verified finite algebraic certificate. It does not impose a bound on $n$. Multiplying the probability generating polynomial by any polynomial with nonnegative coefficients and only nonpositive real roots preserves log-concavity via convolution.

Given exactly $m$ marked elements, insert these in the uniform permutation first and then insert the others in sequence. Each later element starts a new unmarked cycle with probability $1/j$ at step $j$, and these decisions are independent. Consequently its conditional pgf is $A_{n,m}(x)/n!$ with
\[
 A_{n,m}(x)=m!\prod_{j=m}^{n-1}(x+j).
\]
This insertion scheme is classical. [Lugo, Profiles of permutations, Section 3](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v16i1r99/pdf#page=5)

For the $r$ uncertain marks let $z_i$ be their marking odds, and let $d$ be the number of deterministic marks. Apart from a positive scalar the target polynomial is
\[
 F(x)=\sum_{S\subseteq[r]}z^S A_{n,d+|S|}(x).
\]
Expand the symmetric polynomial $F(x)F(y)$ in two variables in the Schur basis. For any symmetric polynomial with monomial coefficients $c_{ij}$, the Schur coefficient of shape $(b,a)$ for $b\ge a$ is $c_{a,b}-c_{a-1,b+1}$, with a negative index interpreted as zero. This follows by telescoping the expansion of $s_{(b,a)}=(xy)^a(x^{b-a}+x^{b-a-1}y+\cdots+y^{b-a})$. In particular Schur nonnegativity of $F(x)F(y)$ implies log-concavity by taking $a=b$. The support of $F$ is an interval since the conditional terms have consecutive coefficients and possible $m$ form an interval.

In each coefficient of a monomial in the $z_i$, let $t$ be $d$ plus the number of squared odds variables and $s$ the number occurring just once. The two subsets split these $s$ elements complementarily. Hence the coefficient is
\[
 (t!)^2\prod_{j=t+s}^{n-1}(x+j)(y+j)\,
 D_{s,t}(x,y),
\quad
 D_{s,t}=\sum_{i=0}^s\binom si P_i(x)P_{s-i}(y),
\quad
 P_i(x)=\prod_{h=1}^i(t+h)\prod_{j=i}^{s-1}(x+t+j).
\]
Here $0\le s\le r$ and $t$ is an arbitrary nonnegative integer. Each common factor $(x+j)(y+j)=xy+j(x+y)+j^2$ preserves Schur nonnegativity. Indeed multiplication by $xy$ shifts both parts up by one, and multiplication by $x+y$ adds one to either part whenever a partition results, as follows directly by summing the displayed monomials. It thus suffices to certify the Schur coefficients of $D_{s,t}$.

Each such coefficient $C(t)$ is an integer polynomial in $t$ of degree at most $2s$. Compute $C(0),\ldots,C(2s)$ by integer arithmetic and check $\Delta^i C(0)\ge0$ for every $0\le i\le2s$. The Newton expansion $C(t)=\sum_i\Delta^i C(0)\binom ti$ proves $C(t)\ge0$ for every nonnegative integer $t$. The attached program checks all shapes of total degree at most $s$, the maximum degree in $x,y$. Run the companion check_marked_schur.py program with argument 50. The [general central-increase proof](wires/marked-cycles.md) establishes Schur nonnegativity for every $s,t$ directly. The integer computation on this page independently checks the stronger nonnegative-forward-difference property through $s=50$.


### Independent boundary check on the general proof

With the notation of the linked proof, the numerator of $W_r/W_{r-1}-1$ is $d(h+1-2r)$ over the positive denominator $r(d+h-r+1)$. Thus the needed difference is nonnegative on the entire stated range, including equality for $d=0$. Direct expansion of $(x-y)P_r(x)P_{h-r}(y)$ gives the raised-index difference and the term $(2r-h)P_r(x)P_{h-r}(y)$. Reflection about $(h+1)/2$ for the former and $h/2$ for the latter gives exactly the three displayed sums. A term at either midpoint cancels itself. For $h=0$ only $E_{1,0}=x-y$ remains. For $h=1$ the first interior sum is empty.

For the ratio-order inequality, a positive right side implies that the coefficients at $v-l$ and $u$ are both positive. The indices $u-l$ and $v$ lie between them, so interval support and the monotone consecutive ratios prove the inequality even if the constant coefficient is zero. A vanishing right side is automatic. The potentially negative constant of the auxiliary $P_{h+1}$ at $d=0$ occurs solely in $E_{h+1,0}$. This term has no mixed monomials; for $v=0$ use the nonnegative coefficients of $S$ directly. These checks validate the unrestricted marked-permutation theorem independently of its graph applications.
