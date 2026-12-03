# Corank one and the hyperplane model

Let H_m be the unipotent hook (2,1^{m-2}), H_1=0. On the lower half of the polynomial, equation (33) of Gao–Li–Xie gives C_i=St_i * H_{n-i}. Upper-half indices must first be reflected using palindromicity. The identity H_m=(St_{m-1}*1)-St_m follows from vertical Pieri. Here * is Harish–Chandra induction.

## A positive parabolic restriction formula

Write V=X⊕E, P=Stab(X), U=Hom(E,X). If x=dim X≥1, then as P-modules

    Res_P H_(x+e) =
      C[U] ⊗ (H_x ⊠ St_e)
      ⊕  ⨁_{E' hyperplane in E} C[Hom(E',X)] ⊗ St_X ⊗ St_(E').

The second direct sum carries its natural induced action: the affine translations in each summand are restrictions of u in U to E'. The first permutation action is the affine action of P on splittings. When e=0 the sum is empty. When x=0 the restriction is H_e and the displayed decomposition is not applicable.

Indeed realize St_(x+e−1)*1 as the sum of St_H over hyperplanes H of V. Hyperplanes containing X have the form X+E'; parabolic restriction of St_H gives precisely the second summand. In the other orbit fix X'=H∩X. The splittings of H→E, where H also varies over hyperplanes with the specified X', are in bijection with splittings of V→E: each splitting determines H by adjoining X'. Its fibre representation is St_(X')⊠St_E, with X' varying over hyperplanes of X. Their total representation is C[U]⊗((St_(x−1)*1)⊠St_e). Cancelling the restriction of St_(x+e) removes exactly C[U]⊗(St_x⊠St_e). This proves the formula. No splitting choices need be preserved by P, since all splittings are summed.

In the Fourier component at ξ:X→E (using a fixed nontrivial additive character and the trace pairing), only those E' containing im ξ survive in the second term. The formula therefore has positive terms in every additive rank. In particular a full-rank surjection ξ leaves only H_x⊠St_e. The comparatively small x=1 case has only the marked E' term, including its vanishing at surjective ξ. This rules out treating every quotient hook as a uniform regular U module tensored with a fixed Levi representation.

## What this establishes for the transfer

Apply the formula separately for X=B,C to the two quotient hooks in the subspace-pair stabilizer from pg-pairs.md. When both hooks select their second summand one has two marked hyperplanes E'_B,E'_C in the common E. Residual translations Hom(E/E'_B,B) and Hom(E/E'_C,C) act trivially. For unequal marks their direct sum depends on the ordered split B+C; the plain-Levi middle enlargement from the full PG proof does not preserve it. Even when e=1 both marks are zero and both quotient hooks on this branch have trivial radical action, whereas a mixed branch has one regular and one trivial action. Individual positivity of the pieces alone gives no comparison. The positive restriction formula is unconditional; the required transfer after summing marks, and hence the general corank-one conjecture, are unresolved by this argument.

### A small nontrivial local check

For n=5,k=4, the transfer (1,1) against (0,2) has common a=0,e=3. Pass to the zero Fourier weight for Hom(E,B+C) before inducing out of the enlarged middle group. Write T=St_3+H_3, S=St_3, K=H_3 on GL(E). The positive side is Ind_(GL1×GL1)^GL2(1) ⊠ T²: each quotient hook has zero Fourier fibre T at x=1. On the other side the x=0 quotient is K and the x=2 quotient has fibre H_2⊠S + St_2⊠T. Including the St_2 from the 2-space yields St_2⊠SK + St_2²⊠TK, since H_2=1. By the full-space tensor identity Ind_(GL1×GL1)^GL2(1)=St_2(1+St_2). The actual difference is

    St_2 ⊠ (S²+SK+K²) + St_2² ⊠ TS.

This verifies the entire zero Fourier fibre of the shared orbit for all q. The positive side also has the separate a=1 orbit. The calculation does not assert positivity at the nonzero Fourier ranks.

For q=2 this same shared orbit passes also at nonzero Fourier ranks, with *every* irreducible output checked. The script pg_corank_one_fibres.py enumerates the stabilizer of the map ξ:F₂²→F₂³ in GL₂×GL₃ (orders 48 and 24 for ranks 1,2). For (g,h) in this stabilizer set M(W)=Σ St_(E')(h), over h-fixed hyperplanes E' containing W. Put S=St_E(h), K=M(0)−S and t=St₂(g). The positive character is the sum of M(ξB)M(ξC) over ordered complementary g-stable lines B,C; the negative character is Kt(S+tM(im ξ)). The script computes their difference f and tests the entire matrix (f(u⁻¹v)) by exact rational elimination. A virtual character has positive semidefinite convolution matrix exactly when all of its irreducible multiplicities are nonnegative, by Schur orthogonality. The matrices are positive definite, with ranks 48 and 24 and f(1)=168 and 72, respectively. Together with zero rank and the abelian-normal-subgroup little-group decomposition this proves positivity of the shared orbit at q=2.
