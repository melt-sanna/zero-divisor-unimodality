# A positive subfamily of Rather's general-ring question

Let $R=\mathbb F_2\times A$, where $A$ is any finite commutative local ring whose nonzero maximal ideal $M$ satisfies $M^2=0$. Write $s=|M|\ge2$, $b=|A^\times|=(|A/M|-1)s\ge s$. The ordinary independence polynomial of the entire simple zero-divisor graph is unimodal.

**Counting.** The nonzero zero divisors are the four disjoint classes
$(1,0)$, $(1,M\setminus\{0\})$, $(0,A^\times)$, and $(0,M\setminus\{0\})$. Call these classes $D,E,B,C$ respectively. The class $C$ is a clique, adjacent to all of $D,E$, and has no edges to $B$. Upon omitting $C$, the only edges are those between $D$ and $B$. Splitting independent sets into those meeting $C$, those avoiding $C$ but meeting $D$, and all others gives

$$I(x)=(s-1)x(1+x)^b+x(1+x)^{s-1}+(1+x)^{b+s-1}.$$

**Unimodality.** Set $U_n=(1+x)^n+nx$ and $n=s-1$. For $n=1,2,3,4$, its coefficient lists are $(1,2),(1,4,1),(1,6,3,1),(1,8,6,4,1)$. For $n\ge5$, its quadratic coefficient is at least its linear coefficient $2n$, and the subsequent coefficients follow a binomial row. Thus $U_n$ is unimodal. Multiplication by $1+x$ preserves nonnegative unimodality: successive differences of the new coefficients are adjacent sums of successive differences of the old ones, so have at most one transition from positive to negative, with no later positive entry (extend coefficients by zero).

Factor $I=(1+x)^{s-1}(P+x)$ with $P=(1+x)^{b-s+1}U_{s-1}$. The preceding observation proves $P$ unimodal. Its linear coefficient is $b+s-1$, and its quadratic coefficient is $\binom b2+(s-1)(b-s+1)$. For $b\ge4$, the latter is at least $b+s$, since $\binom b2\ge b+1$ and $b-s+1\ge1$. Raising the linear coefficient by one preserves unimodality. For the remaining possibilities $(b,s)=(2,2),(3,3)$, the coefficients of $P+x$ are respectively $(1,4,2)$ and $(1,6,5,1)$. A final application of the multiplication observation proves the claim.

This includes arbitrarily high embedding dimension, for example $A=k[t_1,\ldots,t_d]/(t_1,\ldots,t_d)^2$. It establishes a subfamily only. Priority for this exact positive statement has not been established and there is no Lean verification here. The original question is in [Rather, Section 3](https://arxiv.org/html/2606.04789v1#S3).

## An arbitrary finite ring times a growing field

**Theorem.** For every fixed nonzero finite commutative ring \(A\) with identity, the ordinary independence polynomial of \(\Gamma(A\times\mathbb F_q)\) is strictly log-concave at every interior index for all sufficiently large prime powers \(q\). The threshold can be chosen uniformly over all rings of any given bounded order. This permits arbitrary nilpotence, embedding dimension, and number of direct factors in the fixed ring.

**Exact decomposition.** Put \(h=q-1\), \(u=|A\setminus A^\times|\), \(d=|A|-1\), and \(L=hu\). Vertices with nonzero field coordinate form an independent set of size \(L\). The remaining vertices are \((a,0)\), \(0\ne a\in A\). For every independent subset \(J\) of these remaining vertices let \(m_J\) be the number of nonunits \(c\) of \(A\) for which \(ac\ne0\) for every \((a,0)\in J\). The full graph has polynomial
\[
 I(x)=(1+x)^L+\sum_{J\ne\varnothing}x^{|J|}(1+x)^{hm_J}.
\]
Indeed each such \(c\) permits exactly \(h\) choices of nonzero field coordinate, with no restrictions between the permitted vertices. For nonempty \(J\) the nonunit zero is excluded, so \(m_J\le u-1\). There are at most \(2^d\) summands and each shift is at most \(d\). In particular the degree is \(L\) once \(h>d\).

**Uniform coefficient bounds.** Write \([x^k]I=\binom Lk(1+e_k)\) for \(0\le k\le L\) and set \(T=L^{1/3}\). For a summand shifted by \(j\ge1\), the ratio to \(\binom Lk\) vanishes if \(k<j\). Otherwise its ratio is bounded above by
\[
 \frac{\binom L{k-j}}{\binom Lk}\cdot
 \frac{\binom{L-h}{k-j}}{\binom L{k-j}}.
\]
The first factor is \(\prod_{i=0}^{j-1}(k-i)/(L-k+1+i)\); the second factor is at most \(\exp(-(k-j)/u)\) by the falling-factorial formula, including the case that its numerator vanishes. For \(k\le2T+2\), the first factor is \(O(T/L)\), uniformly, because its first factor is \(O(T/L)\) and the remaining factors are at most one for large \(L\). For any \(k\) it is bounded by \(L^d\). Consequently, with \(A\) fixed,
\[
 \max_{k\le2T+2} e_k=O(L^{-2/3}),\qquad
 \max_{k\ge T-1} e_k\le 2^d L^d \exp(-(T-1-d)/u)=o(L^{-1}).
\]
All constants depend only on \(d,u\).

**Strict log-concavity.** At \(1\le k<L\) the binomial row's strict log-concavity ratio is
\[
 \frac{\binom Lk^2}{\binom L{k-1}\binom L{k+1}}
 =(1+1/k)(1+1/(L-k)).
\]
For \(k\le T\) this exceeds \(1+1/T\), whereas \((1+e_{k-1})(1+e_{k+1})=1+O(L^{-2/3})\). For \(k>T\) the ratio exceeds \(1+1/L\) and the error product is \(1+o(1/L)\). Since \(e_k\ge0\), both ranges give strict log-concavity for sufficiently large \(L\). Uniformity at bounded order follows from the bounds on \(d,u\). This argument also works for arbitrary graphs admitting the displayed decomposition with finitely many bounded shifts and linear losses in binomial exponents.

This is a paper proof, independent of the square-zero argument above. It gives no conclusion when all field factors stay small and the number of factors grows. Priority has not been established. In particular, comparison with general asymptotic independence-polynomial theorems remains necessary.
