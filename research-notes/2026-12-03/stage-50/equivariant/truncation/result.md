# Proper truncations of powers of uniform matroids

Exact all-parameter certificates are complete at r=4,5,6. The output contains exactly 46 parameter triples in the prescribed order (9, 15, and 22 at these ranks), with 18,495,471 stored irreducible multiplicity checks. At rank six the final boundary is (b,s,r)=(12,5,6), n=20 for outer stability. After the two stability arguments these certificates cover every block size, rank and count consistent with the given truncation rank, and every group action. With the separate low-rank theorem the full range is r<=6. No rank-seven all-parameter run was made. The direct finite survey separately checked 1,867,771 irreducible multiplicities in 42 block parameter cases.

Let M=Tr_r(U_(s,b)^direct-sum n), where r<ns, and let G=S_b wr S_n act on its blocks. At every fixed r, checking the conjecture for all b,s,n in this family is a finite problem. In the only nonuniform, nonsimplified cases it suffices to check

    2<=s<r,   s+1<=b<=2s+2,   n<=4r-4,   r<ns.

In the nonuniform range b>s>=2 and r>s, the (s+1)-circuits are precisely the (s+1)-subsets inside a block, so they recover the blocks; the wreath product is the full matroid automorphism group. Thus all actions are covered by pullback from this group. If s>=r or b=s then M is uniform. For s=1 each block is a parallel class, the flat lattice is uniform on n simplified points with the action through S_n, and the result follows from the uniform theorem. Rank two and three are covered elsewhere. [Uniform proof](../uniform/all-ranks.md)

## Evaluating the genuine characters

For a permutation g of a single block define E_g(z,t)=sum_(F fixed by g) z^h Y_(U|F)(g,t), with h=rank F. The proper flats are subsets of size h<s. For these use the terms of z-degree <s of

    product over cycles u of g of (1+(-1)^(u-1) z^u(1+t^u)).

The full-flat term is z^s Y_U(g,t), from the known uniform coefficient characters. On an outer block cycle of length l with cycle product g, a term z^h t^i in E_g is replaced by (-1)^(h(l-1)) z^(lh)t^(li). Multiply over all outer cycles. The extra sign follows from rank scaling on the fixed lattice of that cycle; it agrees with the sum-of-blocks trace formula proved in [direct sums](../direct-sums.md). Denote the product E. For i<=r/2 the coefficient character of Tr_r is

    sum_(h<r) (-1)^(r-1-h) [z^h t^i] E,

and reflect to get the rest. Indeed evaluate the equivariant flat and Möbius formulas on the fixed lattice, using its ordinary Möbius function with signs determined by the *original* ranks. The truncation upper Möbius number from F to the new top is minus the sum of the old interval Möbius numbers from F to all fixed flats H of rank <r containing F. The original sign for each interval is (-1)^(rk H-rk F); regroup by H and reflect its inverse Z row to obtain the displayed formula. [Scalar extraction proof](../../inverse-z/diffuse-products.md)

