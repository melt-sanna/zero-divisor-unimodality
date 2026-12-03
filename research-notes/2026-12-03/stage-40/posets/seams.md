# A transfer identity for repeated graded blocks

Let $P$ be a finite pure poset with at least three ranks, a designated minimum-rank element $q$ and maximum-rank element $p$. Assume every element directly above $q$ has a second predecessor and every element directly below $p$ has a second successor. Make $m$ copies in ordinal sum. At each join remove just the comparison between $p$ in the left block and $q$ in the right block. This comparison was a cover, so removing it preserves transitivity. The two assumptions ensure that no jump of two ranks becomes a cover. For example, every element below the removed $p$ can still reach the next $q$ through a different maximal element. The dual argument deals with elements above the next $q$. Thus the resulting poset remains pure.

For $i,j\in\{0,1\}$, let $P_{ij}$ denote $P$ with $q$ removed if $i=1$ and $p$ removed if $j=1$. These deletions preserve the rank span and purity under the same assumptions. In a linear extension of the joined poset, the only possible inversion between two blocks is the adjacent transposition of a designated pair at a seam. When the right $q$ precedes the left $p$, every other left element must already have appeared and all other right elements must follow $p$. Choose the bits $b_1,\ldots,b_{m-1}$ specifying the inverted seams and put $b_0=b_m=0$. Removing the swapped pairs gives one ordinary extension of each $P_{b_{i-1},b_i}$. Conversely, concatenating these extensions and inserting the swapped pairs reconstructs the original word. Label entire blocks in their ordinal order. Each selected seam contributes one descent, with increasing transitions on both sides. The intervening word is nonempty since there are at least three ranks. It follows that

$$W_{\rm join}(t)=\sum_b t^{\sum b_i}\prod_{i=1}^{m}W_{P_{b_{i-1},b_i}}(t).$$

With $u=t/(1+t)^2$, write $A,B,C,D$ for the gamma polynomials of $P_{00},P_{01},P_{10},P_{11}$ in that order. Each selected seam deletes exactly two vertices across the blocks. Consequently the equivalent gamma recursion has initial row $(1,0)$, transition matrix $\left(\begin{smallmatrix}A&uB\\ C&uD\end{smallmatrix}\right)$ at the first $m-1$ blocks, and final column $(A,C)^{\mathsf T}$. The formula covers every number of repeated copies. Real-rootedness of its output for arbitrary inputs is open in this project.

The exact program checked 240 multi-block inputs with three or four repetitions. For the first three inputs of each run it independently recomputed the full doubled poset by a direct order-ideal recursion. As a diagnostic for large powers of the transition matrix, 1,300 additional inputs satisfied the negative-real-zero test for $(A+uD)^2-r u(AD-BC)$ at $r=1,2,3$. This diagnostic supplies no certificate for all real $r$ or all powers. The tests used square-free root counts, including repeated-root cases.

~~~powershell
python stage-40/posets/seams.py --width 3 --height 4 --copies 3 --samples 80
python stage-40/posets/seams.py --width 3 --height 5 --copies 4 --samples 100
python stage-40/posets/seams.py --width 4 --height 3 --copies 4 --samples 60
python stage-40/posets/seams.py --spectral --width 3 --height 6 --samples 500
python stage-40/posets/seams.py --spectral --width 4 --height 5 --samples 500
python stage-40/posets/seams.py --spectral --width 5 --height 4 --samples 300
~~~
