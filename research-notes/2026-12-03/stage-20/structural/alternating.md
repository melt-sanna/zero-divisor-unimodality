# A binary alternating local-ring family

**Theorem.** Let R be a finite commutative unital local ring with maximal ideal M, with |M²|=2 and x²=0 for every x in M. Its ordinary zero-divisor graph has a strictly log-concave independence sequence on its support.

Put S={x in M : xM=0}, s=|S|, V=M/S, D=|V|. Multiplication defines a nondegenerate alternating form B on V over F₂, valued in M² identified additively with F₂. Indeed 2M lies in S, and the radical is exactly S before quotienting. Write d=dim V, an even integer at least 2. All nonzero elements of M are vertices. The s−1 nonzero elements of S are universal vertices. In all other fibers one may use at most one lift, since B(v,v)=0. Thus i₀=1, i₁=sD−1 and, for k≥2, i_k=s^k T_k/k!, where T_k counts ordered k-tuples of vectors with all off-diagonal pairings one.

Write L_j for the number of such tuples that are linearly independent. L₁=D−1. The Gram matrix of a j-tuple is I+J, of full rank for even j and with kernel spanned by the all-ones vector for odd j. A dependent tuple therefore has sum zero and odd length, and admits no extension (pairing a putative new vector with the sum would give 1). For a linearly independent j-tuple the extension equations have 2^(d−j) solutions. Of these, exactly one lies in the span when j is even, and none when j is odd, by solving (I+J)c=1. Each extension is automatically distinct and nonzero. Hence, for 1≤j≤d,
    
    T_(j+1) = L_j 2^(d−j)
    L_(j+1) = L_j (2^(d−j) − [j even]).

The support ends at d+1. For 2≤k≤d,
    
    i_(k+1)/i_k = s (2^(d−k+1) − [k odd]) / (2(k+1)).

These ratios strictly decrease, since their numerators decrease weakly and remain positive. At the two initial transitions, i₂/i₁ = s²(D−1)D/[4(sD−1)] is strictly less than i₁ (already i₂≤binom(i₁,2)) and strictly greater than sD/12 = i₃/i₂, since 3s(D−1)>sD−1. This proves the claim.

**Scope and provenance.** This is a family with unbounded independence number. For any even d≥2 one realization on F₂ ⊕ V ⊕ F₂ has identity in the first summand, scalar action as usual and product of radical elements (v,z)(w,t)=(0,B(v,w)) in V ⊕ F₂. Extra annihilator summands give arbitrary powers of two for s≥2. The binary symplectic graph itself is classical. See [Tang and Wan, Symplectic Graphs and Their Automorphisms](https://arxiv.org/abs/math/0411452). This proof gives no general result for nonalternating forms or larger images, and no assertion of priority.
