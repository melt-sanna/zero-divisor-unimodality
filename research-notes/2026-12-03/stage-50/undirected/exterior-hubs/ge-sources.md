# Ge–Štefankovič four-terminal gadget conjecture: priority check

Checked 2026-12-02. Focused title, author, citation, conjecture, erratum, and six/eight-vertex searches did not identify a verified subsequent proof, counterexample, or erratum for the exact S conjecture. This is a limited search, not certification that the conjecture is currently open; citing papers often use only their complexity theorem. No current independent citation-database sweep was available.

## Primary formulation and proven scope

Qi Ge and Daniel Štefankovič, [The Complexity of Counting Eulerian Tours in 4-Regular Graphs](https://arxiv.org/abs/1009.5019), §5.2, Conjecture 1; see also [journal version](https://www.cs.rochester.edu/~stefanko/Publications-new/J25.pdf), §5. A four-half-edge gadget's signature normalizes the counts of valid sets of routes for the three terminal pairings. The routes cover all gadget edges using exactly two boundary-to-boundary trails and **no additional closed circuits**. With α ≥ β ≥ γ ≥ 0 and α+β+γ=1, S requires γ ≥ (1−β)(1−exp(2β/(β−1)))/2; arbitrary permutations are included. Check the precise valid-route convention in §2 before matching any implementation.

Theorem 6 proves every point of S is approximable by graph-gadget signatures; Theorem 7 proves S is preserved by the specified binary 2-glue. Neither proves arbitrary gadgets are in S. The original experiment checks all gadgets up to seven vertices with random S signatures at vertices, not a proof. Four-terminal map gadgets use restricted rotations and differ materially from unrestricted graph gadgets. The conjecture is substantially more specific than a support-connectivity statement and is a priority barrier for any claimed full-S proof.

## Related research and scope mismatch

[Approximate Complexity in Statistical Mechanics](https://asset.library.wisc.edu/1711.dl/LFR5UBJES5LWE8U/R/file-90686.pdf), §§2.1 and 3.1, primary thesis source, proves six-/eight-vertex four-ary closure inequalities for orientation signatures, using weighted directed Eulerian partition decompositions. These partitions allow internal circuits, and directing each such circuit introduces factors depending on the number of closed circuits. Thus its six-vertex triangle region or eight-vertex holistic inequalities are not visibly the zero-loop sector of the Ge–Štefankovič route signature and do not directly imply the nonlinear lower bound defining S. A formal reduction extracting exactly zero closed loops and preserving the needed inequality would be required; no such result was found in this search. General unrestricted transition-matroid identities likewise encode circuit partitions rather than immediately proving this quantitative nonlinear constraint.

The exact distinction matters: support-sources.md treats all transition assignments including internal loops, while this conjecture conditions on no internal closed loop. Single-coordinate changes may leave that restricted state space, so its support-connectivity proof does not automatically apply to the zero-loop conditioned model.

[Traldi, The transition matroid of a 4-regular graph](https://arxiv.org/abs/1307.8097) is useful for structural translations but no direct S inequality is asserted in the cited abstract. As a check on later citations, [Counting single-qubit Clifford equivalent graph states is #P-complete](https://arxiv.org/abs/1907.08024) cites Ge–Štefankovič for complexity, not a solution of the S conjecture; citation alone is not evidence of resolution.

## Verification of an earlier source

[Brijder and Hoogeboom, Interlace Polynomials for Multimatroids and Delta-Matroids](https://arxiv.org/abs/1010.4678) is indeed arXiv:1010.4678; §2 Example 4 and §3 define the transition-triple multimatroid and transition polynomial. The citation in support-sources.md is correctly titled and linked. It does not by itself imply the S bound.
