# Four-terminal cubic shell: Lean 4.33.1 audit

[TerminalShell.lean](TerminalShell.lean) checks every cubic multigraph on four labelled vertices, with a distinguished free terminal at each vertex. There are six nonloop vertex pairs. Each multiplicity can be 0,1,2,3; the six base-four digits of an integer below 4096 encode them. The theorem pack_digits verifies that arbitrary values in those ranges have precisely such a code. The sum of nonloop degrees at each vertex must be 1 or 3. This is sufficient: the former requires exactly one loop and the latter none. Thus filtering the 4096 codes for cubicity gives exactly 47 valid labelled multiplicity matrices. There is no isolated singleton since a loop contributes two to degree. Disconnection is therefore detected by one of the three cuts into two pairs. Exactly 35 of the 47 matrices are connected.

For each valid matrix, the code numbers the twelve ports individually, flattens each edge into its two endpoint incidences (even for loops), and builds its matching. Port 0 at each vertex denotes its terminal. XOR with 1, 2, or 3 supplies the three possible local perfect matchings of four ports. The checker traces from terminal zero, then from one of the two unvisited terminals, and accepts a setting only when its two terminal trails together use all eight local matching pairs. This rejects hidden circuits. The terminal paired with zero determines the channel. Theorem exactCensus computes counts at all 3^4 settings on each of the 47 labelled matrices using ordinary kernel reduction.

| Sorted raw signature | Labelled multiplicity matrices | Connected |
|---|---:|---|
| (8,8,16) | 12 | yes |
| (8,8,8) | 4 | yes |
| (12,12,20) | 12 | yes |
| (16,20,24) | 6 | yes |
| (22,22,22) | 1 | yes |
| (0,0,16) | 3 | no |
| (0,0,24) | 6 | no |
| (0,0,36) | 3 | no |

Theorem connected_signature gives the five permitted sorted triples and proves that four times each raw coordinate is at least the total. Every listed total is positive, so this is precisely the coordinatewise normalized 1/4 bound. Theorem disconnected_pure proves there is exactly one nonzero channel in each disconnected shell. With three port labels at each vertex, a fixed labelled matrix represents (3!)^4/[2^(number of loops) times the product of the six multiplicity factorials] distinct stub matchings. To see this, assign its incidences bijectively to local port labels; reversing the two ends of any loop or reordering parallel edges leaves the same pairing. The theorem numberPortPairings checks that these numbers sum to 10,395=11!!, independently of the count of matrices. Permuting the incident port names permutes local transition settings bijectively, preserving terminal channels; this combinatorial argument explains why one numbering per matrix suffices.

**Reduction audit.** Fix transitions off the four distinct terminal neighbors. If a detached circuit has already formed there, no subsequent choice can be valid. Otherwise the remaining twelve ordinary ports are paired by deterministic paths, including paths consisting of a direct edge between boundary vertices. Compressing these disjoint half-edge paths preserves terminal pairing and the number of detached circuits for every completion. A loop resulting from compression uses two distinct ports of one vertex. Thus the finite model covers these shells, including loops and repeated edges. The four boundary vertices must have ordinary, equally weighted local transitions to use the tabulated counts. The argument does not assume that interior settings contribute equal *numbers of valid completions*. No flaw was found in this reduction. The finite classification and inequalities are formalized; the general graph-to-shell correspondence and subsequent mixture estimates are outside this Lean file.

Run from the project root:

    lake env lean stage-50/ge/explore/lean/TerminalShell.lean

In this Windows workspace the executable was invoked at the user's .elan/bin/lake.exe. Only Lean's standard library is imported. [Actual version and axiom report](terminal-shell-verification.txt)
