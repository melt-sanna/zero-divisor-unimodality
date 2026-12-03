# Exact results for the local bilinear rings

For $B:V\times V\to W$ symmetric bilinear over $\mathbb F_2$, form $R=\mathbb F_2\oplus V\oplus W$ by adjoining a unit to the nilpotent algebra whose only products are products of vectors in $V$, given by $B$. The maximal ideal $V\oplus W$ has cube zero. All its nonzero elements and no units are vertices. For each nonzero $v$, its $|W|=t$ lifts form a clique if $B(v,v)=0$, or an independent set otherwise. Distinct fibers can both be used precisely when $B(u,v)\ne0$. The $t-1$ nonzero elements of $W$ are universal vertices. Thus a compatible support with $a$ anisotropic and $b$ isotropic vectors contributes $((1+x)^t-1)^a(tx)^b$. Sum over all supports including the empty one and add $(t-1)x$.

A genuine log-concavity counterexample for this local family has dimension pair $(6,2)$. The two coordinate forms are encoded in pencil-witness-data.txt by the bits of entries. The alternating pencil is the sum of a binary symplectic plane valued in $\mathbb F_2\subset\mathbb F_4$ and the ordinary determinant of pairs in $\mathbb F_4^2$ valued in $\mathbb F_4$, up to basis choices. In orders $11,12,13$, the support counts are respectively $21564,3810,720$ and $3810^2<21564\cdot720$. The actual graph coefficients are these numbers times $4^{11},4^{12},4^{13}$, so the strict LC failure persists. The independence polynomial is unimodal.

## A closed form with strict log-concavity

Let $B$ be alternating with one-dimensional image; allow any radical or larger $W$. Quotient by the radical to a binary symplectic space $E$ of dimension $d\ge2$, and put $t=|W|\,|\operatorname{rad}B|$. All nonzero projected fibers have $t$ vertices and are cliques. The zero fiber supplies $t-1$ universal vertices. Put $D=2^d$. For $k\ge2$, $s_k=t^k a_k$ where $a_k$ counts the unordered $k$-subsets of $E$ pairing to $1$ off the diagonal. In particular $s_0=1$, $s_1=Dt-1$, $a_1=D-1$ and
$$\frac{(k+1)a_{k+1}}{a_k}=
\begin{cases}
D/2,&k=1,\\
2^{d-k},&k\textrm{ even},\\
2^{d-k}-1/2,&k\ge3\textrm{ odd}.
\end{cases}$$
Use the ratios only for $1\le k\le d$; the last nonzero degree is $d+1$. The Gram matrix $J+I$ is invertible for even $k$, and for odd $k$ its kernel is the span of the all-ones vector. A linearly independent compatible tuple has $2^{d-k}$ extensions (the linear constraints have full rank, and exclude its members). A dependent odd tuple sums to zero and has no extensions. For odd $k\ge3$ start from an even $(k-1)$-tuple. Exactly one of its $2^{d-k+1}$ extensions is the sum of its members; this is the only dependent extension. This proves the stated average. For $d+1$ the Gram rank is $d$ and every tuple is dependent; no further extensions exist.

The average numbers of extensions decrease strictly with $k$ through $d$ (for odd $k<d$, $2^{d-k}-1/2>2^{d-k-1}$). Dividing by $k+1$ preserves this strict decrease. At the adjusted first coefficient, $s_2/s_1=t^2 D(D-1)/(4(Dt-1))\ge t(D-1)/4>tD/12=s_3/s_2$, since $D\ge4$. Also $(Dt-1)^2>s_2=t^2D(D-1)/4$, since $Dt-1\ge Dt/2$. This proves strict log-concavity for the full independence polynomial of the stated family. It does not settle the general question.
