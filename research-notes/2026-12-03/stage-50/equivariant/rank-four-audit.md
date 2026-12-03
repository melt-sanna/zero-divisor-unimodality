# Rank-four equivariant inverse-Z proof audit

Date: 2026-12-02. **Finding:** no logical error found in the proposed argument, provided the stated flag formulas are justified in the representation ring and the matroid is finite, loopless and simplified before using points. I verified the key identities symbolically as described below; I did not formalize the proof in Lean or independently verify the whole equivariant incidence-algebra construction. Bounded literature search did not locate an equivalent rank-four equivariant theorem; this is not a priority certificate.

## Flag formulas and group actions

Let P,L,H be the permutation modules on rank 1,2,3 flats; E12,E13,E23 are modules on comparable rank pairs, E123 on complete proper flags. Define u=trivial module. The rank-four inverse-Z flag expansion in Rep(G) is

    A=E123−E12−E13+P−E23+L+H−u,
    B=E123−E12−E13+P,
    C=E123−E12−E13+L.

Hence B−A=E23−L−H+u and C−B=L−P. I independently checked the integer coefficients using the flag-word recursion `flag_inverse.py` for all eight compositions of 4; this is a check of the scalar universal word coefficients, not an independent proof of the representation lift. That lift needs the equivariant incidence-algebra convolution/chain expansion (each rank-preserving chain's stabilizer acts on the chain itself, and rank gaps are fixed, so no permutation-of-chain orientation sign occurs); citing the actual equivariant convolution or displaying this short derivation would close the written gap. The base formula and palindromy are in [Gao–Li–Xie](https://arxiv.org/html/2601.17314v1), not the ordinary Z formula.

For any G-stable simple lattice the point-line incidence matrix A_PL gives A_PL A_PL^T=J+diag(deg(p)−1). Distinct points determine a unique line; each point lies on at least two lines in rank 4. Thus the matrix is positive definite, A_PL is an injective G-map C[P]→C[L], and α=L−P is an honest G-representation, even if G is nontransitive. The map needs no invariant choice of complement; over C the quotient is an honest representation. Parallel elements do not form distinct lattice points: use the simplification/point classes, whose lattice and induced G-action are well defined. Loops are excluded or handled separately under the exact chosen inverse-Z convention.

## Connected incidence graphs

Γ has line and plane vertices and incidence edges. It is connected: every line lies in a plane, and any two lines are joined via lines meeting both (choose one point on each line), with adjacent intersecting lines contained in a rank-three flat. Therefore reduced H0=0 and the equivariant graph chain complex yields β=B−A=H1(Γ)=E23−L−H+u. For fixed point p, the subgraph Γ_p on lines and planes containing p is the incidence graph of points and lines of the rank-3 simplification of M/p, hence connected: distinct points of M/p span a line. Its H1 is the reduced Möbius module of that rank-3 interval. By equivariant palindromy and the rank-one flat contribution to inverse Y, B=⊕_[p] Ind_(G_p)^G H1(Γ_p); this needs the standard identification of signed equivariant Möbius module with top reduced homology, including stabilizer action.

For Γ_out use lines L and planes H **not containing p**. A basis {x,y,z} of M/p is a triple of point classes, with p,x,y,z independent in M, so its span is an outer plane, and each pair spans an outer line. The basis exchange graph of the rank-3 contraction is connected. Adjacent bases share two distinct contracted points, hence the corresponding outer planes are linked by their shared outer line. Every outer line has contraction rank 2 and extends to a basis of M/p; every outer plane has contraction rank 3 and contains such a basis. Therefore Γ_out is connected and nonempty. This argument is valid after simplification of M/p; a pair of distinct original points on the same line through p represents the *same* contraction point and must not be used as an independent pair.

Every outer line L belongs to the unique inner plane cl(p∪L): because p∉L, this join has rank exactly 3. Thus outer-to-inner flags form a G_p-equivariant copy of the outer-line set. Inner lines can only lie in inner planes. Denoting by L_p the module on inner lines and by H_p that on inner planes, decomposing E23 by the two graphs gives

    Res_(G_p)(β−α) = H1(Γ_p)+H1(Γ_out)+P−L_p−u.

The p-fixed decomposition P=u⊕(P\{p}) and the G_p-map x↦cl(p,x) from other points onto the inner lines is surjective; hence P−L_p−u is honest over C. This proves Res_(G_p)(β−α) effective. Note this does **not** assert β−α itself is G-effective: only its restrictions to point stabilizers are needed.

## Tensor difference and boundaries

Write α=C−B and β=B−A, both honest. Expanding in the commutative representation ring gives

    B⊗B−A⊗C = B⊗(β−α)+β⊗α.

Using the point-orbit decomposition of B and the projection formula, B⊗(β−α)=Σ_[p] Ind_(G_p)^G[H1(Γ_p)⊗Res_(G_p)(β−α)] is effective despite β−α being only virtual as a G-module. The remaining term is effective. Rank-four palindromy gives coefficients [A,B,C,B,A]; α,β effective imply A≤B≤C, so the other adjacent diagonal strong inequalities reduce to tensoring honest differences, and longer-distance comparisons telescope. The proof remains a rank-four restriction of the universal strong-equivariant conjecture, not its full solution.

## Prior art and evidence limits

[Gao–Li–Xie Conjecture 1.4](https://arxiv.org/html/2601.17314v1) is the universal assertion; their paper gives equivariant positivity/palindromy, not the graph argument found in this targeted search. [Unrefereed equivariant-unimodality candidate](https://raw.githubusercontent.com/ipitchford/equivariant-inverse-z-unimodality/main/paper.tex) explicitly does not prove strong equivariant log-concavity. A published/repository [rank-at-most-four scalar Lean proof](https://github.com/RokaSwK/conjecture-lab/blob/fba1c28396deea5482f5f38f077c6117c49dbf8e/results/inverse-z-rank-four/audit.md) concerns dimensions, not representation-ring effectiveness. No equivalence with a prior representation-valued rank-four proof was located in this bounded search; unindexed manuscripts and later work remain possible. The argument was checked at the level of mathematical reasoning, not by an independent code implementation or proof assistant.
