# Equivariant inverse Z at corank two and three

## A character formula for arbitrary rank-two duals without coloops or loops

Let N=M* be loopless rank two on E, with parallel classes H, and suppose M is loopless. Fix any element g of the automorphism group. Multiply each coefficient character at g by the sign of g on E; this is tensoring with a one-dimensional character and does not change any two-factor gap. Write P_E(t)=product over cycles of g of (1+t^length). For invariant selections D, let f(D) count fixed elements and let j(D) count unordered pairs of fixed elements from different parallel classes. Let s(D) count 2-cycles crossing between classes. Begin a polynomial U with

    sum over invariant D of [1-f(D)+j(D)-s(D)] t^|D| - 1.

For each g-stable individual parallel class H set

    B_H = sum over nonempty invariant D subset H of (f(D)-1)t^|D|.

Add B_H and t B_H times the sign-twisted inverse-KL character of the circuit on E minus H. The sign-twisted inverse Z character in degree i is then [t^(2+max(i,r-i))]U. The circuit on h elements has sign-twisted Q in degree zero equal to f-1, where f is its number of fixed elements. At 0<i<(h-1)/2 its coefficient is

    sum over invariant i-sets J of (f-f(J)-1)
       - sum over invariant (i+1)-sets K of (f(K)-1).

Here the first sum is the uniform inverse-Z character after twisting (the hook on the complementary set is the standard representation), and the second is the contribution of proper Boolean restrictions by the defining flat formula. Its actual action at elements outside the chosen stable H is used.

To prove the formula, the sign-twisted top Möbius representation of the dual of any rank-s matroid N' at g has character (-1)^s times the sum, over invariant independent I of N', of (-1)^(number of cycles in I). This is the fixed-subset form of inclusion–exclusion over spanning subsets of its dual: in the Boolean lattice of unions of g-cycles the Möbius sign is (-1)^(number of cycles); summing these weights over spanning subsets gives the Möbius number of the fixed-flat lattice by closure (for a nonempty fixed flat the sum over all contained subsets is zero). Taking complements and removing the ground-set permutation sign leaves just (-1)^s. With loops present in the dual of N', the spanning-subset sum cancels over the loop cycles; such terms are not flats and contribute zero.

Apply this to N|D. If D spans two or more classes its rank is two and the independent selections give precisely 1-f+j-s. The restriction M|(E minus D) is then Boolean with its permutation sign. When D meets only one class H it must be g-stable, the face contributes only if |D|>=2, and the sign-twisted Möbius number is f(D)-1; its contraction rank is |D|-1. The restriction is a circuit on E minus H together with coloops. The two factors here are preserved individually by g, and the equivariant Q is their tensor product (this follows directly by multiplicativity of equivariant incidence inversion for a product-preserving action); twisting removes the coloop sign. These terms yield the two B_H corrections above. Finally the full flat contributes Q_M below half the rank. Palindromy recovers the low half of Y. The computation of the four generating sums by marking one or two fixed points or one crossing 2-cycle is implemented in codual.py. This is a character-level refinement of the [prior scalar derivation](../../inverse-z/graphic/corank-two.md).

Five dual matroids with unequal, repeated or moving parallel classes were checked against the separate fixed-flat lattice computation at 30 group elements apiece (identity plus 29 seeded permutations, which need not be distinct); every character and sign agreed. See codual-audit-output.txt.

## Exact tensor-square and cross-product checks

For each parallel class length l appearing m times, the full action is S_l wreath S_m; distinct sizes form a direct product. The explicit class and multipartition character rules in codual.py are the colored Murnaghan–Nakayama rule: removing a rim hook of length j from character color lambda contributes its rim-hook sign times chi_lambda(mu), where mu labels the monodromy conjugacy class. The wreath character tables were checked against exact weighted row orthogonality before testing. The streamlined m=1 path uses the ordinary symmetric-group table and explicitly rechecks orthogonality when l<=12. Multiplicities of every one-step difference were checked by diagonal class-function multiplication and inner product. The implementation includes the mixed theta family of lengths (1,2,k) as well as equal-sized moving branches. See codual-output.txt for the actual full-group ranks and orders. For the full groups of doubled dual parallel classes with 7,8,10,12,14 or 16 classes, all four one-dimensional irreducibles passed through rank 30; these tests do not check their higher dimensional irreducibles (wreath-linear-output.txt).

For corank three, separate calculations work directly in fixed-flat lattices. The duals of a rank-three uniform simplification on m classes of common size l passed under S_l wreath S_m at (l,m)=(2,4),(2,5),(3,4),(2,6), with ranks 5,7,9,9. The duals of Fano with 2 through 5 copies at one point passed under their full automorphism groups, covering ranks 5 to 8. See corank_three.py and corank-three-output.txt. No negative multiplicity or unrestricted Conjecture 1.4 conclusion was obtained.

