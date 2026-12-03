# Three circulating strands, zero-loop transfer

We obtain two infinite families satisfying Conjecture 1. Take three strands named 0,1,2 and place a four-port switch on each of the pairs (0,1), (1,2), (2,0), in that order. Repeat this three-switch block. At the end join the top and bottom ends of strand 2 by an ordinary edge; the four other ends are the terminals. Count exactly two open routes and discard every detached circuit. Write C,I,X for the cap (both top ends paired), straight, and crossed terminal counts. The third strand survives between successive blocks and is closed only once at the end.

## Every finite number of ordinary uniform layers

Use a single unweighted quartic vertex at every switch. For every integer m>=1 the resulting ordinary gadget on 3m vertices has **I_m=X_m and C_m>I_m**. In particular the sorted signature belongs to S. For one block the raw counts are (10,6,6); for two they are (252,120,120). This statement concerns arbitrary m, by the rational series below.

Use the fifteen perfect matchings on six exposed strand ends: six permutation diagrams and nine diagrams with one through strand. In chaining two diagrams, form paths between their exterior ends; a wholly internal circle makes the product zero. For a switch on i,j, right multiplication is by 1+S_ij+E_ij, where S transposes the two strands and E joins their top ends to each other and their bottom ends to each other. Use their ordered product Q for one block. The final linear map L joins the two ends of strand 2 and again discards closed circles. From the identity diagram v one obtains the column L Q^m v=(C_m,I_m,X_m).

Exact elimination on the fifteen diagrams gives Q^5 v=-64Qv-216Q²v-124Q³v+27Q⁴v. The accompanying checker constructs and verifies the reachable dependence by exact linear algebra without fitting scalar counts. Applied to the initial five values it gives

    sum (I_m-X_m) z^m = 0,
    sum (C_m-I_m) z^m = 4z(1+6z+44z²)/[(1+z)(1-8z)(1-20z-8z²)].

All positive-degree coefficients of the latter are strictly positive. Indeed 1/[(1+z)(1-8z)] has positive coefficients (8^(n+1)-(-1)^(n+1))/9; the last reciprocal also has positive coefficients. All boundary counts are nonnegative by construction, and there are valid straight systems at every m by extending one with straight switches. Equal smaller coordinates imply S since f(b)<=b. [Exact checker](brauer_finite.py) · [Output](brauer-finite-output.txt)

## Continuous weak switches with finite cumulative strength

Replace each switch by weights (1,t/m,t/m) on straight, crossed, cap, for fixed t>0, then take m blocks. For sufficiently large m these local weights are in S by equal smaller coordinates; the source's Theorem 6 gives arbitrarily close ordinary-gadget realizations. An elementary explicit version for (1,1/j,1/j) is repeated two-glue yielding (j,1,1), and choosing j_m near m/t gives the same limit. In the finite-dimensional diagram algebra the repeated product converges to exp(t G) with G=sum_{i<j}(S_ij+E_ij). This follows by expanding one block as 1+(t/m)G+O(m^-2) and taking its m-th power. Normalized terminal signatures converge as the three limiting weights have positive sum.

The invariant five-dimensional basis consists of orbit sums under simultaneous relabelling of the strands: identity, transpositions, 3-cycles, one-through diagrams whose top/bottom through labels agree, and those whose labels differ. Direct multiplication gives the reduced G and final closure in the [exact transcript](brauer-three-output.txt). Put u=exp(t). Multiplying each terminal weight by the same positive factor 3u³ yields

    C=2u²(u-1)²(u⁴+2u³+2u²+2u+2),
    I=u⁸+4u³-4u²-1,
    X=u⁸-4u³+2u²+1.

Both differences I-X=2(u-1)(4u²+u+1) and C-X=(u-1)³(u+1)³(u²+1) are positive. Moreover

    X²-I(C-X) = 2u²(u-1)⁴
      · (u⁸+4u⁷+10u⁶+14u⁵+14u⁴+12u³+8u²+2u+1) > 0.

Thus if the sorted weights are A>=B>=D, then D=X and A(B-D)<=I(C-X)<D²: if A=C>=I, subtracting the left expression from I(C-X) gives (C-I)X. The stronger algebraic inequality implies membership in S as [shown here](RESULT.md). Hence **no value of the cumulative weak-switch intensity t>0 can put this bypass protocol outside S**. Its normalized limits as t goes to 0 and infinity are respectively (C,I,X)=(0,1,0) and (1/2,1/4,1/4). Unequal pair intensities and different repeated switch orders are not covered. [Matrix calculation and polynomial identity checks](brauer_three.py)
