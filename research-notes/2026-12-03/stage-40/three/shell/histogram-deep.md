# A central one-cell neck forces a route to stripes

Let the square have n=3m columns numbered 1 through 3m, and k=3m². Suppose A is a connected top histogram with b_i=n-a_i cells left in column i. If some m+1 <= c <= 2m has b_c <= 1, every legal plan containing A reaches the vertical stripes in at most two moves.

At most one of the other districts meets column c. Choose a district B avoiding it. Because B is connected, it lies strictly to one side. After reflection suppose B is on the left; reflection preserves the stated central range.

Thus B is contained in columns 1 through 2m-1. The final m+1 full columns outside B form a connected set larger than k. If the complement of B were disconnected, its two connected districts would each form a separate component of size k. Hence the complement is connected.

Let S be the last m columns, and let M be the rest after removing S and B. Project every cell in columns beyond 2m horizontally onto column 2m, fixing all earlier cells. This graph retraction proves M connected. Its size is k and it meets S along column 2m. Fixing B gives the split M,S; fixing S gives the other two vertical stripes. Redundant moves may be omitted.

The retraction argument applies to any district B contained in the first 2m-1 columns, independent of histogram hypotheses. In particular any plan with a central column or row missing a district reaches stripes within two moves. Thus every remaining plan has all three colors in each central column and each central row. Width-two and width-three necks can carry both remaining districts across the same column.
