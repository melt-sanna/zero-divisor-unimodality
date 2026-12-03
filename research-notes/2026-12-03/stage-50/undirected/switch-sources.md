# Transition switches and source audit

**Conclusion.** This search found exact encodings and counting identities, but no primary-source theorem establishing ABS Conjecture 58 or a general successive-ratio inequality for its undirected circuit counts. The inequalities below are direct deductions, not claims of literature priority. The conjecture itself is stated in [Arratia–Bollobás–Sorkin, §12](https://arxiv.org/pdf/math/0209045#page=20).

## Switching identity

Let $a_k$ count labelled local matchings producing $k$ circuits, and let $N=\sum_v\binom{d_v}{2}$ for degrees $2d_v$. For a system $P$, let $S(P)$ count choices of two transition pairs at one vertex whose pairs lie on the same circuit, and $D(P)=N-S(P)$ count choices on distinct circuits. Re-pairing the four stubs in the other two ways gives, respectively, one split and one unchanged circuit count in the same-circuit case, and two joins in the distinct-circuit case. Count reversible switches between levels to obtain

$$\sum_{|P|=k}S(P)=2\sum_{|Q|=k+1}D(Q),\qquad a_k\,\mathbb E_k S=2a_{k+1}\,\mathbb E_{k+1}D.$$

This remains valid for loops, multiple edges, and multiple edge-bearing components; each pair of transitions and replacement is counted with its vertex and four stubs. Free circles add to $k$ but contribute nothing to $N$. If the denominator is positive, $a_{k+1}/a_k=\mathbb E_kS/(2\mathbb E_{k+1}D)$. The mere bounds $0\le S,D\le N$ do not compare these conditional means across levels, so they do not imply unimodality or log-concavity. This is a useful target for a stronger conditional inequality, not such an inequality itself.

The same four-stub analysis is a boundary-state formulation: holding all other transitions fixed produces two paths joining the four stubs plus any closed circuits. A closure matching equal to the induced path matching creates two circuits, and either other matching creates one. The three boundary states may have different coefficient distributions when the exterior is summed; their equality or ratio ordering does not follow from this local identity. The chain calculation in [touch/RESULT.md](touch/RESULT.md) imposes additional symmetry.

**A conditional ordering that actually fails.** Write \(t_k=\sum_{|P|=k}D(P)\), \(T(x)=\sum t_kx^k\), and \(J(x)=\sum a_kx^k\). Summing the switching identity gives \((x+2)T(x)=NxJ(x)\). On the [doubled-rung prism](prism.md), \(N=2n\). Descending from the three highest coefficients gives
\[
\mathbb E_{n+2}D=2n,\qquad \mathbb E_{n+1}D=2n-1,\qquad
\mathbb E_nD=2n\left(1-\frac{8n-4}{3^n+20\binom n2+2n-1}\right).
\]
Thus the mean number of different-circuit contacts need not rise with the circuit level. At \(n=5\) the three means in increasing level order are \(1040/113,9,10\). For every \(n\ge5\) the decrease is strict. All these levels are already on the decreasing side of the unimodal sequence. The weaker requirement that \(\mathbb E_kD\) cross \(N/3\) only once (from below to above, allowing equality) would still suffice: adjacent levels both below force \(a_{k+1}\ge a_k\), while adjacent levels both above force \(a_{k+1}\le a_k\). Algebraically this is unimodality of \(J(x)/(x+2)\), since \(t_k=N[x^{k-1}]J(x)/(x+2)\) and \(a_k=[x^{k-1}]J(x)/(x+2)+2[x^k]J(x)/(x+2)\). No general proof of that requirement is available here.[Exact example output](prism-output.txt)

## Orientation and normalization

For an undirected transition system, independently orient every resulting circuit. This produces an Eulerian orientation $D$ and a compatible directed transition system, bijectively; loops use their distinguishable ends. Consequently $J_U(2x)=\sum_D J_D(x)$. A free circle has two orientations. Connected components multiply in $J$ and their minimum circuit count adds; unimodality of each summand or factor alone does not prove that of the sum or product. See the existing [orientation-mixture audit](../wires/undirected-spread-nine.md) for its stronger binomial-basis calculation and hypotheses.

For the normalization in [Panzer–Yeats, Definition 2.2](https://arxiv.org/pdf/2304.05299#page=12), $J_U(x)=x\,m_U(x+2)$, including the exponent $|P|-1$ in their definition. The corresponding directed convention is $J_D(x)=x\,m_D(x+1)$; see the directed/undirected transforms in [Ellis-Monaghan–Merino, Part II](https://arxiv.org/abs/0806.4699). A shift changes coefficient sequences: positivity or unimodality in the Martin basis does not automatically transfer to the circuit-count basis. The orientation identity also weights a $k$-circuit system by $2^k$, not by a graph-independent constant.

## Nullity and matroids: scope of the reduction

For a 4-regular graph, choose an Euler system, one Euler circuit per edge-bearing connected component. The [extended Cohn–Lempel equality, Traldi, §2](https://arxiv.org/pdf/0903.4405#page=4) expresses the circuit count as $c+\operatorname{null}_{\mathbb F_2}I_P$, where $I_P$ is the interlacement matrix modified according to the three transitions: delete vertices following the Euler system, keep the others, and put a diagonal 1 on orientation-inconsistent transitions. Thus summing over all three choices is a nullity enumerator; the two-choice oriented case is a restriction, not the entire undirected polynomial. For general even degrees this formula is not directly a matrix on the original vertices; a valid reduction would need its own multiplicities and component bookkeeping.

The [multimatroid transition polynomial](https://documentserver.uhasselt.be/bitstream/1942/26415/2/bin_mm_pol_div2.pdf#page=19) packages these three choices as transversals of vertex triples, and its nullity formulas recover the global interlace polynomial. This is a constrained transversal distribution, not the ordinary independent-set or characteristic-polynomial coefficient sequence of a matroid. Therefore matroid characteristic-polynomial log-concavity, or activity expansions such as [Las Vergnas’ activity theorem](https://arxiv.org/abs/1205.5247), do not automatically yield the required inequalities. A special bipartite fundamental-graph relation to a diagonal Tutte polynomial also needs the exact graph and variable shift to be checked; it is not a general reduction.

The distinction between graph classes matters: [Danielsen–Parker](https://arxiv.org/pdf/0804.2576#page=8) found non-unimodal ordinary interlace polynomials for general graphs, disproving a different ABS conjecture. Those examples alone do not disprove the circuit-partition conjecture, whose interlace graphs arise from Euler systems, nor do they establish the undirected three-transition case. No stronger general ratio bound or local boundary-state inequality was located in the primary sources inspected.
