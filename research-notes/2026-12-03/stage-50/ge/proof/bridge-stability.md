# Stability excludes the full bridge-limit segment

Use the q matrix and six equal permutation weights t in [bridge-limit.md](bridge-limit.md). Number left ports 0,1,2 and right ports 3,4,5. For the matching polynomial H = sum_M w_M product_{ij in M}(x_i+x_j), specialize (x1,x2,x4,x5)=(-5,4,-1,0). In the two remaining coordinates x=x0, y=x3 the polynomial becomes A+B x+C y+D xy with

    A = 5940 + 40t       B = 522 - 118t
    C = -6140 - 38t      D = -502 - 4t.

If H is real stable, specialization to real coordinates preserves stability or gives zero (by taking the limit from the upper half-plane). For the surviving nonzero bivariate polynomial, stability requires BC-AD >= 0: the imaginary part of y=-(A+B x)/(C+D x) is (AD-BC) Im(x)/|C+D x|². Direct expansion instead gives

    BC-AD = -223200 + 748524t + 4644t².

The expression is increasing for t>=0. At t=1/10 it is -14830116/100. Hence the entire closed segment fails the necessary stability condition for an ordinary six-port network. Continuity also excludes approximating any point of this segment by normalized ordinary signatures. The single specialization does not give a universal linear minor bound or resolve the original four-terminal conjecture.

Run python bridge_stability.py for the independent matching expansion with exact integer coefficients.
