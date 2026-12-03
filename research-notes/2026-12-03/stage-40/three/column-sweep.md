# Why columnwise straightening alone fails

Consider intermediate districtings in which **every column** has three nonempty consecutive runs in the same order, top A, middle B, bottom C. Here is an infinite family of valid full square-grid instances in which no nontrivial ReCom can preserve this restriction, even if the entire two-district interface may be redrawn at once. The original unrestricted moves still apply.

Use $n=3m$ with $m$ any positive odd multiple of five and put $s=(m-1)/2$. Number columns starting at zero and let $a_i,c_i$ be their top and bottom run lengths. Repeat the following two profiles with period five:

$$a=(s+1,s+1,6s+1,s+1,s+1),\qquad
c=(5s+1,1,1,1,5s+1).$$

The board side is $6s+3$, a multiple of five. Each profile sums to $5(2s+1)=5m$ per period. Thus A and C have equal area $nm=n^2/3$, and B has that same area. The top and bottom districts are connected by their respective boundary rows. The middle runs in consecutive columns overlap, as verified by the inequalities below. A and C have no common side, including between columns.

For a fixed bottom profile $c$, write $U_i(c)=n-1-\max_{|i-j|\le1}c_j$, using in-board indices. Middle connectivity is equivalent to overlap between the two nonempty middle runs at each pair of consecutive columns. A plan with bottom profile $c$ therefore must satisfy $a_i\le U_i(c)$ for all $i$, and symmetrically $c_i\le U_i(a)$. Conversely these inequalities give all the required overlaps. In the displayed periodic construction, $a_i=U_i(c)$ and $c_i=U_i(a)$ everywhere, including the boundary columns. Indeed, a peak in $a$ at column 2 of each period forces the three consecutive low entries of $c$, and each off-peak column lies within distance one of a high entry in $c$.

Holding C fixed leaves no way to increase even a single top height, while their prescribed sum prevents decreasing any of them. The symmetric argument holds with A fixed. A and C cannot be recombined with B fixed because they are nonadjacent. Relabeling a possible same-order outcome does not add a move: if C stays fixed it is still the bottom district, and whether two unlabeled districts above have exchanged their names has no effect on the heights. The unrestricted one-step theorem can nevertheless make the three districts pairwise adjacent. Any approach starting from these states must permit some column to lose a color, acquire separated runs of one color, or otherwise exit this ordered class. [One-step theorem](graph/one-move-theta.md)

~~~powershell
python stage-40/three/column_sweep.py
~~~
