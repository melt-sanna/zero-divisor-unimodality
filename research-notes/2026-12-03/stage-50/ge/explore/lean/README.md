# K4 four-terminal signature, fully quantified Lean check

The [Lean source](K4.lean) formalizes the K4 gadget with a single terminal at each vertex. Each of its four local preferred transitions is independently chosen, with weight k_i >= 1; each alternative has weight 1. The 81 choices are the four base-three digits of d : Fin 81. All four strengths are real. A function on natural numbers is used for notation; only its entries 0,1,2,3 enter the four-site product. Each site's common scaling to (1,1/k_i,1/k_i) cancels in the normalized signature.

The route computation numbers the terminal as port zero and the three neighbors in increasing vertex order. The three local matchings on ports 0,1,2,3 are exactly XOR with 1,2,3. Starting at terminal zero and then the first remaining terminal, the algorithm follows both matched paths. Eight local matching pairs must be used for a valid routing, so eight steps per path suffice. Timeouts have a sentinel end and are explicitly rejected. The function actualRoutes enumerates all 81 transition settings from these walks. The function raw sums the actual product weights of the accepted settings. The lemma routes_ok identifies three compact route lists used during algebraic reduction with the traversal.

K4.all_cases checks the finite coefficient certificates by kernel reduction on all choices of d and j; there is no imported Python coefficient certificate. Polynomial-evaluation lemmas transport the check to four independent nonnegative real variables x_i=k_i-1. K4.full gives the strong inequality 484 + a b <= C² + max(a C,b C) for any nominated channel C and the two other counts a,b. Setting C to the least count gives the ordered inequality from the mathematical proof.

K4.conjecture_K4 additionally formalizes the exponential bound itself. It proves the published expression using beta equal to the smaller of the other two normalized counts and gamma equal to the nominated normalized count. Choosing the least channel as gamma makes beta the middle channel, precisely as in the conjecture. The proof includes positivity of every actual route sum and the analytic estimate 1-t <= (1+t) exp(-2t) for t>=0. Constructing ordinary gadgets for the integer site weights is outside the Lean statement; the theorem covers their abstract K4 macro-level route weights.

## Reproduction

Use the project toolchain and its already-built mathlib dependencies. From PowerShell, run [verify.ps1](verify.ps1). The script resolves the project root relative to its own location, prints the Lean version and checks K4.lean from that root. On this Windows system it selects the user's elan-managed lake executable. The six narrow imports at the start of the source avoid depending on the aggregate Mathlib.Tactic module. Computation time is dominated by kernel reduction of all finite coefficient checks.

The [execution transcript](verification.txt) records the compiler version and the two public theorem axiom reports.
