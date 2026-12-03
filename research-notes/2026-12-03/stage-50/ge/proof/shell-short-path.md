# Exact short-path radius for the five-vertex shell

Use the shell and ten stub labels of [the one-contact result](shell-ten-obstruction.md). A path with d exterior switches means a simple path from one shell stub to another containing d distinct ordinary quartic vertices (degree-two subdivisions may be ignored). At each switch the other two ends are arbitrary, including parallel edges or loops. Other exterior transitions may have arbitrary nonnegative weights.

**Theorem.** If the stubs have **different owners** and d<=5, every completion of positive total weight lies strictly in the original nonlinear region S. The radius five is optimal for a proof retaining only the specified path and allowing an arbitrary nonnegative matching distribution beyond it. A six-switch path from a stub of vertex 3 to the stub of vertex 4 has two far matchings whose equal mixture is strictly outside S. This is a failure of that convex relaxation, without a physical network realizing the mixed law.

**The first failure at distance two.** At d=1 even two stubs of the same owner 0,1 or 2 were safe. At d=2 this changes. For stubs (0,1) from owner 0, let 10,11 be the two unused ends of the first path site and 12,13 those of the second. The following fixed far matchings give raw shell rows

    (2,10) (3,12) (4,6) (5,9) (7,8) (11,13)   -> (448,176,176)
    (2,6) (3,9) (4,10) (5,12) (7,8) (11,13)   -> (176,448,176).

Their equal mixture has normalized signature (.39,.39,.22). Since .22 is strictly below the certified crossing c* between .220083 and .220084, the mixture violates the exact conjectured bound. The two matchings and the exponential comparison are independently checked in [the two-site output](shell-two-path-output.txt). A pair both owned by vertex 3 was already exceptional at d=0 and d=1. Therefore at d=2 the safe classes are exactly the different-owner pairs, up to shell symmetries.

**Finite proof for arbitrary exteriors.** On freezing everything outside the shell and the path, ignore settings with a detached circuit. The remaining far matching connects the eight other shell stubs and the 2d spare ends of the path. Compute each resulting raw row by summing all 3^d settings of the path and the ordinary shell settings. For d=2 we evaluated all 11!!=10,395 labeled far matchings in each pair class. For larger d, far matchings producing the same multigraph on the old shell owners and the ordered path vertices give identical counts, since swapping incident ends at an ordinary vertex permutes its three equally weighted transitions. The enumerator assigns all edges from the least remaining owner to nondecreasing partner owners, allowing loops; this exhausts precisely these multigraph representatives. The zero-loop trace version and a separate vertex-smoothing recurrence give identical sets of d=2 rows in all six representative classes.

The different-owner classes are shown below. Entries are rational lower bounds for the normalized gap (1-b)atanh(c/a)-b, rounded down in millionths. Here a>=b>=c. Every actual exterior is a convex combination of normalized rows with coefficient proportional to the raw row total. The hull checker clips each ordering chamber, takes a lower positive odd partial sum for atanh on each b-strip, and uses only rational arithmetic. At the close d=5 case for owners (3,4), the strip width is 1/10000 and the degree of the lower series is 31.

| Owners | d=2 | d=3 | d=4 | d=5 |
|---|---:|---:|---:|---:|
| two different members of {0,1,2} | 34413 | 22295 | 14168 | 8514 |
| member of {0,1,2}, vertex 3 | 73408 | 63676 | 54067 | 46192 |
| member of {0,1,2}, vertex 4 | 34413 | 22295 | 14168 | 8514 |
| vertices 3 and 4 | 13153 | 6929 | 2511 | 250 |

The d=5 tests covered 190,423, 267,219, 109,008 and 152,531 far multigraphs in table order. [Path tracer](shell_two_path.py) · [Independent smoothing verifier](shell_path_smoothing.py) · [d=3 results](shell-three-path-output.txt) · [d=4 results](shell-four-path-output.txt) · [Closest d=5 test](shell-five-path-output.txt) · [Other d=5 results 02](shell-five-02-output.txt), [06](shell-five-06-output.txt), [09](shell-five-09-output.txt).

**Sharp six-site relaxation example.** Take distinguished stubs a=6, b=9. Add a parallel spare edge on every neighboring pair of the six path sites, leaving one spare end at each end of the path. Start from either of the following virtual ten-stub matchings. Replace the a-partner connection by attaching that partner to the spare end adjacent to a, and similarly at b. All pairs avoiding a,b remain fixed.

    (0,2) (1,3) (4,7) (5,9) (6,8)    -> (552,216,216)
    (0,4) (1,5) (2,7) (3,9) (6,8)    -> (216,552,216).

The displayed counts omit the common factor 2^5. Indeed a doubled chain of length d has the within-end pairing d times as often as each other pairing: no turnback gives the two across-end pairings equally often; exactly one turnback gives the within-end pairing; two turnbacks trap a closed circuit. The normalized midpoint here is (16/41,16/41,9/41) with 9/41<c*. Inserting a looped two-ended splicing vertex into the path preserves its effective matching and doubles a row, so the obstruction persists at every greater length. The same doubled-chain method eventually gives an unsafe hull for every different-owner pair type, although the six-site example is the first for the uniform different-owner statement. [Exact doubled-chain comparisons](shell-chain-limits-output.txt).

**Size consequence.** If the exterior core is connected and all its branching vertices are ordinary quartic switches, any counterexample requires at least 15 exterior branching vertices. Indeed no direct wire or shared attachment between different owners is possible, and choose one attachment for each of the five owners. If only an isolated exceptional 3-to-3 wire has already been removed, one port of owner 3 still remains. Distinct chosen attachment vertices must have graph distance at least five: a path of at most four core edges would have at most five switches and was just certified safe. The five closed balls of radius two are disjoint and each contains at least three vertices, since another chosen attachment is at distance at least five in this connected core.

**Endpoint audit for five rails.** The empty word is just a single deterministic ten-stub matching; all 945 were checked in the forest run. With one switch the same physical vertex is both the first and the last, but its two input stubs and two output stubs are four *distinct labeled shell stubs*. Some pair is not wholly owned by vertex 3, so the original one-contact argument applies exactly as for longer words. Unswitched direct rail wires and arbitrary permutations of wire labels do not affect that argument.
