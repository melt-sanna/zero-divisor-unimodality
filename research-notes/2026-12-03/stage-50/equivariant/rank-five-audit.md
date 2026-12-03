# Rank-five inverse-Z consequence: adversarial audit

2026-12-02. **Disposition:** no counterexample or algebraic gap found under the hypotheses below. The argument is plausible for all finite loopless rank-five matroids at the scalar level and for the stipulated stabilizer condition, conditional on the rank-four result and the equivariant flag/Weisner identities. It is not a completed Lean proof or a proof of the full rank-five equivariant statement. The top-cycle injection is the most consequential step to spell out; its validity depends on using simplicial chains of the proper flat lattice with ordered ranks.

## Definitions and identities

Simplify the loopless matroid equivariantly: points mean rank-one flats, and automorphisms act on the geometric lattice. For rank-5 Y=[A,B,C,C,B,A], set b_p=A(M/p) on G_p, K_F=C[lines of F]/incidence(C[points of F]), β=B−A and α=C−B. The point-line incidence injection exists equivariantly in every rank≥3 because its point Gram matrix is J+diag(deg(point)−1), positive definite. The proposed identity α=Σ_[H] Ind_(G_H)^G K_H−K_M and its effectivity rely on [first-increments.md](first-increments.md); the simultaneous restriction K_M→⊕_H K_H is well defined because restricting a global incidence vector gives its local incidence vector. Its injectivity argument via connected basis exchanges in Tr_3(M/p) is consistent: rank-3 common contracted spans lift to rank-3 flats of M containing p, and those local point-line incidence maps are injective.

## Point stabilizers, Weisner, and A injection

Fix p. The signed top reduced homology of the proper flat lattice realizes A as a G-module. For G_p, the coefficients of its character are signed Möbius values of fixed-flat posets. Apply Weisner there using the fixed atom p: complements are precisely fixed hyperplanes H not containing p. This gives Res_(G_p) A=Σ_(H∌p) A_H in the representation ring, with G_p acting by permuting H and inducing from G_(p,H). Ranks are inherited from M, not ranks of a fixed-flat subposet; the uniform signs are rank-5 versus rank-4. The analogous decomposition of B follows from B=Σ_q A(M/q): q=p gives b_p, while for q≠p the atom of M/q is the rank-2 flat p∨q, and its complement hyperplanes are exactly H containing q and not p. Thus β|_(G_p)=b_p+Σ_(H∌p) β_H. It is important to justify these as equivariant character identities, not infer them from equal dimensions alone.

For fixed H, the projection of a top chain of proper flats onto its summands with rank-one flat p outside H is G_H-equivariant. Each p-summand is, up to the conventional orientation sign, a top cycle in the proper interval (p,E), hence maps into b_p; facets deleting p are ignored, while facets above p are precisely interval boundary terms. If all outside-first projections vanish, the cycle is supported on maximal chains starting in H. Inductively let F_j be the first flat in a supported chain not contained in H. Its predecessor F_(j−1) lies in H and has rank j−1; F_j∩H is a proper flat of F_j of rank at most j−1 containing that predecessor, so it equals F_(j−1). The boundary facet deleting F_(j−1) has exactly one possible replacement inside H; all outside replacements have zero coefficients by induction. Hence the original coefficient vanishes. If no F_j is outside, the rank-four flat equals H; deleting H gives a facet with only one inside-H completion and all outside completions already zero, forcing the coefficient to vanish. Therefore the projection is injective, as a G_H-map, into ⊕_(p∉H)b_p, yielding Σ_(p∉H)b_p−A effective on G_H. This uses that M has rank 5 and H is a hyperplane; the same induction is not just a numerical counting argument.

## Target decomposition and stabilizer scope

Expanding B=Σ_p b_p and using the two identities gives

 Bβ−Aα = Σ_p b_p⊗b_p + A⊗K_M
          + Σ_(p∉H) b_p⊗(β_H−K_H)
          + Σ_H (Σ_(p∉H)b_p−A)⊗K_H,

with each sum formed equivariantly by orbit representatives and induction, and each tensor restriction taken to the relevant stabilizer. The identity holds in Rep(G); do not treat β_H−K_H as G_H-effective without proof. The [rank-four graph argument](rank-four-audit.md) shows its restriction to a stabilizer fixing a point of H is effective. Therefore the displayed third term is effective if, for every incident pair (p,H) with p∉H, the joint stabilizer G_(p,H) fixes some point of H. Trivial group satisfies this; so do free actions in the corresponding joint stabilizers, but an arbitrary G need not. The other three terms are honest via homology, incidence and the injection. Since Bβ−Aα=B²−AC, and α,β are effective, palindromy [A,B,C,C,B,A] supplies the other rank-five inequalities. This is exactly the stated conditional equivariant scope.

## Small exact checks

Ran the existing flag recurrence on the independently specified uniform lattices U_(5,n), using f(r_1,…,r_k)=Π binom(n−r_(a−1),r_a−r_(a−1)). Results: n=5 gives Y=(1,5,10,10,5,1), B²−AC=15; n=6 gives (5,24,45,45,24,5), gap 351; n=8 gives (35,160,280,280,160,35), gap 15800; n=10 gives (126,560,945,945,560,126), gap 194530. These are scalar consistency checks, not evidence for a universal proof or a separate equivariant computation.

## Priority and scope

[Gao–Ruan–Xie Conjecture 1.5](https://arxiv.org/html/2507.01332v1) is the global scalar inverse-Z log-concavity problem. [Nistal's rank-four proof record](https://github.com/RokaSwK/conjecture-lab/blob/fba1c28396deea5482f5f38f077c6117c49dbf8e/results/inverse-z-rank-four/audit.md) explicitly concerns rank at most four; the separately reported rank-five ordinary-Z theorem concerns a **different invariant**. [Gao–Li–Xie](https://arxiv.org/html/2601.17314v1) formulate the universal strong equivariant inverse-Z conjecture. Targeted searches for inverse Z at rank five and for related stabilizer statements did not identify an earlier all-rank-five scalar theorem or this conditional equivariant theorem. This is a bounded non-hit, not a priority certification; no Lean formalization or full source census was performed here. Results in scalar or equivariant rank five are still restricted cases, not the entire universal conjectures.
