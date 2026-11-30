# An explicit finite reduction of Rather's unimodality conjecture

For every integer \(n\ge 2^{34}=17\,179\,869\,184\), the independence polynomial of the graph of nonzero zero divisors of \(\mathbb Z/n\mathbb Z\) is unimodal. Sections 1–3 prove this statement with explicit constants. Section 4 justifies the integer bounds used in an independent finite replay. The full proof for every modulus combines the infinite range with a verified finite cover. [Original Conjecture 1](https://arxiv.org/html/2606.04789v1#S3) · [Full result and replay instructions](RESULT.md) · [Final Lean theorem](RatherConjecture.lean)

## 1. A finite criterion

Let \(N\) be the number of vertices, \(\alpha\) the independence number, \(i_k\) the number of independent \(k\)-sets, \(d=\tau(n)\) the divisor count, and \(B=\lceil\log_2 n\rceil\). Set \(H=d+3B+12\). We prove that the following sufficient conditions imply unimodality:

\[
 H\ge50,\qquad \alpha\ge144H^2,\qquad \alpha\ge24\sqrt n. \tag{1}
\]

### A positive decomposition

Partition vertices by their greatest common divisor \(g\) with \(n\). Two different blocks are completely joined or completely nonadjacent according as \(n\mid gg'\) or not. In a block with \(n\nmid g^2\) all subsets are independent. All remaining blocks together form one clique: their vertices are exactly the nonzero multiples of \(u=\prod_{p^a\parallel n}p^{\lceil a/2\rceil}\). They number \(n/u-1\le\sqrt n\).

A group of independent sets is specified by its selected clique vertex (or none), and the exact support of occupied blocks outside the clique. Keep only compatible supports. If the support has \(r\) blocks of sizes \(m_1,\ldots,m_r\), and \(\epsilon\in\{0,1\}\) records the clique choice, its polynomial is

\[
 P=x^\epsilon\prod_{v=1}^r((1+x)^{m_v}-1).
\]

Different groups count disjoint sets. Their number \(R\) is at most \((1+\sqrt n)2^d\). At rank \(k\ge1\) the number of groups having a nonzero coefficient is at most
\[
 (d+1)^k+\sqrt n(d+1)^{k-1}. \tag{2}
\]
Indeed the number of supports of at most \(t\) blocks is at most \((d+1)^t\), by sorting and padding with a dummy letter. A clique choice leaves at most \(k-1\) other occupied blocks. These overcounts require no independence between actual block choices.

Write \(T=\epsilon+\sum_v m_v\le\alpha\) for the group's maximum size. Every \(k\)-set in the group has \(T-k\) extensions in that same group. A \((k+1)\)-set has at most \(k+1\) predecessors. Hence \((k+1)P_{k+1}\ge(T-k)P_k\) whenever \(P_k>0\). If \(T\ge2k+2\), the difference is at least \(P_k/(k+1)\). Otherwise \(P_k\le2^T\le2\cdot4^k\). Calling the sum of \(P_k\) over these latter groups \(J_k\), we obtain

\[
 i_{k+1}-i_k\ \ge\ [i_k-(k+2)J_k]/(k+1). \tag{3}
\]

We always have \(i_k\ge\binom{\alpha}{k}\) from subsets of a largest independent set.

### Increasing side

First \(i_1\ge i_0=1\) and \(i_2\ge\binom{\alpha}{2}>n\ge i_1\) by (1). For \(2\le k\le2H\) put \(L=\alpha/(4k)\ge18H\). The product representation of the binomial coefficient gives \(\binom{\alpha}{k}/4^k\ge L^k\). With \(D=d+1\le H\), we have

\[
 L^k>4(k+2)D^k,\qquad L^k>4(k+2)\sqrt n\,D^{k-1}.
\]

For the first use \(18^k>4(k+2)\). For the second use \(L\ge6\sqrt n/k\) and \(18^{k-1}>(2/3)k(k+2)\), valid from \(k=2\) by induction. Together with (2) these bounds give \(i_k>(k+2)J_k\).

For \(k\ge2H\) with \(\alpha-2k\ge2H\), use
\[
 \binom{\alpha}{k}/4^k
 \ge \frac{(3/2)^{\min(k,\alpha-2k)}}{2k+1}.
\]
The largest coefficient of \((1+x)^{2k}\) is at least \(4^k/(2k+1)\). Increasing its top index from \(2k\) through \(2k+t\) multiplies it by \(\prod_{s=1}^t(2k+s)/(k+s)\), with each factor at least \(3/2\) for \(s\le k\), and all remaining factors at least one. Now \(2(2k+1)(k+2)R<2^H\): use \(k\le n\), \(2k+1\le3n\), \(k+2\le3n\), \(1+\sqrt n\le2\sqrt n\) and \(36n^{5/2}<2^{3B+12}\). Since \((3/2)^{2H}>2^H\), (3) again gives strict increase.

### The center and decreasing side

Expand each occupied block by \((1+x)^m-1=x\sum_{e=0}^{m-1}(1+x)^{m-1-e}\). Each resulting term has the form \(x^j(1+x)^\ell\), where \(j=r+\epsilon\le d\) (there are at most \(d-2\) proper nontrivial blocks), \(\ell=L_0-\sum e_v\), and \(L_0=T-j\le\alpha\). Count every expansion term with its multiplicity.

For short terms, meaning \(\ell<\alpha-6H\), the sum of their coefficients at **any one rank** is at most
\[
 S=2^{\alpha-3B-10}.
\]
Indeed \(2^\ell=2^{3\ell/4}2^{\ell/4}\le 2^{\alpha-9H/2}2^{-\sum e_v/4}\). Summing geometrically within each group costs at most \((1-2^{-1/4})^{-r}\le7^d\), since \((7/6)^4<2\). Summing over all groups gives at most \(2^{\alpha-9H/2+4d+1+B/2}\le S\). In particular, identical exponent pairs arising in different groups have already been counted.

Let \(|k-\alpha/2|\le H+2\). A nonshort term has \(0<h=k-j<\ell\) since \(\alpha\ge144H^2\). Write \(U_k=\binom{\ell}{h}\). Its relative central curvature is
\[
 \frac{2U_k-U_{k-1}-U_{k+1}}{U_k}
 =\frac{\ell+2-(\ell-2h)^2}{(h+1)(\ell-h+1)}
 \ge \frac1{5\alpha}.
\]
Here \(|\ell-2h|\le10H+4\); the numerator is at least \(\alpha-6H+2-(10H+4)^2\ge\alpha/4\) because \(108H^2\ge (10H+4)^2+6H-2\) for \(H\ge50\). The denominator is at most \((\alpha+1)^2\le5\alpha^2/4\).

In that same interval \(i_k\ge 2^\alpha/[2(\alpha+1)]\). To see this start from the central binomial coefficient at \(m=\lfloor\alpha/2\rfloor\), reflect using symmetry if necessary, then move down at most \(H+3\) steps. Each step's ratio is \((m-t)/(\alpha-m+t+1)\ge 1-5(H+3)/\alpha\); multiplying and using Bernoulli's inequality gives a loss of at most \(5(H+3)^2/\alpha<1/2\).

The total curvature is at least \((i_k-S)/(5\alpha)-2S>0\), since \(2^{3B+10}>2(\alpha+1)(10\alpha+1)\) for \(\alpha\le n\le 2^B\). Thus the consecutive first differences strictly decrease through the center. For every \(k\ge(\alpha+d)/2\) each shifted binomial term is nonincreasing, since \(2k\ge \ell+2j\) follows from \(\ell+j\le\alpha\). The increasing result reaches \(k\le\alpha/2-H\) and the decreasing result starts within the central interval. Its extra margin of two covers all integer roundings. Therefore the differences cannot turn positive after turning negative.

## 2. Checking (1) for \(n\ge2^{34}\)

Let \(p\) be the smallest prime factor. Suppose \(\Omega(n)\ge3\), counting prime factors with multiplicity. Then \(p\le n^{1/3}\) and \(\alpha\ge n/(2p)\). If a distinct prime \(q\mid n\) exists, take all multiples of \(p\) not divisible by \(q\), of which there are \(n(1-1/q)/p\). Otherwise take multiples with exact \(p\)-adic valuation one, which form an independent set since \(p^3\mid n\). Consequently \(\alpha\ge n^{2/3}/2\ge24\sqrt n\) as soon as \(n\ge48^6\), which is strictly less than \(2^{34}\). The sharper criterion here uses **24**; the bound **48** for \(\alpha/\sqrt n\) does not follow at this cutoff from these estimates.

For small \(p\) the following upper bounds \(d\le C n^{1/5}\) hold uniformly:

| range of \(p\) | \(C\) |
|---|---:|
| \(2\) | 29 |
| \(3\) | 10 |
| \(5,7\) | 5 |
| \(11\) through \(31\) | 3 |
| \(37\) through \(127\) | 1 |

Indeed \(d^5/n=\prod_{q^a\parallel n}(a+1)^5/q^a\). Each prime \(q\ge32\) contributes at most one since \(a+1\le2^a\). For smaller primes take the maximum over \(a=0,\ldots,8\), sufficient because the ratio of successive terms is \(((a+2)/(a+1))^5/q<1\) for \(a\ge8\). For \(p\ge131\) all primes are at least \(2^7\), so instead use \(d\le n^{1/7}\).

Use \(H\le d+3\log_2 n+15\) to absorb ceiling jumps. In a small-prime band of upper endpoint \(P\), the lower bound \(\sqrt{n/(2P)}/(Cn^{1/5}+3\log_2 n+15)\) for \(\sqrt\alpha/H\) increases on \(n\ge2^{34}\). Dividing the denominator by \(n^{1/2}\) shows that each term decreases there. For \(p\ge131\) the corresponding bound is \(n^{1/3}/[\sqrt2(n^{1/7}+3\log_2 n+15)]\), increasing by the same argument. For the logarithmic terms one may differentiate \((\log_2 x)/x^\beta\), decreasing when \(\ln x>1/\beta\). It suffices to check \(\sqrt\alpha/H\ge12\) for these majorants at \(X=2^{34}\). Also \(H\ge50\) follows from \(B\ge34\).

Run the following self-contained Python block to reproduce the integer checks. Each small-prime line prints the lower endpoint, upper endpoint, \(C\), the ceiling of \(X^{1/5}\), an upper bound for \(H\) at \(X\), the divisor-table check, and the positive margin \(X-288PH^2\). The large-prime test cubes the inequality \(X^{2/3}>288H^2\).

~~~python
from fractions import Fraction
from math import prod

X, B = 2**34, 34
small_primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
for p, P, C in [(2, 2, 29), (3, 3, 10), (5, 7, 5),
                (11, 31, 3), (37, 127, 1)]:
    z = prod(max(Fraction((a+1)**5, q**a) for a in range(9))
             for q in small_primes if q >= p)
    u = next(i for i in range(200) if i**5 >= X)
    H = C*u + 3*B + 15
    print(p, P, C, u, H, C**5 >= z, X - 288*P*H**2)
u = next(i for i in range(200) if i**7 >= X)
H = u + 3*B + 15
print("large", u, H, X**2 > (288*H**2)**3, X > 48**6)
~~~

~~~text
2 2 29 112 3365 True 10657691584
3 3 10 112 1237 True 15857803168
5 7 5 112 677 True 16255877920
11 31 3 112 453 True 15347763232
37 127 1 112 229 True 15261787168
large 29 146 True True
~~~

## 3. The cases \(\Omega(n)\le2\)

For a prime there are no vertices, and for \(p^2\) they form a clique. For \(pq\) with distinct primes the graph is complete bipartite and its polynomial is \((1+x)^a+(1+x)^b-1\), with \(a=\min(p,q)-1\le b=\max(p,q)-1\). Its coefficients from rank one onwards are sums of the respective binomial coefficients; subtracting one from the constant does not affect differences there.

Here is a direct check of unimodality. When \(b\le2k+1\), both binomial rows are nonincreasing from \(k\) to \(k+1\). When \(b\ge2k+2\), the larger row increases by at least \(\binom{2k+2}{k}/(k+1)\). If the smaller row decreases and \(a\ge k\), put \(h=2k-a\ge0\); its loss equals \((h+1)\binom{a}{k}/(k+1)\). As its top index drops from \(2k\) to \(2k-h\), each successive ratio is at most \(1/2\). Thus its loss is at most \(\binom{2k}{k}/(k+1)\), using \((h+1)2^{-h}\le1\). For \(a<k\) its loss is zero. The initial step increases, so this completes all \(\Omega\le2\) cases. The proof never assumes all order-three prime factorizations have already been treated.

The finite reduction leaves moduli below \(2^{34}\) for which neither (1) nor an independently established special case supplies a certificate.

## 4. Bounds used in the finite replay

The batch program uses signed coefficients \(c_\ell\) in \(I(x)=\sum_\ell c_\ell(1+x)^\ell\). With \(y=1+x\), a nonempty independent block of size \(w\) contributes \(y^w-1\), while a selected vertex of a square-zero block contributes \(y-1\) per choice of that vertex. All formulas below concern the actual graph polynomial even when the program retains only its top coefficients.

**Initial and middle intervals.** Put \(D=\sum_v\deg(v)\). A degree-sum extension count gives
\[
 (k+1)i_{k+1}\ge (N-k)i_k-Di_{k-1}.
\]
For a selected vertex \(v\), deleting \(v\) bounds the number of \(k\)-sets containing it by \(i_{k-1}\); hence summing \(\deg(v)i_{k-1}\) bounds all forbidden extensions, allowing overcount. Starting with \(i_1=N\), induction gives \(i_{k+1}/i_k\ge N/[2(k+1)]\) for \(k\le N^2/(2N+4D)\). Indeed the preceding ratio implies \(Di_{k-1}/i_k\le2Dk/N\). The replay ends this increasing prefix at or before \(\lfloor N/2\rfloor-1\).

The middle-range proof of Section 1 only needs \(k\ge2H\) and \(\alpha-2k\ge2H\). When the prefix reaches \(2H-1\), it can therefore extend to \(\lfloor\alpha/2\rfloor-H\), irrespective of (1). There is also a sufficient check for a gap \([a,b]\) before \(2H\), with \(b=2H-1\). By (3) it suffices that \(\binom{\alpha}{k}/4^k>2(2H+2)(1+n)2^d\) throughout the gap. One lower bound is \((\alpha/(8H))^a\) if the base is at least one. Another checks \((\alpha/(4k))^k\) separately at \(k=a,b\): the actual sequence \(\binom{\alpha}{k}/4^k\) is log-concave, so its minimum on an interval occurs at an endpoint. The program lowers each base to a power of two, rounds the target exponent upward, and requires one extra bit.

**Maximum degree.** For every subgraph on whole blocks, its independence number is the maximum weighted independent-set size on the block graph, assigning weight one to a clique block and its cardinality to any other block. The delete-or-take recurrence is exact. Different complementary additive orders \(s,n/s\) are adjacent; the sum of the larger available weight in each disjoint complementary pair (count a self-pair just once) gives an upper bound. A greedy independent set is a lower bound; equality of bounds suffices to certify the maximum. Isolated blocks can be stripped with their exact polynomial factors. If the required coefficient cutoff is \(c\), a shifted child \(y^wP\) only needs coefficients of \(P\) from \(\max(0,c-w)\) upwards. This accounts also for the unshifted subtraction in \(y^w-1\).

**Discarded-degree certificate.** Let \(a\) be the first rank beyond the certified initial interval. For \(k\ge a\) write \(\delta=\alpha-\ell\). The normalized signed difference is
\[
 2^{64}(k+1)\frac{i_{k+1}-i_k}{\binom{\alpha}{k}}
 =2^{64}\sum_\ell c_\ell(\ell-2k-1)
     \frac{\binom{\ell}{k}}{\binom{\alpha}{k}}.
\]
The ratio is zero if \(\ell<k\); otherwise it equals the product of \(\delta\) factors \(1-k/(\alpha-t)\), \(0\le t<\delta\). Thus the ratio is at most \((1-k/\alpha)^\delta\le2^{-k\delta/\alpha}\). Since \(\sum|c_\ell|\le (1+2n)3^d\) by expanding all possible block supports, the discarded contribution has absolute value at most one scaled unit if every discarded degree obeys \(a\delta\ge\alpha T\), where \(T=64+2d+\lceil\log_2(1+2n)\rceil+\lceil\log_2(2\alpha+1)\rceil\). The program enlarges every retained interval bound by one scaled unit in each direction whenever degrees are truncated.

**Weighted improvement near the center.** Set \(z=2^{1/8}\). Treat a clique vertex separately as in Section 1. Among the remaining blocks, group distinct complementary additive orders in pairs; an order with a missing partner is treated singly. A self-complementary order is square-zero and is already removed. Write \(u\ge v\) for the two available weights, using \(v=0\) for a single block. At most one member of each pair can be occupied. Therefore its factor in an upper bound for the **absolute** expansion evaluated at \(z\) is \(3+z^u+z^v\) for two blocks, or \(2+z^u\) for a single block. Taking the product only adds terms by ignoring compatibility across pairs. The optional clique vertex increases this bound by at most \(1+n(1+z)\le1+3n\).

Let \(C\) be the sum of \(u\) over the nonempty pairs. Call a pair bad if \(u-v<8\lceil\log_2(8d)\rceil\), and denote their number by \(b'\). A bad pair's factor divided by \(z^u\) is at most five. For every other pair this normalized factor is at most \(1+1/(2d)\), since both \(z^{-(u-v)}\) and \(z^{-u}\) are at most \(1/(8d)\). There are at most \(d\) pairs, so their combined good factors are at most two, by \(\sum_{j=0}^d\binom dj(2d)^{-j}\le\sum_{j\ge0}2^{-j}\). In particular,
\[
 \sum_\ell |c_\ell|z^{\ell-\alpha}
 \le (1+3n)2^{1+3b'+\lceil\max(C-\alpha,0)/8\rceil}.
\]
When \(16a\ge7\alpha\), the binomial ratio is at most \((9/16)^\delta\le 2^{-3\delta/4}\), using \((9/16)^4<1/8\). Factoring out \(z^{-\delta}\) leaves \(2^{-5\delta/8}\). The normalized discarded difference consequently has absolute value at most one for \(\delta\ge\lceil8T'/5\rceil\), where
\[
 T'=64+\lceil\log_2(1+3n)\rceil+1+3b'
       +\lceil\max(C-\alpha,0)/8\rceil+\lceil\log_2(2\alpha+1)\rceil.
\]
Each tail cutoff is independently sufficient, so the smaller required gap may be used. For all retained terms the replay evaluates the binomial ratios with directed integer rounding. Their endpoint bounds can be used throughout each rank interval because the ratios decrease with \(k\). Integer overflow, exhausted resource budgets, and undecidable interval signs cannot produce a success certificate. An undecided single difference flanked by nonnegative differences on the left and nonpositive differences on the right is compatible with either sign and preserves unimodality.
