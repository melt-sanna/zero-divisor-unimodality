# Boundary agreement with arbitrary orders of additional agreement

## Statement

For every fixed integer $R$ there exist two nonisomorphic cographs, with unequal induced-edge polynomials, such that each of the following agrees for the graphs **and, separately, their complements**:

* every coefficient on every exposed edge and vertex of the entire Newton polygon;
* all coefficients with $|S|<R$ or $n-|S|<R$;
* all coefficients with fewer than $R$ induced edges;
* all derivatives in $v$ at $v=1$ of order less than $R$, as full polynomials in $u$.

Passing to complements if necessary makes both witnesses connected. In particular complete independence and clique polynomials, maximum independent set counts, maximum-density exposed faces and every fixed collection of near-full degree-deletion rows cannot together give a universal cograph reconstruction. The full induced-edge polynomial still distinguishes these witnesses. The final argument extends this to arbitrarily prescribed finite lattice depth along every slanted face simultaneously. Neither historical priority nor a Lean check is asserted.

## Concrete starting pair

Write $T(C_1,\ldots,C_r)=\overline{C_1\sqcup\cdots\sqcup C_r}$ and $1=K_1$. In the machine-readable expressions of face_seed.py, the symbol ~ is $T$. The displayed pair has 13 vertices and common degrees $6,7,8,9,9,9,9,9,9,10,11,11,11$. The coefficient of $u^5v^3$ in the first and second polynomial is 1 and 2 respectively. Independent verification constructs their full adjacency lists explicitly, visits all 8192 subsets of each graph, and checks every support-line coefficient by the half-plane definition, both before and after complementation. See face-seed-run.txt. This also certifies, for both orientations, a first difference no earlier than row $u^5$, vacancy order 2, edge order 1 and Taylor order 4 at $v=1$.

## Propagation of decorated Newton boundaries

Call a boundary decorated when all coefficients of monomials on it are retained. For either disjoint union or join, the output decorated boundary depends only on the input decorated boundaries. At a nonzero supporting direction $(a,b)$, a pair of input monomials $(i,e),(j,f)$ contributes the score
$$a(i+j)+b(e+f+\epsilon ij),$$
where $\epsilon=0$ for union and $1$ for join. With $(j,f)$ fixed, its dependence on the first monomial is a nonzero linear functional with coefficients $(a+b\epsilon j,b)$. Hence each maximizing pair uses input boundary monomials on both sides. Coefficients are nonnegative, so checking all pairs of boundary monomials gives exactly the full output face and its coefficients. This holds at every supporting direction. For the complements use De Morgan's rules, interchanging union and join.

## Doubling and strict inequality

For graphs $A,B$ of the same order write
$$X=(A\vee A)\sqcup(B\vee B),\qquad Y=(A\vee B)\sqcup(A\vee B).$$
The operators on polynomials for union and join are symmetric bilinear. On monomials they add the two $u$ degrees and add the two $v$ degrees with the extra nonnegative term $ij$ for join. Denote the inner and outer operations by $F,H$, and put $D=P_A-P_B$, $b=P_B$. Exact bilinearity gives
$$P_X-P_Y=H(F(D,D),F(b,b))-H(F(D,b),F(D,b)).$$
The same identity holds for complements with the operations interchanged. Every term contains two occurrences of $D$. If $D$ starts in $u$ degree $d$, the result starts no earlier than $2d$. If $D$ ends at $u$ degree at most $n-d$, the result ends at most $4n-2d$. Both operations are bilinear over $\mathbb Z[v]$, so divisibility by $v^d$ or $(v-1)^d$ doubles in the same way. Boundary agreement propagates by the preceding argument. Iteration proves the claimed orders, with order $13\cdot4^j$ after $j$ steps.

The graphs produced are genuinely separated by $P$. For positive $u$ and real $v>1$ the join acts at this evaluation by the matrix $K_{ij}=v^{ij}$ on the vectors $a_i=u^i[u^i]P_A(u,v)$ and $b_i=u^i[u^i]P_B(u,v)$, taking coefficients before evaluation of $u$. This matrix is strictly positive definite: if $s=\log v>0$ then
$$z^T K z=\sum_{h\ge0}\frac{s^h}{h!}\left(\sum_i z_i i^h\right)^2,$$
and the Vandermonde matrix at distinct integer indices is invertible. Choose $v>1$ at which the distinct input coefficient vectors differ. Both have first coordinate one, so they are not proportional. Strict Cauchy--Schwarz now gives $P_X(u,v)>P_Y(u,v)$. This establishes the induction, preventing the local switch from accidentally solving the full open problem. Complementation preserves inequality of the symbolic polynomials by its involution on coefficient rows.
## Stronger statement: every exposed face can be thickened

For a primitive integer normal $w=(a,b)$ let $h(w)$ be the common support maximum. Say that two polynomials agree to depth $d$ if every monomial in their difference has $w$-value at most $h(w)-d$, for every such $w$. The bounding polygon is common. Complete equality of decorated boundaries supplies depth one, since lattice support values are integers.

The same switch **doubles this uniform depth**. Expand either term of the difference identity into four bottom-level choices, including two choices from the support of $D$. Holding the other three choices fixed, the contribution of one leaf choice $(i,e)$ to the total score is $(a+bM)i+be$, up to an additive constant. Here $M$ is the sum of the selected counts from the other leaves that are joined to this leaf; it is an integer independent of this leaf choice. The new normal $(a+bM,b)$ remains primitive. A difference choice can therefore be replaced by a monomial of $P_B$ to gain at least $d$ in total score, with the other leaves held fixed. Do this for each of the two occurrences of $D$, recalculating the effective normal for the second choice. The final choices are all from $P_B$, with total score at most the support maximum for the all-$B$ graph with this four-leaf tree. By propagation of decorated faces, that maximum is just the common $h_{X,Y}(w)$. Hence every original monomial in the difference has score at most $h_{X,Y}(w)-2d$. Cancellation cannot introduce a monomial of higher score. This argument also works with both operations interchanged, giving the assertion for complements.

Consequently for every $R$ the examples simultaneously agree at every lattice monomial whose gap from *any* exposed face in its primitive integral normal is $<R$. This supersedes the narrower boundary statement in the opening paragraph. The additional Taylor vanishing at $v=1$ still holds.

