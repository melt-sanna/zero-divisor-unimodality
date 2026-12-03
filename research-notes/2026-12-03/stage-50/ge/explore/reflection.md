# Reflection axis: seven is the first failing length for unrestricted half laws

Take r odd ordinary switches on the north–south axis. At each site the two lateral incidences go to opposite half networks. Write p for a law on perfect matchings of the r axial ports and one exterior half terminal. The two halves use the same p independently. Reflection forces equality of the two adjacent-channel counts, A=B; write C for north–south paired and west–east paired. **For every nonzero nonnegative p at lengths 1,3,5 the complete normalized signature lies in S. At length 7 there is an explicit p with C/A=10/19 outside S. That p cannot be the exact valid matching law of any ordinary half gadget.** These are statements about the relaxation and its limits, not an ordinary Ge counterexample.

For x=C/A<1 the Ge condition is equivalent to 1/(1+x)<=atanh(x), by substitution of the two equal larger counts in the raw criterion. If x>=1 the smaller two coordinates agree, so membership holds. There is always at least one valid setting for each matching used on both halves (or use the explicitly checked positive raw forms at the small lengths).

## All lengths in the one-moving-domino family

Write r=2m+1, number the axis sites 0,...,2m, and let D_s, 0<=s<=m, attach the half terminal to site 2s. Pair all other sites in adjacent consecutive pairs, left and right of this defect separately. For two fixed patterns D_s,D_t, put d=|s-t|. Their axial count C and half-sum of the two adjacent counts are

    C(s,t) = 6^(m-d) 4^d,
    A_sym(s,t) = (1+d) 6^(m-d) 4^d.

There are m-d common dominoes outside the two defects. Each produces two quartic vertices joined by three parallel edges (one axial and two lateral), with one external axial edge at each end. Exactly 3·2=6 transitions extend the unique valid through path: choose its first parallel edge, then choose a different parallel edge for the opposite terminal to ensure all three are used. Suppress all common dominoes. Between defects lies a chain of 2d+1 quartic vertices, whose consecutive vertices are joined by the axial edge and one lateral edge, hence two parallel edges. Its two endpoint pairs consist of one axial and one half terminal each. The three weights in the local identity/exchange/cap order are 2^(2d), 2^(2d), (2d+1)2^(2d): expand (I+S+E)^(2d+1) with S²=I, SE=ES=E and E²=0 (a detached circuit is discarded). The pure axial channel is a through channel; one adjacent channel is the cap and the other is through. The coincident-defect case has one remaining quartic vertex and is included. The direct half-edge checker independently checks all ordered defect pairs through length seven.

For uniform p on the m+1 dominoes, the ratios at r=1,3,5,7 are respectively 1, 5/7, 59/99, **10/19**. In particular 3C>=2A already fails at r=5. At r=7 the normalized output in adjacent, adjacent, axial order is (19/48,19/48,10/48). Strict violation follows from atanh(x)<=x+x³/[3(1-x²)]<1/(1+x) at x=10/19.

There is also a sharp all-length bound within this domino family. After canceling 6^m the two Toeplitz kernels are t^|s-t'| and (1+|s-t'|)t^|s-t'|, t=2/3. Their Fourier multipliers are F=(1-t²)/(1-2t cos(theta)+t²) and F+t dF/dt. The ratio of the second multiplier to the first is increasing in cos(theta), as the derivative of the theta-dependent term is 2t(1-t²)/(1-2t cos(theta)+t²)^2. Its maximum is at zero and equals 17/5. Integrating against the nonnegative squared Fourier polynomial of any finitely supported real coefficient vector proves A_sym<=17C/5. For uniform laws on growing consecutive supports, dividing the two Toeplitz sums by their common support size and using absolute summability gives ratio C/A tending to **5/17**. This is the infimum over all lengths and laws on these dominoes.

## Why the exhibited half law cannot be realized exactly

In the seven-site half name the exterior end 7. On just *one half*, glue 0 to 2 and 4 to 6. For s=0,1,2,3 respectively, all four D_s survive with no closed circuits, and their four-terminal channel labels are (2,2,0,0). Thus the uniform four-domino law would produce the standalone signature (1/2,0,1/2).

This is excluded by elementary support, without assuming the Ge conjecture. In a connected ordinary four-terminal graph a valid pair of trails covering all edges must share a vertex. Switching at a shared visit of the two trails produces each of the other two terminal pairings with no closed circuit. Thus any positive signature of a connected ordinary graph has all three channels positive. In a disconnected graph with a valid completion, both trails are in their own components if the terminals are separated across components, so only one boundary pairing is possible. Edge-free components have no effect. Consequently exactly two positive channels are impossible for an ordinary uniform graph. This support argument does not give a size-independent quantitative obstruction to approximation.

## Certified small-r copositivity

Index half-matchings recursively by pairing the smallest remaining site with each available partner in increasing order. The axial kernels were computed by tracing from the four terminal ends for all 3^r local settings. Accept only when the two terminal trails use all 2r local pairs. For r=3, writing the probabilities as x,y,z, the exact expression 7C-5A equals 12(x-z)²+40y²+4y(x+z); hence the uniform endpoint mixture attains the sharp lower ratio 5/7.

For r=5, **C/A>=7/12 for every law on the 15 matchings**, not just the displayed three-domino support. Set D=24 C_matrix - 7 A2_matrix, with A2 the sum of the two adjacent-channel matrices. Start with the nonnegative orthant. If every bilinear entry on its pair of generating rays is nonnegative, the quadratic form is nonnegative throughout that cone. Otherwise choose a negative cross entry between generators u,v and split the cone into the two cones that replace respectively u or v by u+v. They cover the original cone by comparing the two coefficients. New bilinear entries are integer sums. The complete successful proof tree has 919 nodes, 460 terminal cones and maximum depth 13. A floating-point heuristic only chooses which edge to split; success depends on exact arbitrary-precision integer signs at every terminal cone. At x=7/12 the lower bound atanh(x)>=x+x³/3>1/(1+x) certifies strict membership. [Certificate checker](reflection_copositive.py) · [Output](reflection-copositive-output.txt)

## Ordinary finite search and reproduction

A separate search started with four real disjoint wires (eight ports) and inserted three- or four-or-more-site sequences of ordinary-realizable switches on pairs of current ports, using any orientation of the (k,1,1) gadgets and other exact previously constructed signatures. It optimized the full reflected C/A directly over 140 randomized coordinate searches. The smallest endpoint was 0.6906679275, verified by integer contraction and above the genuine-violation threshold. This search does not decide all ordinary half gadgets. [Search code](reflection_search.py) · [Exact output](reflection-search-output.txt)

The zero-dependency [Python domino checker](reflection_domino.py) verifies the seven-site violation and its single-half support obstruction from actual traces. [Output](reflection-domino-output.txt). To generate all small-r kernels, compile [reflection.c](reflection.c) as a shared library and pass its absolute path to [reflection.py](reflection.py); the arrays are written beside the library. On Linux, for example:

    cc -O3 -shared -fPIC reflection.c -o /tmp/ge-reflection.so
    python reflection.py /tmp/ge-reflection.so 7
    python reflection_copositive.py /tmp/ge-reflection-5.npz
    python reflection_search.py /tmp/ge-reflection-7.npz

The actual Windows run used the existing toolchain clang with -O3 -fno-stack-protector -nostdlib -shared -Wl,--entry,dll_entry, producing a DLL in the temporary directory. The full matrix census is in [reflection-output.txt](reflection-output.txt). No Lean formalization is claimed.
