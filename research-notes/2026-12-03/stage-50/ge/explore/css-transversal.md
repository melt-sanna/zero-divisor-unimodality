# Binary transversal bases: non-circle wheel and a Steane anti-amplification theorem

No counterexample to Ge–Štefankovič or to its tested binary-matrix extension was found. Two exact statements follow from small integer certificates. **The forbidden five-wheel satisfies the stronger K4-type inequality for all independent preferential strengths and all orientations. The aligned-axis Steane transform strictly attenuates the largest local bias, even with different strengths on all seven inputs.** The latter gives a quantitative impossibility result for concatenation to arbitrary depth.

## Ground set and local complementation

For an arbitrary symmetric zero-diagonal binary matrix A of order N, put the three columns (e_i,A_i,e_i+A_i) at each site. Choosing one column at every site is a basis exactly when the corresponding bordered principal matrix is nonsingular: expanding along each chosen identity column removes that row and column, and the third type adds a diagonal one at the retained index. Leave the root choice free and choose the other N-1 columns. Dependent selections yield zero. For an independent selection, take the root type at which the completed determinant is zero. For an IAS matrix there is exactly one such type. Indeed the independent columns have hyperplane span, so the number of root columns in it is either one or three by the relation among the three columns. The three-in-span possibility is excluded by isotropy: write (x_i,z_i)=(y_i,(Ay)_i) for the nonzero vector y orthogonal to the selected columns. If both root entries vanish then at every other site its pair is either zero or the single nonzero vector orthogonal to the chosen local axis. Applying the 2-by-2 symplectic swap expresses the coefficient vector (Ay,y) as a linear combination of only the selected local-axis vectors. This combination is nonzero since y is nonzero, whereas mapping a local vector (u,w) to u+Aw annihilates (Ay,y). This would make the chosen columns linearly dependent. Each valid word is counted with the product of its chosen local weights. These are binary transversal bases of the isotropic matroid, and in the graphic Euler setting recover the three actual terminal counts. [Marked circuit-nullity derivation](self-contacts.md) · [Brijder and Traldi on isotropic matroids](https://arxiv.org/abs/1703.05960)

Local complementation is exact, not a heuristic reduction. At v put d=Ae_v. The complemented matrix is A'=A+dd^T+diag(d). Left multiplication by R=I+d e_v^T is invertible (R²=I). It takes the three columns at v to their new versions with types 0 and 2 exchanged; at neighbors it exchanges types 1 and 2; elsewhere it fixes the labels. Consequently the full tensor is invariant after these local permutations, including the root. No search over an LC orbit can turn a non-circle graph into a circle graph. [Direct row-operation checks](css_lc.py) · [Output](css-lc-output.txt) · [Bouchet's circle-graph obstructions](https://www.sciencedirect.com/science/article/pii/S0095895684710082)

## Full-parameter non-circle stress test

Take W5, a pentagon and its center, rearrrange the graph so the root is any chosen vertex, and at each of the other five sites independently choose a preferred axis with real raw weight k_i>=1 and weight one on both alternatives. Then all sorted raw counts A>=B>=C satisfy

    C² − A(B-C) >= 4356.

Put x_i=k_i-1. Each raw channel polynomial is multiaffine with the coefficient of x_S equal to the unweighted count after freezing the preferred choices at S. For each of the 3^5 preferred words, each possible minimum channel c, and both root orbits (center or rim), one of c²-ab+ac and c²-ab+bc has all coefficients nonnegative, with constant 66². Taking their maximum gives the claim. [Exact exhaustive coefficient checker](css_certificate.py) · [Output](css-certificate-output.txt)

Each component coefficient of the product is computed by summing integer products with the same base-three exponent vector. The checker uses binary64 integer accumulation only after bounding the total absolute sum strictly below 2^53, then converts back to integers. The same calculation on W7 and on the Fano and Steane matrices exposes missing positive certificates for some orientation words. This is failure of that simple coefficient test, not a numerical or exact counterexample to the strong inequality.

W5 and W7 are Bouchet forbidden vertex-minors, so this full-parameter W5 result is not a theorem about an additional graph-gadget subclass. It rules out the smallest wheel obstruction as a source of a failure of the proposed *algebraic* extension at these local weights.

## Fano and Steane CSS representations

For a binary code C with generator G and dual generator H, put column pair ((G_i,0),(0,H_i)) at site i and use the sum as third column. For G=[I|P], replacing H by the equivalent row basis [P^T|I] shows directly that the resulting triples are those of the bipartite adjacency matrix with off-diagonal block P, after exchanging the first two axes on the nonbasis sites. The root type is exchanged in the same way if appropriate.

With the Fano representation G containing the seven nonzero binary 3-columns, this fundamental graph is a six-cycle with one more vertex joined to alternate cycle vertices: precisely BW3, another of Bouchet's forbidden graphs. For the self-dual length-eight extended Hamming code use G=[I_4|J_4-I_4] over GF(2). The fundamental graph is K_(4,4) with a perfect matching removed, namely the cube. Deleting one vertex exposes BW3, so this graph too is non-circle. Reading one coordinate as the root gives the usual Steane seven-site CSS tensor. The following theorem concerns this precisely specified algebraic tensor.

## Heterogeneous anti-amplification and concatenation

At the seven nonroot Steane sites use (k_i,1,1) in common CSS axes, for arbitrary real k_i>=1. Write output (A,B,C) in those same axes and K=max k_i. Then B=C>0 and

    1 <= A/B <= 1+(K-1)(1-168/B) < K       when K>1.

The symmetry B=C also follows directly: the code is self-dual, so the global binary shear which fixes the first local axis and interchanges the other two is an automorphism of the column configuration. For K=1 the entire triple is equal.

Here are the coefficient details for the upper bound. Write A_S,B_S for coefficients of x_S, x_i=k_i-1. Exact freezing gives A_S>=B_S=C_S for every S. For each nonzero d_S=A_S-B_S distribute d_S equally among the parents S minus one site with positive B-parent coefficient. The load and capacity at a parent, enumerated across all 128 subsets, are:

| Parent size | multiplicity | B coefficient | assigned load |
|---:|---:|---:|---:|
| 0 | 1 | 532 | 364 |
| 1 | 7 | 160 | 120 |
| 2 | 21 | 40 | 104/3 |
| 3 | 7 | 0 | 0 |
| 3 | 28 | 8 | 8 |
| 4 through 7 | 64 | 0 | 0 |

Each transported monomial is at most (K-1) times its parent monomial. The unused capacity at the empty set alone is 168; this proves A-B<=(K-1)(B-168), including inputs with some k_i=1. The checker enumerates all actual transversal words, forms the frozen coefficients, and performs the transportation with rational arithmetic. [Checker](steane_capacity.py) · [Output](steane-capacity-output.txt)

For equal x=k-1 the output polynomials are

    A=532+1484x+1680x²+952x³+224x⁴,
    B=C=532+1120x+840x²+224x³.

For arbitrary initial aligned biases bounded by K, all subsequent aligned seven-to-one compositions have x=A/B-1 at most q times the largest input x, where q=1-168/[532+1120(K-1)+840(K-1)²+224(K-1)³]<1. This follows from coefficient positivity and the equal-input upper bound for B. Induction shows that after h full levels the largest remaining bias is at most q^h(K-1). Thus repeatedly concatenating this self-dual-code station in the same axes cannot amplify a bounded heterogeneous one-axis preference. Permuting all axes together does not change this conclusion; independently rotating axes between sites is outside this anti-amplification theorem.

## Anisotropic search

For W5 and W7 rooted at hub or rim, Fano CSS, extended-Hamming CSS, and the rooted Petersen graph, the program searched independent local axis weights using sixty coordinate-ascent starts per rooted instance. It combined exact ordinary two-glue weights with rational points certified to belong to S (the latter have arbitrary-accuracy realizations, not asserted exact). Every reported best tuple was integer-contracted and checked using rational lower/upper atanh bounds. The largest score was 0.9993121771 on the Fano instance, still inside S. This is finite evidence only, and the non-circle rows do not by themselves test an actual ordinary graph. [Search](css_transversal.py) · [Exact winning triples and local weights](css-transversal-output.txt)

Run the four linked Python checkers from the project root; they use NumPy, NetworkX and the existing project helpers. No Lean formalization is claimed for the results on this page.
