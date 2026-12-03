# Full inverse Z after deleting a projective subspace

Let \(G_n(t)=Y_{PG(n-1,q)}(t)\), \(G_0=1\), and write \({n\brack j}\) for the Gaussian coefficient over \(q\), zero outside its natural range. Let \(D\) be the complement of a fixed \(w\)-dimensional vector subspace \(W\) inside rank \(r\) projective geometry. For each \(f\)-space \(X\) meeting \(W\) in dimension \(d<f\), put

\[
N_{fd}={w\brack d}{r-w\brack f-d}q^{(w-d)(f-d)},\qquad
P_{fd}=1+\sum_{1\le j<f/2}\left({d\brack j}-{d\brack f-j}\right)t^j.
\]

The first factorization chooses the intersection, the image in the quotient, and a linear map. The KL formula follows by palindromicity of ordinary Z: every nonempty upper interval is projective, and the number of rank-\(j\) surviving subflats is \({f\brack j}-{d\brack j}\) for \(j>0\).

Writing \(a_0=|\mu_D(\varnothing,E)|\) as in first-gap.md, the full answer is

\[
Y_D=a_0t^r+\sum_{f,d}(-1)^{f+1}N_{fd}P_{fd}G_{r-f}.
\]

Indeed on intervals with nonempty bottom the KL function equals one. Thus for each nonbottom \(F\), \(P^{-1}(0,F)=-\sum_{0<X\le F}P(0,X)\mu(X,F)\). Substituting this into the signed inverse-Z flat formula and interchanging \(X,F\) leaves the projective inverse Z for the interval above \(X\).

**Exact results.** The first twelve ranks satisfy strict coefficient log-concavity at every interior index for every prime power \(q\) and every \(0\le w<r\). For \(2\le r\le12\), subspace_certificate.py verifies 307 Newton expansions at \(q=2\) with positive constant and nonnegative coefficients. For the degree bound, \(\deg N_{fd}\le f(r-f)\), by the orbit count (or directly subtract the Gaussian degrees). Every coefficient of \(P_{fd}\) has degree at most \(\binom f2\), and every coefficient of \(G_{r-f}\) has degree \(\binom{r-f}2\). Hence each gap has degree at most \(r(r-1)\). The endpoint \(a_0\) has the same coefficient degree bound by its Möbius sum. Positivity of the coefficients follows directly from the nonnegative flat formula and a surviving flat in each rank. With no rank bound on the inputs, subspace.py provides the exact algorithm and a second calculation by inverse-Z palindromicity. They agree on 2,926 parameter triples through rank 20. For example \(AG(5,2)\) has coefficients \(9765,32768,51584,58280,51584,32768,9765\).

## An unbounded-rank extension to nonflat deletions

Delete any set \(S\) of \(m\) points containing at most \(q-1\) points of every projective line. Then inverse Z is strictly log-concave in every rank \(r\ge2\). In particular, every deletion of at most \(q-1\) points qualifies, regardless of its incidence geometry.

To see this, each line retains at least two points. Taking lines through any surviving point in a subspace shows that every subspace of dimension at least two is spanned by its surviving points. Only the \(m\) individual atoms are lost. In any restriction to a surviving \(f\)-space, the number of missing subflats is the number of missing points there at rank one and zero in every higher rank. Consequently its ordinary KL polynomial is \(1+m_Xt\) for \(f\ge3\), and one for \(f\le2\), by ordinary Z palindromicity as above. The bottom Möbius number is likewise its ambient value minus \(m q^{\binom{r-1}2}\), by Möbius inversion after removing atoms. In the full inverse-Z formula above, sums of \(m_X\) over fixed-dimensional \(X\) count each deleted point equally. Missing rank-one summands also depend linearly on \(m\). Therefore

\[
Y_{PG\setminus S}=G_r+m(Y_{PG\setminus e}-G_r).
\]

Relative to the positive ambient coefficients the ratios are \(1+m(R_j-1)\), where \(R_j\) is the strictly concave sequence in result.md. The endpoints are positive since the complement is loopless and spans the full rank, and connectedness is unnecessary for positivity of the absolute Möbius number. Concavity now gives positivity and log-concavity; multiplication by the strictly log-concave ambient sequence proves the claim. The empty deletion follows directly from the ambient sequence.
