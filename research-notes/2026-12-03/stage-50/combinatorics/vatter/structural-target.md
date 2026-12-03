# Targeted valley search and an unrestricted one-run reduction

**Theorem.** For any compositions U,V, put S=wt(UV), and let f be the rank sequence of U 1^a V. It is weakly decreasing from rank S through the end whenever that range is nonempty. It is unimodal if a≥S−3. The location of the run and the two outer words are arbitrary. Thus in a counterexample of total weight N, every consecutive run of ones of length a satisfies 2a≤N−4.

**Proof.** Let F_a be its rank polynomial. The integer polynomial D=F_1−F_0 is coefficientwise nonnegative by inclusion, and

    F_a = F_0 + (1+z+⋯+z^{a−1}) D.

For a=0 the interval sum is zero. To prove the identity, if U and V consist entirely of ones, F_a=1+⋯+z^{S+a}. Otherwise split at a fixed maximal part >1 in UV. Exactly one child in the maximum decomposition contains the varying run. The expression in Zhang–Zhang Lemma 2.1 is affine in that child's polynomial. Induction on the number of fixed parts >1 proves the identity for all U,V. Consequently the rank differences are the coefficients of (1−z)F_0+(1−z^a)D. At rank S+1, D has coefficient one and the first summand has coefficient minus one, even at S=0. Above S+1 both unshifted terms vanish. Thus every difference at rank ≥S+1 equals −D_{k−a}≤0. By the hereditary-pattern bound the sequence increases through ceil((S+a)/2), at least S−1 when a≥S−3. This leaves at most a single step between the increasing and decreasing ranges. [Zhang–Zhang, Lemmas 2.1–2.2](https://arxiv.org/html/2611.28619v2)

## The previously failing finite window

Let T=(4,2,1,3,3,2,1,3,1), X=1^18 T of weight 38, Y=(1), M=5. Write q_X and q_Y for reversed arm polynomials, p=q_X q_Y. At reverse rank j the core difference is c_j=p_j−2p_{j−M}+p_{j−M−1}. The actual difference adds the two differences of z^{M+wt(Y)}q_X and z^{M+wt(X)}q_Y.

| Reverse rank | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Core difference | −122 | −164 | −79 | −15 | 1 | −1 | −11 |
| Arm correction | 424 | 253 | 108 | 31 | 7 | 4 | 2 |
| Actual difference | 302 | 89 | 29 | 16 | 8 | 3 | −9 |

The core alone really has a valley. Every preceding negative core difference is repaired by at least 16 in the actual polynomial. At j=17 the correction must fall by at least 17 with the core fixed to produce a negative sign. The subsequent positive difference survives. This is a failure of the sufficient estimate, without a failure of Vatter's conjecture.

## Two-parameter infinite certificates

For the following fixed skeletons a,b run over **all** nonnegative integers. The program found no actual rank valley.

| Patterns, with concatenation implicit | Fixed choices | Skeletons | Finite representatives |
|---|---|---:|---:|
| 1^a T M s 1^b h; or 1^a h 1^b T M Y | M=4,…,8. In the first type 1≤s,h<M. In the second type 2≤h<M and Y is one of (1),(1,2,1),(2,1,3),(3,1,2),(2,2). | 235 | 671,085 |
| 1^a T M Y, h 1^a T M Y, or 1^a h T M Y | M=4+b; h=2,3,4; Y is every nonempty word of length at most 3 on 1,…,4. | 588 | 1,627,366 |

**Why the representatives suffice.** In these patterns F_{a,b} is separately affine in [a]=1+⋯+z^{a−1} and [b]. For a one-run this is the theorem's identity. For the peak M=M0+b it follows from S_{M0+b}=S_{M0}+z^{M0+1}[b] in the maximum decomposition. Thus four evaluations at a,b=0,1 give an identity

    F_ab = F_00 + [a] A + [b] B + [a][b] C.

Multiplying by (1−z)^2 puts this into the form of four signed fixed blocks at offsets 0,a,b,a+b. Every block has support in [0,L], where L=wt(w_00)+2, by the four-evaluation degree bounds. The cumulative sums of their superposition give the actual rank differences. Their signs can only change at a block event. Sorting the offsets yields successive gaps r,d,r for r=min(a,b), d=|a−b|. Replace r,d by min(r,L+1), min(d,L+1): no order or coincidence of labeled events can change, since events from offsets separated by more than L do not overlap, and the orientation of the middle two offsets is retained. Within gaps the cumulative sum is constant, so enlarging a gap cannot create a new sign. This proves the finite reduction including ties and zero lengths. The code tests for a negative difference before a positive one. It bounds signed-integer arithmetic and checks one interior representative per skeleton against the independent earliest-letter greedy recursion. These families contain the original long-prefix example and permit arbitrarily large parameters. The residual general problem allows more independently varying runs, heights and longer opposing arms. [Reproducible verifier](structural_target.py)
