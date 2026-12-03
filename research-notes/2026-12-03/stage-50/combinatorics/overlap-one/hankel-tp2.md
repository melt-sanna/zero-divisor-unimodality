Universal order-two Hankel positivity.

Write d=a+b+g and let u_j(t) count terminal rank states after j copies,
with u_1(b)=1, b<=t<=jb. Put
A_j(t)=C(jd-t+a,a), B(t,s)=C(s,b) C(t+b-s+g-1,g-1), for b<=s<=t+b,
and zero otherwise. Then u_(j+1)=(u_j A_j) B. The kernel B is TP2:
the nonzero diagonals are the log-concave sequence C(k+g-1,g-1), k>=0,
and the remaining factor C(s,b) only scales columns. The ratios A_(j+1)/A_j
are increasing in t on the old support: each factor (jd-t+l+d)/(jd-t+l),
l=1,...,a, increases. This gives by induction u_(j+1) >=_lr u_j
(monotone likelihood ratio): the starting distribution is concentrated at
the left endpoint; if u_j >=_lr u_(j-1), multiplying their entries by
A_j,A_(j-1) preserves the order, and right multiplication by B preserves
it by the two-by-two Cauchy--Binet formula. The old and new supports
are contiguous and the new right endpoint extends the old one.

The total offspring per state is W_j(t)=A_j(t) C(t+b+g,t), by Vandermonde.
This function increases on [b,jb]: the consecutive ratio is at least one
iff (b+g)(jd-t)>=a(t+1). For consecutive t<=jb-1, jd-t>=j(a+g)+1,
while t+1<=jb, giving strict inequality. For t in the previous support
W_j(t)>W_(j-1)(t) if a>0. Therefore, writing M_j=sum u_j(t), we get
M_(j+1)/M_j = E_(u_j/M_j) W_j >
E_(u_(j-1)/M_(j-1)) W_(j-1)=M_j/M_(j-1).
Here the expectation comparison uses likelihood order implying stochastic order.
Thus ALL 2 by 2 minors of the infinite Hankel matrix (M_(i+j+1)) are
strictly positive (multiply consecutive ratio comparisons for arbitrary
row and column separations). This includes all shifts, for all positive
a,b,g. TP2 of state evolution alone does not show order 3.
