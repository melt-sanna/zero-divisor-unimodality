# The low-rank Gram moment certificate cannot be realized by a circle graph

Let W be an n-chord word and A its crossing adjacency. In the directed Euler tour construction let S be the sites at which we switch away from that tour. The circuit-nullity formula gives b(S)=1+nullity A[S]. Fully switching gives v=b([n]) circuits covering the 2n directed edges. A fully switched circuit of length L persists whenever S contains all its visited sites; there are at most L distinct such sites.

For a uniform t-subset S put f(d)=choose(n-d,t-d)/choose(n,t), extended by zero for d>t. This is the probability of containing d prescribed distinct sites. The identity f(d)=choose(n-d,n-t)/choose(n,n-t) shows that it is decreasing and discretely convex by two uses of Pascal's identity (for n-t>=2). Extend by piecewise linear interpolation and by zero past n. The circuit lengths sum to 2n. Hence

    E[b(S) | |S|=t] >= sum_over_full_circuits f(length) >= v f(2n/v).

The first inequality counts distinct surviving circuits; a site that appears twice in a circuit only improves the survival probability.

In particular let n=1024 and rank A<=492. Then v>=533 and 2n/v<4. At t=492 the right-hand side exceeds 28, since 533 choose(492,4)/choose(1024,4)>28. Thus E[nullity A[S] | |S|=492]>27. By Jensen, E[2^nullity | |S|=492]>2^27. This layer alone has probability choose(1024,492)/2^1024>1/100. The excess 2^nullity-2^max(0,|S|-492) is everywhere nonnegative, and on this layer its subtracted term is 1. Its unconditional mean is therefore greater than (2^27-1)/100, much larger than 3. **Every** adjacency meeting the 1024-vertex stage-40 rank and excess-moment certificate is noncircle. This says nothing about whether circle graphs can have a coefficient valley by a different mechanism.

## The unrestricted random word has a real-rooted mean

Choose a uniform perfect matching on 2n cyclically ordered endpoints. Conditional on |S|=m, its induced diagram is the uniform m-chord diagram. Write H_m(x) for the mean x^b when *all* m chords are switched, with H_0=x. The Harer–Zagier formula reads

    1 + 2 sum_(m>=0) H_m(x) u^(m+1) = ((1+u)/(1-u))^x.

It counts cycles of the long cycle times the uniform matching, which are the fully switched circuits. The mean circuit polynomial R_n sums over all 2^n choices and equals sum_m choose(n,m) H_m. Its ordinary generating series is obtained by the binomial substitution u=z/(1-z), so

    1+2 sum_(n>=0) R_n(x) z^(n+1) = (1-2z)^(-x),
    R_n(x) = 2^n x(x+1)...(x+n)/(n+1)!.

Thus uniform pairing followed by uniform switching gives exactly the cycle-count distribution of a uniform permutation on n+1 symbols. Its mean polynomial has real nonpositive roots. In particular the unrestricted chord-word mean does not supply an analogue of the stage-40 average valley. [Harer–Zagier series, Proposition 7](https://dmtcs.episciences.org/articles/3033/download#page=8) and [directed interlace identity, ABS Theorem 24](https://arxiv.org/pdf/math/0209045).

## Four-circuit obstruction

For any connected directed 2-in/2-out graph with at least one vertex, toggling one prescribed switch pairs states whose numbers of circuits differ by exactly one. Thus its coefficient sums over the two parities agree. Every one-circuit state goes to a two-circuit state, so a_1<=a_2. If the maximum number of circuits is at most four (padding missing entries by zero), the parity identity implies a_3-a_4=a_2-a_1>=0. Therefore the coefficient sequence is unimodal. This includes the closure of any layered switch network with at most four forward strands, regardless of length or closing permutation.
