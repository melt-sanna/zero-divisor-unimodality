Let m_n=M_(n+1), R_n=m_(n+1)/m_n. For n>=1 compare W_(n+1)
to W_n on the support of u_n. The TP2 stochastic comparison gives
 R_n/R_(n-1) >= min_(b<=t<=nb) W_(n+1)(t)/W_n(t)
 = prod_(l=1)^a [1+d/(nd-b+l)], d=a+b+g.
The minimum occurs at b. Convexity of x -> log(1+d/x) (x>0) gives
 R_n/R_(n-1) >= [1+1/(n+((a+1)/2-b)/d)]^a.
Reversing positions and complementing ranks exchanges a,b. Set A=max(a,b),
B=min(a,b), delta=((A+1)/2-B)/d. Since B>=1, delta<1/2. Thus
 R_n/R_(n-1) > [1+1/(n+1/2)]^A, all n>=1.
This also proves [1+1/(n+1)]^A, or [1+1/j]^A for j=n+1
in M_(j+1)/M_j versus M_j/M_(j-1). If A<=2B-1, delta<=0.

For leading k by k Hankel at shift s, normalize diagonal to 1. The
required consecutive ratio-growth indices n lie in [s+1,s+2k-3]:
adjacent correlation H_(i,i+1) = sqrt(R_(s+2i)/R_(s+2i+1)).
Suppose R_n/R_(n-1)>=Q>1 throughout this interval.
Correlation at distance e is at most Q^(-e^2/2), by telescoping
the e^2 second differences. In particular write v=Q^(-1/2).

For k=3, normalized correlations x=H01,y=H12,z=H02 obey z<=xy,
by monotonicity of R. The determinant is 1-x^2-y^2+z(2xy-z).
Hence Q>=2 suffices, with strict positivity even at equality.

For k=4, decompose a real test vector into positive/negative coordinates.
Within each sign class all off-diagonal contributions are positive.
It suffices that the off-diagonal rectangular block between the sign
classes has operator norm <1, uniformly over sign partitions.
For singleton partitions Frobenius bound sqrt(2v^2+v^8) suffices.
For alternating two-two the block, up to transpose/reordering, is bounded
entrywise by [[v,v^9],[v,v]], whose norm is at most phi*v+v^9
(phi=(1+sqrt(5))/2, norm of [[1,0],[1,1]]).
For the partition {0,1}|{2,3} the block is bounded by
[[v^4,v^9],[v,v^4]], Frobenius norm <=sqrt(v^2+2v^8+v^18).
For {0,3}|{1,2} the bound has norm v+v^4.
Each bound is <1 when Q>=27/10 (direct substitution). This improves on
generic Gershgorin bounds without running any parameter enumeration.
For s=0,1 respectively the worst n are 3,4 for k=3 and 5,6 for k=4.

The resulting sufficient thresholds A at s=0,1 are respectively 3,4 for k=3 and 6,7 for k=4.
