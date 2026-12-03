# Strong equivariant log-concavity for every uniform matroid

**Theorem.** For the natural S_n-action on U_(r,n), its equivariant inverse Z coefficients C_i satisfy every diagonal Kronecker inequality of Gao–Li–Xie Conjecture 1.4, at every rank and ground-set size. This also holds for every finite-group action through permutations of the ground set. The argument below uses ordinary tensor products in Rep(S_n). It gives no assertion for nonuniform matroids.

## Representation model

Write d=n-r and E=[n]. A common sign twist on all the C_i cancels from both factors of every Kronecker product. By the uniform formula, for 0<=i<=floor(r/2) the twisted coefficient is

    T_i = direct sum_(A subset E, |A|=i) wedge^d Std(E minus A),

with natural action on the summands. Indeed the original coefficient has Frobenius characteristic e_i s_(n-r+1,1^(r-i-1)). After twisting by sign its stabilizer factors are trivial on S_A and the hook (r-i,1^d) on the complement, i.e. the d-th exterior power of the standard representation. For r=n the same model gives the ordinary subset module. Rank zero or one is vacuous. Use palindromy for the right half. [Gao–Li–Xie, Theorem 1.1 and its Pieri proof](https://arxiv.org/abs/2601.17314)

It suffices to compare (i,j) against (i-1,j+1) for 1<=i<=j<floor(r/2). Other adjacent steps follow by reflection or by equivariant unimodality when the degrees cross the centre (at an odd central pair the second factor may stay unchanged). Longer steps telescope. In particular both endpoints of each pair in the substantive comparison have the above subset model. The common sum s=i+j satisfies s<=r-2<n. This last fact ensures a nonempty common complement in every summand, including on the expanded side.

## Fixed intersection and union

In T_i tensor T_j, index the summands by ordered subsets A,B. Fix their intersection I and union U, up to the S_n action. Put D=U minus I, O=E minus U, L=A minus I, and l=|L|. The complementary exclusive set B minus I is D minus L. Under the stabilizer S_I times S_D times S_O, the group on I acts trivially. For a *fixed* I,U the module at l is the sum over all l-subsets L of D of

    wedge^d Std(O union L) tensor wedge^d Std(O union (D minus L)).

The two sides have the same s, hence the possible orbits (I,U) satisfy |I|+|U|=s on both sides. Include infeasible layers as zero. It suffices to show the displayed fibre is a symmetric equivariantly unimodal row in l, centred at |D|/2. Indeed l=i-|I|<=|D|/2, and the expanded index is l-1; induction of the fibre comparison to S_n preserves effectivity.

Since O is nonempty, for any exclusive set L there is an S_O times S_L isomorphism

    Std(O union L) = Std(O) direct sum Perm(L).

For instance in the augmentation kernel send each basis vector indexed by u in L to e_u minus the average of the basis vectors on O. This decomposition is natural under permutations preserving O. Write V=Std(O). Expand both exterior powers against these two direct summands. Wedges of the permutation basis index marked subsets, with the sign action on the selected elements. Fix the union K of all marked elements from L and D minus L, with m=|K|. Put P=D minus K, p=|P| and a=|K intersect L|. The group S_D permutes the choices of K; it suffices to work at its stabilizer S_K times S_P and then induce.

Let M_(h,b) denote the permutation representation on b-subsets of an h-set, extended by zero outside 0<=b<=h. Up to the common sign on S_K, the fibre from K equals, in Rep(S_K times S_P times S_O),

    sum_a M_(m,a) external M_(p,l-a) external
          (wedge^(d-a) V tensor wedge^(d-m+a) V).

Here the exterior powers on V carry the **diagonal** S_O action, and powers outside their allowed range are zero. Indeed a choices of marked elements of the first color and m-a of the second account for both marked exterior factors. Their orientation signs combine into the restriction of sign_K, and the remaining l-a elements of the first color are an arbitrary subset of P. These identifications also follow by inducing from the stabilizer of the four colored subsets.

## Equivariant unimodality of the marked row

As a varies, the S_O row

    R_a=wedge^(d-a) V tensor wedge^(d-m+a) V

is symmetric equivariantly unimodal centred at m/2. If 2d-m<0 the entire row is zero. Otherwise R_a is exactly the weight m-2a space of wedge^(2d-m)(V tensor C^2) for the diagonal torus diag(z,z^-1) of SL_2. The decomposition by the two colors gives exponents d-a and d-m+a with exactly that weight. The S_O action commutes with SL_2. Decomposing the finite-dimensional complex SL_2-module into irreducibles with S_O multiplicity spaces, each irreducible contributes its multiplicity space once on a centred interval of weights spaced by two. Consequently moving from a-1 to a<=m/2 only adds effective representations. This remains true if one restricts the row to 0<=a<=m and assigns zero outside.

The Boolean-layer row a -> M_(m,a) is also symmetric equivariantly unimodal about m/2, for example by the usual raising operator (or Schur–Weyl decomposition of (C^2) tensor-powered m times). Thus their pointwise external product H_a=M_(m,a) external R_a is symmetric equivariantly unimodal about m/2: for effective old factors, the difference of successive products is the sum of the first increment times the new second factor and the old first factor times the second increment.

Now the fixed-K row above is the convolution of H_a with the equivariantly unimodal Boolean row b -> M_(p,b). A symmetric equivariantly unimodal row is a sum of centred interval indicators with effective representation weights (its lower-half successive differences). The convolution of two interval indicators is a symmetric unimodal trapezoid, including singleton and equal-length cases. Hence the convolution is symmetric equivariantly unimodal about (m+p)/2=|D|/2. The common sign_K twist is an actual representation and preserves all differences. Induce back over K, then back over the orbit of I,U, and add. This proves the stated adjacent comparisons and therefore the theorem.

The proof uses equivariant unimodality of C_i only for automatic midpoint-crossing tests; this input is [Gao–Li–Xie Theorem 1.3](https://arxiv.org/abs/2601.17314). The actual difficult one-sided tests are proved here by the fixed-union decomposition. [Independent exact character computation](result.md) gives finite consistency checks. This is a mathematical argument, not a Lean formalization or a claim of priority.
