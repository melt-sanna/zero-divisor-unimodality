# Two wires exclude the positive six-port induction witness

Use two independent copies of the positive integer matching table in [stable-induction.md](stable-induction.md). Label the first copy 0 to 5 and the second 6 to 11 in the same order. Join 0 to 7 and 2 to 11. Sum over the two matching choices, discarding internal cycles. The remaining eight ends have labels (1,3,4,5,6,8,9,10).

Take the two free variables x at terminal 1 and y at terminal 4. On the remaining labels (3,5,6,8,9,10) set the variables to (-2,-2,-1,2,0,2). Direct integer expansion of the boundary polynomial is

    -3360 + 888 x + 10072 y - 17280 xy.

Its Rayleigh difference 888*10072 - 3360*17280 = -49116864 is negative. The coefficient calculation uses exactly 15² diagram pairs, follows each open trace, rejects a pair if any vertex remains on a closed trace, and expands the four resulting endpoint factors. See [the exact certificate](stable_replicas_verify.py). By [the ordinary boundary stability theorem](../proof/boundary-stability.md), the composed diagram cannot be ordinary. Since the construction is homogeneous quadratic in the original weights, the strictly negative sign also excludes limits of normalized ordinary six-terminal signatures. This excludes a previously stable, full-support table with all fifteen closures in S.

## One wire and tree assemblies

Connecting a single terminal from each of two disjoint matching laws of any arities always preserves boundary stability. Identify the two terminal variables with z in the product of the two polynomials and extract the coefficient of z. On each diagram the only affected factors are (z+x)(z+y), giving exactly the new path factor x+y. No internal loop is possible at a bridge. Diagonalization, differentiation and substitution z=0 preserve real stability or zero. Iterating proves that no assembly along a tree of single wires can disqualify any stable matching law. Two inter-copy wires are therefore the minimum for the positive-table certificate.

## The partial-transposition witness

For the distinct five-transposition witness, floating-point tests sampled every one of the 450 two-wire and 2400 three-wire wirings of two copies. Each ordered pair of free variables taken in ascending order was tested at 5000 signed integer assignments drawn from {-20,-10,-5,-3,-2,-1,0,1,2,3,5,10,20}. A separate multi-start coordinate minimization tested all these wirings with 90 random free-variable pairs and initializations per arity, minimizing over each projective coordinate until a sweep limit of 15. Neither calculation isolated a negative Rayleigh difference. This is exploratory evidence; the real stability of all these assemblies and realizability of this second law are unresolved. See [the optimizer](stable_replicas_opt.py).
