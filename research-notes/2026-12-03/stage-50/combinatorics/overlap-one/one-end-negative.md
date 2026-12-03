# One fixed endpoint can destroy positivity in a rooted family

Use the stipulated one-end recurrence U_0=y^e/e!, U_{r+1}=I^g[y^b(1-zy)^a U_r], with e=g+b, d=a+b+g, K=d+1, and C_r=(dr+K)! e! U_r(1)/K!. For a=1,b=0,z=1 the first five C_r are

    1,
    2g(2g+3)/(g+2),
    3g(2g+1)(3g+4)/(g+2),
    4g(2g+1)(3g+2)(4g+5)/(g+2),
    5g(2g+1)(3g+2)(4g+3)(5g+6)/(g+2).

They follow directly by setting c[0]=1 initially and representing U_r as sum_i c[i] y^((r+1)g+i)/((r+1)g+i)!. Then each old c[i] contributes c[i] at i and -((r+1)g+i+1)c[i] at i+1 in the next array. Evaluating the Hankel determinant gives

    det H_3 = -2g²(g+1)²(2g+1)(6g⁴−209g³−898g²−1236g−560)/(g+2)³.

The quartic is positive for g>=39: its expansion about 39 has strictly positive coefficients. Consequently infinitely many genuine one-end conditional sequences fail at order three on the boundary z=1. This is a rooted family. It does not rule out a one-end proof restricted to a,b >= 1.

There are also failures at strictly interior left endpoint. Direct ordinary-power integration with Fraction arithmetic in one-end-certificate.py reproduces the following unshifted determinants:

    a b  g   z        order   determinant
    1 0  39  1        3       -26282330006400/68921
    1 0  60  99/100   3       -852265731401576328621297141/3723875000000000
    1 0  15  1/2      6       -100138572442205697048986457752821255910745597912300882448646889290625/49433741312
    1 0   3  1/256   13       strictly negative, checked exactly

A separate divided-power implementation one-end-search.py 18 computed the moments over the integers and screened both Hankel shifts using 125-digit normalized Cholesky. Its 236 genuinely two-sided cases combined (a,b)=(1,1),(1,2),(2,1),(1,5),(5,1),(2,4),(4,2),(1,10),(10,1),(2,2) with g=1,2,3,6,15,60 and z=1,3/4,1/2,1/4, omitting (1,1,3). None gave a negative candidate. Additional 210-digit checks through order 80 at z=1,15/16 for (a,b,g)=(1,1,4),(1,1,10),(1,1,1000),(1,2,1000),(2,1,1000),(1,1,1),(1,1,2),(2,1,3) were also negative searches. These searches do not certify general positivity.
