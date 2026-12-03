# Priority and citation audit: Ge–Štefankovič Conjecture 1

Checked 2026-12-02. Focused citation and synonym searches found no verified solution, counterexample, erratum, or directly equivalent published inequality. This is not a comprehensive cited-by audit: both OpenAlex and Semantic Scholar APIs returned HTTP 429 during this check. Crossref metadata was accessible but supplies cited-by counts rather than a complete citing-work list. Consequently status must be described as “not located in this limited search”, not established open.

## Publication chronology and exact source

- The original [LATIN 2010 conference paper](https://www.cs.rochester.edu/~stefanko/Publications-new/C23.pdf), DOI [10.1007/978-3-642-12200-2_55](https://doi.org/10.1007/978-3-642-12200-2_55), already defines valid routes, three terminal pairings, and the (X,Y,Y) chain in §3.1. Its lemma gives counts (k,1,1) times 2^(k−1). This establishes priority for the gadget family and route counting. Text search of the 12-page conference PDF found no “Conjecture”; no claim that its S region was stated there is warranted.
- The extended [arXiv version, submitted 25 Sep 2010](https://arxiv.org/abs/1009.5019), §5.2, and [Algorithmica journal version](https://www.cs.rochester.edu/~stefanko/Publications-new/J25.pdf), §5, Conjecture 1 explicitly formulate the nonlinear S region. Crossref DOI [10.1007/s00453-010-9463-4](https://doi.org/10.1007/s00453-010-9463-4) records 22 Oct 2010 online publication; journal issue date differs, so refer to online/arXiv dating when claiming priority.
- Qi Ge's [2011 Rochester dissertation](https://urresearch.rochester.edu/fileDownloadForInstitutionalItem.action?itemFileId=64405&itemId=19183), ch. 4.5, is author follow-up and describes same joint research; it is not independent confirmation or a later resolution merely by repeating the argument.

## Definition and what is already proved

An undirected mixed graph has exactly four labeled half-edges, each route is a trail between two half-edges, and a valid collection consists of two routes traversing every ordinary edge and half-edge exactly once. They may revisit vertices. A transition assignment with any extra closed component is excluded: the pair of routes has to use all edges. Routes and pairs are counted as sets; check convention for any implementation, especially loops, parallel edges and reversals.

For sorted α≥β≥γ≥0, α+β+γ=1, S is the region γ≥(1−β)(1−exp(2β/(β−1)))/2 together with coordinate permutations. Theorem 6 proves S can be approximated by gadget signatures; Theorem 7 proves closure under the particular two-gadget 2-glue. Conjecture 1 is the reverse universal inclusion for every graph gadget. The empirical evidence up to 7 vertices does not close the proof. A proof for only a fixed topology or inequality weaker than the exact nonlinear bound is partial work; one that yields the full bound is a direct solution of this existing conjecture.

Their (0,X,Y) gadget uses zero **modulo a prime**, not a nonnegative signature with an exact zero count. The distinction prevents interpreting the hardness construction as a counterexample to S. Likewise map-gadget results assume cyclic adjacency restrictions and do not automatically transfer to unrestricted graph gadgets.

## Later references and nearby formulations

- [Dahlberg, Helsen and Wehner 2020](https://arxiv.org/abs/1907.08024), §V and references, cite Ge–Štefankovič's 4-regular Euler-tour hardness in a Clifford-state counting reduction. The checked use is computational complexity, not an assertion that S is resolved.
- [Cai/Liu related primary thesis](https://asset.library.wisc.edu/1711.dl/LFR5UBJES5LWE8U/R/file-90686.pdf), §2.1: six-vertex closure gives triangle inequalities for orientation signatures, using directed circuit partitions with internal cycles; the eight-vertex development adds signed configurations. These are not identical to the zero-internal-cycle VR counts. In particular, orientation of a partition contributes a factor depending on its number of closed cycles; setting loop weight to zero requires a separate proven transfer of inequalities. No direct implication of the nonlinear S bound was located.
- [Traldi's transition matroid](https://arxiv.org/abs/1307.8097) encodes transitions and circuit partitions but does not in its abstract assert the S bound. A correspondence of a matroid object with route counts is not itself an inequality for their proportions.

## Search audit

Crossref title search yielded conference DOI with 2 indexed citations and journal DOI with 8 indexed citations as returned on this date. These are Crossref coverage-dependent, not total scholarly citations; no full citations were retrieved from Crossref. OpenAlex works query and Semantic Scholar ARXIV:1009.5019 query both returned 429. Author, title, 4-terminal gadget, signatures, route-count inequalities, transition systems, and conjecture synonym searches produced the works above but no precise resolution. Follow-up should retrieve and inspect complete lists when APIs are accessible, including conference and journal separately; do not infer nonexistence from the limited search.

## Supplement: OpenCitations and neighboring results (2026-12-02)

OpenCitations Index v2 was queried directly for both DOIs (HTTP 200): [journal cited-by API](https://api.opencitations.net/index/v2/citations/doi:10.1007/s00453-010-9463-4) returned 7 indexed records; [conference cited-by API](https://api.opencitations.net/index/v2/citations/doi:10.1007/978-3-642-12200-2_55) returned 3 records, one the journal version. This is index coverage, not a complete citation census. Crossref title metadata identified the following citing works; titles alone are not full-text audits:

- 2012, [Contiguous Minimum Single-Source-Multi-Sink Cuts in Weighted Planar Graphs](https://doi.org/10.1007/978-3-642-32241-9_5).
- 2015, [Enumerating Eulerian Trails via Hamiltonian Path Enumeration](https://doi.org/10.1007/978-3-319-15612-5_15).
- 2023, [Parallel Discrete Sampling via Continuous Walks](https://doi.org/10.1145/3564246.3585207).
- 2015 journal and 2012 conference forms of [A Dichotomy for Real Weighted Holant Problems](https://doi.org/10.1007/s00037-015-0118-3), [conference](https://doi.org/10.1109/ccc.2012.16).
- 2022, [Bounding the Number of Eulerian Tours in Undirected Graphs](https://doi.org/10.1007/978-3-031-22105-7_33).
- 2018, [FPT Algorithms Exploiting Carving Decomposition for Eulerian Orientations and Ice-Type Models](https://doi.org/10.1007/978-3-319-75172-6_19).
- 2024, [Refined Bounds on the Number of Eulerian Tours in Undirected Graphs](https://doi.org/10.1007/s00453-023-01162-8), author manuscript [PDF](https://arpi.unipi.it/retrieve/28de4953-08d7-47a1-a5b7-b9dad2dd56bb/refined_bounds_AAM.pdf). This paper bounds total rooted Eulerian tours and uses Ge–Štefankovič for #P-hardness. Its tour-count bounds and vertex pairing reductions are adjacent to local switches, but do not state the two-trail shared-vertex switching count or the S inequality in the sections inspected.
- 2020, [Counting single-qubit Clifford equivalent graph states is #P-complete](https://doi.org/10.1063/1.5120591), previously checked.

William Whistler, [Counting spanning quasi-trees of ribbon graphs: determinants and #P-completeness](https://arxiv.org/abs/2607.19713), v2 §§5.2–5.3, cites Ge–Štefankovič's hardness and their factor 2^|V| between a graph Euler tour and A-trail gadget counts; Lemma 5.1 clarifies sequence versus transition-system counting. This is relevant to route-count normalization and citations, not an S-conjecture solution. Its Section 5.2 switch argument for merging circuits is a neighboring local operation, not the specified exact count for two open trails meeting at a vertex.

For the sparse (1,1/k,1/k) replacement, Ge–Štefankovič conference §3.1 already establishes the exact chain gadget: raw counts 2^(k−1)(k,1,1), normalized (k,1,1)/(k+2), or relative weights (1,1/k,1/k). Thus the gadget itself is prior art, regardless of novelty of a new global interpretation.

Closest original forest references located: [Kassel–Kenyon–Wu, Random two-component spanning forests](https://arxiv.org/abs/1203.4858) derive electrical/Green-function expressions for 2SFs and discuss their planar duality to unicycles; [Transfer current and pattern fields in spanning trees](https://link.springer.com/content/pdf/10.1007/s00440-014-0588-2.pdf), §4.2, treats both 2SF and unicycles. Planar duality is a material restriction, and these references do not establish the specific weighted graph replacement or the requested logarithmic inequality as stated. Focused searches found no exact prior match for that log inequality or for the shared-vertex two-open-trail count; exact novelty requires comparison against the full statement and a broader search. No claim of exhaustive priority is made.