The [direct calculation](wreath.py) indexes irreducibles and conjugacy classes of G by multipartitions; a cycle of local conjugacy class c contributes a factor chi_rho(c) when removing its outer rim hook from the partition indexed by local irrep rho. The group class size and conjugacy column norms are checked. Applying ordinary same-group character scalar products to every adjacent diagonal tensor difference tests the full conjecture by reflection and telescoping; the middle-crossing steps are actually included. [Finite survey](survey-output.txt) · [Wreath Murnaghan–Nakayama rule](https://alco.centre-mersenne.org/item/10.5802/alco.313/)

## Uniform bounds on block count and size

For a fixed local group H and a single outer permutation, let X_(l,c) count its l-cycles with local product c. Each low-half coefficient has a character polynomial in these variables of weighted degree <=r-1 (weight l): each selected cycle must contribute z-degree >=l. Each adjacent tensor difference therefore has degree <=D=2r-2. Expand in the binomial basis product binom(X_(l,c),a_(l,c)). A basis term of degree m=sum l*a_(l,c) counts invariant subsets of m blocks with exactly that restricted conjugacy type. Consequently the virtual character is a sum for m<=D of inductions of class functions from H wr S_m times H wr S_(n-m), trivial on the second factor. The class functions on m selected blocks are obtained by binomial inversion over subcollections of cycles. This formal expansion also makes sense for intermediate small n that do not themselves have the required rank.

In wreath Frobenius characteristics, induction with the second trivial factor adds a horizontal strip of size n-m to the partition of the trivial local color, leaving every other color fixed. At n>=2D these decompositions all stabilize under lengthening the first row of that color. Indeed for a trivial-color source partition lambda each possible target tail interlaces lambda, and its sum is <=|lambda|. For n>=2m the first row forced by the prescribed size is at least lambda_1, independent of the chosen admissible tail since n-m>=m. Thus n<=2D suffices, even when all irreducibles are examined at once. [Macdonald, I, Appendix B](https://math.berkeley.edu/~corteel/MATH249/macdonald.pdf)

For the inner cutoff observe that any local character in a z^h t^i coefficient is a fixed finite sum of S_b irreducibles indexed by (b-|alpha|,alpha) with |alpha|<=s-1 and alpha_1<=2, for all sufficiently large b (b>=2s+2 suffices). For the full flat this follows from the uniform Schur formula. For h<s, induce the Boolean coefficient on h chosen points with the trivial complement. The Boolean partitions have largest part at most two, so the horizontal-strip rule gives tails interlacing a fixed h-box partition, with weight <=h and largest part <=2; their multiplicities are independent of b once b>=2h. Each cycle in a product of two coefficient characters uses at most two such local factors. Their diagonal Kronecker product has stable irreducible expansion, simultaneously over every output irrep, at b>=2s+2 by the [Briand–Orellana–Rosas global stability theorem](https://arxiv.org/abs/0907.4652). The unit local term satisfies the same bound. Thus all local factors and pairwise products stabilize under the *same* identification of local irreps by their tails. In the outer wreath characteristic only these local multiplicities occur; colors with zero multiplicities contribute no nontrivial outer partition. The trivial color corresponds to the empty tail and hence is fixed by this identification. This proves the second cutoff, independently of n.

## Two finite-support certificates

[stable.py](stable.py) computes the selected-block class functions by the above binomial inversion, decomposes them by genuine wreath characters, and induces by the horizontal-strip rule. [Sample all-n results](stable-output.txt) independently check the faster characteristic calculation.

[frobenius.py](frobenius.py) performs the same computation without a full wreath character table. Keep two copies of (z,t) for the two tensor factors. For each l, take the local product of the two E cycle polynomials and subtract its empty/empty term 1. Expand the coefficient functions in local irreducibles. Replace each local irrep rho by p_l(X_rho), retaining its coefficient, and call the result A_l. The series of selected-block characteristics is

    F(u)=exp(sum_(l>=1) u^l A_l/l).

This is the wreath characteristic identity, equivalently enumeration of arbitrary cycle multiplicities with the cycle-index weights. The program uses m F_m=sum_(l=1)^m A_l F_(m-l), storing m! F_m as integers; multiplication by p_l(X_rho) is the signed outer rim-hook rule in that color. No cross terms are lost in a truncation of each z-degree to <r and each t-degree to <=floor(r/2). After summing the z-degrees with the two truncation signs, the program forms the actual adjacent differences, divides by m! exactly, induces the unused blocks, and combines like multipartitions before checking signs. This last combination matters: selected-block coefficients alone need not be effective.

[All-parameter sweep](all_blocks.py) · [Observed output](all-blocks-output.txt). The cutoff argument is a mathematical reduction; the output records the exact rank and block-size certificates that have actually run. No Lean verification or general all-rank result is claimed.


The signed single-cycle formula and alternating reflection were compared independently against direct invariant-flat flags on explicit ground sets, using every class for three small block powers and every genuine truncation rank. All 428 class/rank traces matched. [Independent checker](crosscheck.py) · [Output](crosscheck-output.txt).

There is a genuine obstruction to proving the result by declaring every selected-block term positive. For r=5,s=2,b=3, the two-selected-block coefficient of the middle difference C_2 tensor C_2 - C_1 tensor C_3 has multiplicity -1 on ((1),empty,(1)), with S_3 colors ordered trivial, standard, sign. For the first genuine truncation n=3 that term induces into ((2),empty,(1)), but other terms make the *actual* multiplicity +39. Thus the selected-support negative is not a counterexample to Conjecture 1.4. [Exact recorded calculation](support-obstruction.txt).

