# The first inverse-Z inequality for complements of projective flats

Let \(M=PG(r-1,q)\setminus PG(w-1,q)\), where the deleted points form an entire projective flat and \(0\le w<r\), \(r\ge3\). This includes affine geometry when \(w=r-1\). Write \(a_i\) for its inverse-Z coefficients and \(b_i\) for those of the ambient projective geometry. Then \(a_2\le b_2\) and \(a_1^2>a_0 b_2\), proving the first strict inequality for this entire family.

Every vector subspace \(F\) not contained in the deleted subspace \(W\) is spanned by its surviving points: if \(v\in F\setminus W\) and \(x\in F\cap W\), both \(v\) and \(v+x\) survive. Thus every nonbottom upper interval is the original projective interval. Put \(m_s=q^{\binom{s}{2}}\) and \([s]_q=(q^s-1)/(q-1)\). Then \(a_1=([r]_q-[w]_q)m_{r-1}\). Möbius inversion on the full lattice gives

\[
a_0=\left|\sum_{X\le W}\mu_{\rm PG}(X,E)\right|
=m_r\prod_{j=r-w}^{r-1}(1-q^{-j}).
\]

Indeed the analogous signed sum over \(X\le W\cap F\) equals the new bottom Möbius function at \(F\): summing it over all \(F\le G\) is zero for \(G\not\le W\), while the terms indexed by \(F\le W\) total one. The displayed product follows from the finite Gaussian binomial theorem.

For any simple loopless matroid, palindromicity and the degree bound for inverse KL give

\[
a_2=\sum_{\mathrm{lines}\ L} (|L|-1)|\mu(L,E)|
+\sum_{\mathrm{planes}\ H} (\#\mathrm{lines}(H)-\#\mathrm{points}(H))|\mu(H,E)|.
\]

The rank-three inverse KL coefficient follows by equating the two middle inverse-Z coefficients in that rank. In the deletion, each line meeting \(W\) in one point loses one unit from its line weight; a line contained in \(W\) loses its entire weight \(q\). For each surviving plane \(H\), its plane weight is zero if disjoint from \(W\), one if the intersection is a point, and \(q\) if the intersection is a line. In the latter two cases this is exactly the number of lines of \(H\) meeting \(W\) in one point divided by \(q+1\). If there are \(N\) such lines globally, the added plane contribution is \(N[r-2]_q m_{r-3}/(q+1)\), while the loss in line contributions is at least \(N m_{r-2}\). Since \([r-2]_q/q^{r-3}<q/(q-1)<q+1\), this proves \(a_2\le b_2\).

Put \(u=1/q\), \(d=r-w\). The ambient coefficients are \(m_r {r\brack i}_u\), hence

\[
\frac{a_1^2}{a_0 b_2}
=\frac{(1+u)(1-u^d)^2}{(1-u^r)(1-u^{r-1})\prod_{j=d}^{r-1}(1-u^j)} .
\]

If \(w=0\), strictness follows immediately from Gaussian log-concavity. Otherwise cancel one factor \(1-u^d\). For \(d\ge2\), the remaining numerator is at least \((1+u)(1-u^2)>1\) for \(0<u\le1/2\), and the denominator is below one. For \(d=1\), the numerator is \(1-u^2\), and the remaining product in the denominator includes \(1-u^2\) because \(r\ge3\). This proves strictness. The higher inverse-Z inequalities for arbitrary deleted subspaces do not follow from this argument.
