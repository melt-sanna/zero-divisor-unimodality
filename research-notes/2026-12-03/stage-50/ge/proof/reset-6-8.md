# Exact signed-through resets on six and eight ordinary wires

A six-wire word of 28 ordinary gates and an eight-wire word of 20 ordinary gates annihilate the **entire** signed two-through transfer. Both also force A>=B=C in the complete four-port gadget, independently of the sizes, topology, and nonnegative internal weights of the two ends. The slab must separate the two ends without an external bypass. Neither gate count is claimed minimal.

The wire labels are zero-based and a token ij is one ordinary gate on i,j. Apply the tokens in the displayed temporal order; all three local pairings have weight one.

    width 6
    23 45 01 24 35 02 01 01 23 45 04 15 01 01
    02 04 45 03 12 35 04 25 12 12 45 03 23 01

    width 8
    02 13 47 56
    04 15 27 36
    06 15 23 47
    04 16 25 37
    01 23 46 57

**Signed calculation.** The basis on k wires comprises a pair of through labels i<j and a perfect matching of the k-2 other wires. Swapping the ordered through labels multiplies a vector by -1. There are binom(k,2)(k-3)!! such basis vectors: 45 and 420 here. A straight operation leaves this vector fixed. A swap relabels the matching and the two through labels, restoring the canonical ordering with its sign. A cap applied to a pre-existing pair creates an internal circuit and contributes zero. A cap joining the two through endpoints leaves this sector and contributes zero. In the other cases it reconnects the two former neighbors, or moves one through endpoint to the former neighbor of the capped matched endpoint. Summing these three updates gives the ordinary gate. Starting on every basis column at once, the integer product is identically zero, all 2,025 and 176,400 entries respectively. The modular rank used to look for the words is not used to verify them.

**Independent unsigned check and the actual conjecture.** Keep the two labeled left terminals and all k frontier ends as a full matching, so that paired left terminals remain present. This separate calculation uses no signs and zeroes only detached circuits. Start each of the binom(k,2)(k-3)!! separated left boundary settings, apply the whole word, then trace through each separated right setting. Fix the two terminal orders in increasing wire order on each side; reversing one just interchanges B,C. Here A joins the terminals within their own side. All A,B,C counts are exact, and B=C throughout. The minima among the separated boundary pairs are

| wires | pairs tested | minimum B | minimum A/B |
|---|---:|---:|---:|
| 6 | 2,025 | 110,341,193,728 | 1,091,618,291 / 528,715,888 |
| 8 | 176,400 | 15,695,872 | 28,300,345 / 24,543,466 |

All intermediate signed absolute values, unsigned counts, and closure sums are bounded by 3 raised to the word length (one fixed entrance and at most this many gate settings); the 64-bit integer calculations are exact. If either end has already linked its terminals, every valid completion contributes only to A. If an end has an internal closed circuit it contributes nothing. Nonnegative mixing over all end settings therefore gives A>=B=C for arbitrary ends. For a nonzero signature this lies in the nonlinear Ge–Štefankovič region, including the pure-A case.

[Exact verifier](reset_6_8.py) · [Signed update implementation](signed_even_reset.py) · [Recorded integer results and extremal rows](reset-6-8-output.txt). Six-wire discovery used a [rank-two compression search](signed_six_probe.py), followed by joining rank-one words across a short intermediary and deleting redundant sites. Eight-wire discovery used products of perfect-matching layers and integer rechecking. The proof here does not extend the construction to every even width.
