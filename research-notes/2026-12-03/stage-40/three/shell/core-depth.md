# Depth of the central tricolor condition

Use a side N=3q square. A core plan uses all three colors on each complete row and column indexed q+1 through 2q. A connected district projects onto an integer interval along either axis. Thus the tricolored lines in each direction form a single interval, the intersection of the three district projections. The core test just asks if both intersections contain the central third.

**Independent check of stripe access.** If a district misses a central line, reflection and transposition put it strictly left of column 2q. The rightmost q+1 columns then form a connected subset of its complement with (q+1)N>k cells. Both remaining districts must meet this subset, as neither can contain it alone. They are connected and exhaust the complement, so their union is connected. Truncating this union at column 2q retains connectivity: replace each path excursion strictly to the right of column 2q by the vertical interval joining its entry and exit on that entirely free column. This gives the middle k-cell piece of the split that makes the last q columns a district. A second split yields the vertical stripes. Transposition gives horizontal stripes. Thus every noncore plan is at distance at most two from one of the two stripe orientations. Conversely both stripe plans are noncore. Distance to the noncore class differs by at most two from distance to the nearer stripe orientation, allowing infinite distance.

**Exact six-square calculation.** Of 129040 unlabelled core plans, 128984 have distance one from the noncore class, and 56 have distance two. All 56 have three pairwise-adjacent districts touching the perimeter. One is

    AAAAAA
    AABBBA
    CABCBB
    CAACCB
    CCCCCB
    CCBBBB

The verifier enumerates all 12-cell connected subsets of each outer three-row or three-column slab. These are exactly the shapes missing a central line. For each it enumerates every connected 12+12 split of its complement; each remaining district is marked as a valid fixed district if the other two districts are adjacent. Independently enumerate every core partition by growing the part containing the smallest cell, then the part containing the smallest remaining cell, and checking the final remainder. Its distance is one exactly when one of its three masks is marked. A second round marking the legal fixed districts of these distance-one plans checks distance two. Enumeration grows connected sets with a persistent sibling exclusion mask to avoid duplicate orderings. [Verifier](CoreSix.cs) and [actual output](core-six.txt).

**Widths that persist under every choice of moves.** Take the level-h initial square map of Akitaya et al., scale its endpoint mesh to N by N as in [the discrete transfer](../geometry/continuous-lower.md), and normalize physical coordinates back to the unit square. After any t discrete moves with 0<=t<=h/4-1, set l=h-4t-1. Every district intersects every column whose normalized center is strictly between epsilon+1/N and 1-epsilon-1/N, and every row whose normalized center is strictly between d_l+1/N and 1-d_l-1/N, where

    epsilon < 1/18,
    d_l = 2(3^(-l)-3^(-h)) + 3^(-(h+l+1)/2).

Indeed the fixed, area-preserving trivalent mesh represents each move continuously with the initial regions unchanged. Lemma 21 of the source yields an arc per district with the level-l spacing invariant. Each arc crosses the full middle horizontal extent. Its bottommost segment lies in the lowest uncertainty band, above a gap of height at most 2(3^(-l)-3^(-h)); the band's height is at most 3^(-(h+l+1)/2). Its topmost segment similarly lies above height 1-d_l. Each point of a perturbed cell is within (1/2+1/10)/N in either coordinate of its original cell center. Hence in either coordinate the district's original center extrema reach past the claimed open interval endpoints (with the stated 1/N margin), and interval projection gives every intermediate line. [Primary source, §5, spacing invariant and Lemma 21](https://arxiv.org/pdf/2307.00704).

For t<=h/4-1 we have l>=3 and d_l<=3*3^(-l)<=1/9. For large N these guaranteed tricolored bands contain the central thirds. The entire radius-floor(h/4-1) ball is thus core. The construction has log N=O(h), so the distance to noncore is at least order log N along this sequence, including infinite distance if unreachable. This quantitative obstruction uses the bands of every intermediate district directly and needs no conversion between stripe orientations. At fixed N, the number of missing central lines is identically zero throughout this ball. No bound on distance depending only on that deficit, uniformly in N, is possible.
