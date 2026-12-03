# Two identical marked six-ports: exact closure tests and a selection obstruction

No ordinary counterexample was found. The following obstruction bounds the proposed two-peak criterion; it does not forbid a violation after a closure which amplifies other matching contributions.

## A necessary separation of the conditional distributions

Normalize the six-port's 15 valid matching weights to one. Let C be the mass in which the marked ports are paired, O=1-C, and let alpha and beta be the conditional three-channel distributions given cap and open respectively; in the open case connect the two marked ports to define its resulting four-terminal channel. The unordered pair of distinct channel labels i,j has the specified two-peak mass fraction

    R_ij = [2C/(1+C)] (alpha_i beta_j + alpha_j beta_i).

If delta is the total variation distance of alpha and beta, then

    R_ij <= [C/(1+C)] (1+delta²).

Indeed put m=(alpha+beta)/2 and h=(alpha-beta)/2. The parenthesized overlap is 2m_i m_j-2h_i h_j <= 1/2+delta²/2: the first term is at most 1/2, and each |h_i| is at most delta/2. This is sharp for the relaxation to arbitrary conditional probability laws by taking opposite binary distributions with weights (1+delta)/2 and (1-delta)/2. In particular exceeding R=0.779917 requires C>0.779917/(2-0.779917) and delta>sqrt(2·0.779917-1), about 0.6392 and 0.7482 respectively. If C=0 there are no such peaks; if O=0 the doubled gadget has no valid completion.

## When the six-port is a one-through outer product

On three strands consider any six-port distribution supported on one-through diagrams H_uv with top through label u and bottom through label v independent, with laws p and q. The other two ports at each end are paired there. No membership assumption on p or q is needed.

* For a marked pair at the top, let r be the unmarked top port. The cap event is u=r. Upon either conditioning on cap, or conditioning on open and joining the marked ends, the remaining top port r is joined to bottom port v. Thus alpha=beta=q, and every two-peak fraction is <=C/(1+C)<1/2. The bottom case is symmetric.
* For one marked top and one marked bottom port let x,y be their through-label probabilities. Now C=xy, and every cap has the single channel that pairs the remaining two top ports together and the two bottom ports together. For an open case to produce one of the other channels, both through labels must miss their marked ports. Consequently R_ij <=2C(1-x)(1-y)/(1-C²). Since x(1-y)+y(1-x)<=1-C, AM–GM bounds C(1-x)(1-y)<= (1-C)²/4. Combining this with R_ij<=2C/(1+C) gives R_ij<=min(2C,(1-C)/2)/(1+C)<=1/3, splitting at C=1/5.

Thus no such product, at any cut, can approach the proposed 0.779917 target. By the [three-strand mixing theorem](strong-strip.md), uniformly positive strips with bounded gaps between changed strand pairs converge exponentially in distance to such product laws, whose six individual endpoint probabilities are uniformly separated from zero. Every marked O is then bounded below, so continuity makes the 1/2 (or 1/3 for mixed marks) upper bound applicable up to an exponentially decaying error. Singular-strength, short, and poorly mixing strips remain outside that asymptotic conclusion.

## Direct tests on realizable six-ports

The [checker](two_copy.py) represents every one of the 15 matchings; any internal closed circuit gives weight zero at once. It searches over three-strand switches with any gate orientation. The integer triples include (k,1,1) and all permutations, the two-glues producing (5,4,3) and (13,6,5), and stronger actual cascades, with n repeated switches of type (k,1,1) in the straight/swap/cap basis. Their integer triple is

    (((k+1)^n+(k-1)^n)/2, ((k+1)^n-(k-1)^n)/2, n(k+1)^(n-1)).

This follows from S²=I, SE=ES=E and E²=0 in the zero-loop two-strand algebra. Hence every tested local triple is realizable up to a common positive scalar by ordinary unweighted four-valent gadgets.

For each of the 15 possible marks, wire the copies in both seam orders and check all 210 deterministic choices of two further disjoint wires on the eight residual ports. Every combined matching is traced from the four final ends and discarded if a loop is left behind. Symmetrizing the quadratic forms under interchange of copies and quotienting terminal channel permutations leaves 156 distinct three-output tests per mark. Both operations preserve the Ge inequality.

150 candidate words were optimized for the two-peak fraction; the best reached 0.2993044973. The top 35 then received every direct closure test. A separate 60-start optimization directly maximized the final normalized asymmetry (beta-gamma)/(beta-f(beta)), screening at B/A>=0.10 for that numerical objective. Its best score was 0.9798347655, below the violation threshold 1. Every resulting endpoint of this optimization underwent all closure tests as well, without the B/A cutoff. The 222,300 individual checks (including candidate repeats) used exact integer triples: 209,611 satisfied the stronger A(B-C)<=C² and 12,689 were certified by finite rational lower partial sums of atanh(C/A). This finite search does not prove a general six-port inequality. Reproduce with Python, NumPy and SymPy from the project root:

    python stage-50/ge/explore/two_copy.py

[Actual output with exact best two-peak ratio](two-copy-output.txt)
