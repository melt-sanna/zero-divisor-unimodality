# Exposing a boundary strip in the square

Let the board have 3m rows and 3m columns. A district has k=3m² cells. Let T be the top m rows. Sharing a fixed district gives a legal one-step transition between two distinct plans precisely when the union of their other districts is connected. This caveat matters if the fixed district separates the square.

**Two-step criterion.** Write M and D for the middle and bottom horizontal m-row rectangles. Suppose a district A misses D and R=(T∪M)∖A is connected. If R touches D, the two districts other than A can be replaced by R and D. They have size k, and their union is connected by the touch assumption. Keeping D fixed now replaces A,R by T,M. This proves connectivity to the horizontal strips for all such plans. Rotations and reflections give eight oriented tests. In particular it works whenever A consists, column by column, of a top-justified prefix of height at most 2m−1: R contains the whole last row of M and is upward-connected to it by vertical segments (traversed downwards from each cell).

**One-cell error can always be repaired.** For m≥2, suppose A=(T∖{q})∪{e}, with e outside T. Connectivity of A forces e to be immediately below the bottom row of T, with the cell above e different from q. The district containing q must connect q to cells outside T, so q is in T's bottom row. Thus R=(M∖{e})∪{q} is connected and touches D. Indeed deleting a top-row cell of the at-least-two-row rectangle M leaves it connected, and q touches a surviving top-row cell. The criterion applies even when q and e are arbitrarily far apart horizontally. For m=1 the criterion's middle-row argument requires a separate small case.

**Strict row-major improvement fails.** On the 6-square start with

    BBBBBB
    BCCCCB
    BCAACB
    CCAABB
    CCAAAA
    CCAAAA

The top-left district holds the first seven cells in row-major order. No move gives any district the first eight. To improve, the fixed district must be A, since both B and C intersect the required eight. The union B∪C then has 24 cells. After removing the prescribed eight, there are 16 remaining. Enumerate the four extra cells needed by the district containing the prescribed eight, checking its connectivity and that of the 12-cell complement. None works. This is tested by sweep.py using enumeration of all connected supersets of the prescribed prefix; replacing it by 1820 four-subset tests gives an independent direct check.

A move preserving seven followed by one gaining cells does work. Successive plans are shown below; colors are renamed between plans as districts are unlabeled.

    AAAAAA    AAAAAA
    ABBBBA    AAAABB
    ACCBBA    ACCABB
    CCCBAA    CCCBBB
    CBBBBB    CBBBBB
    CCCCCC    CCCCCC

Thus the example rules out a strictly increasing single-step prefix invariant. Connectivity of every constant-prefix component to a plan allowing improvement remains open here. Emre, Jerison and Veomett prove the three-row case and identify winding as the obstacle to extending it. [Section 4](https://link.springer.com/article/10.1007/s44007-026-00252-7)
