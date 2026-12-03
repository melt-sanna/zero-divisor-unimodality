# Open tangles: boundary matching support and published machinery

Checked 2026-12-02. Sources below are original research papers. Focused search found no general published quantitative theorem bounding how much mass can concentrate near two distant boundary matchings for arbitrary undirected open tangles. This is not a proof of nonexistence or comprehensive priority clearance.

## Elementary switching statement (derived here, not a literature claim)

Fix an open tangle with 2m labeled terminal half-edges, n internal 4-valent vertices, all three local pairings allowed independently, and no further restrictions. A transition assignment induces a perfect matching of terminals plus closed internal circuits. If one deletes one chosen vertex pairing and traces the rest, two cases arise:

* If its four incident stubs reach four distinct boundary terminals, the three local pairings give precisely the three perfect matchings on those four terminals, leaving all other pairs unchanged. Each is realized, so the boundary support contains the whole local triple. The corresponding three assignments share all other local transitions, hence all have the same multiplicity when local choices are uniform. This conditional equality does **not** imply their total boundary probabilities are equal.
* If some of the four stubs connect to each other through the rest of the tangle, a switch can leave the boundary matching unchanged and alter the number of internal loops. Thus no unrestricted claim that every arbitrary four-endpoint switch is available follows from this observation.

Because the n-fold product of three-choice sets is connected by single-coordinate changes, the image support is connected under edges joining distinct boundary matchings produced by a single local switch. Every such change is a four-terminal reconnection as above. This is connectivity of the *realized support*, not global closure under every abstract four-terminal switch, a delta-matroid axiom, or a lower bound on intermediate probability mass independent of n. Under uniform transitions each realized matching has probability at least 3^(-n); this trivial n-dependent bound does not rule out a two-phase gap. The endpoint matching-distance metric must be specified before quantitative claims are meaningful. If internal-loop fugacity, forbidden transitions, or correlations are introduced, equal local weights and even support connectivity need rechecking.

## Published frameworks and precise limitations

1. Lorenzo Traldi, [The transition matroid of a 4-regular graph: an introduction](https://arxiv.org/abs/1307.8097): binary transition matroid on the three transitions per vertex; parametrized Tutte polynomials encode closed-graph circuit-partition data. One may close an open tangle by attaching a boundary matching, but this converts boundary connectivity into closed-loop counts; the transition matroid is not automatically a delta-matroid on the set of boundary perfect matchings, nor a mass-concentration inequality.

2. Robert Brijder and Hendrik Jan Hoogeboom, [Interlace Polynomials for Multimatroids and Delta-Matroids](https://arxiv.org/abs/1010.4678) (verify its model and notation before applying): multimatroid formalism tracks triples of local transition alternatives and is a candidate language for switch identities. A delta-matroid typically has feasible **subsets** satisfying symmetric exchange; an actual identification of boundary pairings with its feasible sets and a proof of the relevant axiom are needed. Neither exchange nor support connectivity alone supplies a probability lower bound.

3. Cantini and Sportiello, [Proof of the Razumov–Stroganov conjecture](https://arxiv.org/abs/1003.3376), prove a connection between FPL counts by boundary link pattern on a square with alternating boundary conditions and a dense O(1) loop-model ground state. This is a strong distributional result for that specific planar integrable ensemble. It is not a theorem for arbitrary nonplanar tangles with all three pairings. Planarity restricts boundary pairings to noncrossing link patterns; crossings and three-pairing vertices require a different model.

4. Cantini and Sportiello, [A one-parameter refinement of the Razumov–Stroganov correspondence](https://arxiv.org/abs/1202.5253), obtain a refined identity for particular gyration-enabled domains and boundary conditions. It does not provide an arbitrary-tangle gap bound.

5. [Type C-hat Brauer loop schemes and loop model with boundaries](https://www.numdam.org/articles/10.4171/aihpd/28/), §2: Brauer diagrams include both crossing and Temperley–Lieb generators, with loop fugacity under diagram composition. This supplies the algebraic bookkeeping for arbitrary pairings; its specific qKZ hypotheses do not imply all transition ensembles have its eigenvector relations or universal two-peak mass bounds.

The most concrete next research step is to map the boundary transfer tensor to a precisely stated Brauer/multimatroid object, then seek estimates that also use internal graph size and local-weight assumptions. Do not conflate an existence/exchange theorem with a quantitative distribution theorem.

