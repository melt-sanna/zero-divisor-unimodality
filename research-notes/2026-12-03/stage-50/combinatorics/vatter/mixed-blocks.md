# Heterogeneous separators with a genuine relative valley

For S_M=z+⋯+z^M put K_X=1+(S_M−1)F_X. The existing maximum identity gives F_{X M Y}=F_X+K_X F_Y for arbitrary arms bounded by M. K_X counts the complement of the old ideal inside the one-letter extension, so has nonnegative coefficients. It can have a strict rank valley even at a strict peak M.

**An infinite relative obstruction.** Let U=(2^9,3,1,2,1), where 2^9 denotes nine parts equal to two; X=U 1^a and M=4. For every a≥16 the first differences of K_X at a+15,a+16 are respectively −15,+22. The claim follows exactly from F_X=F_U+[a]D for D=F_{U1}−F_U, the one-run theorem. Set J=(S_4−1)D. Then

    (1−z)K_X = (1−z)K_U+J−z^a J.

The first two summands together have degree at most 30 since wt(U)=25. D has coefficients 13,21,34,57,110,244 at ranks 11 through 16 (these six numbers can be checked by earliest-letter recursion). Thus J_15=13+21+34+57−110=15 and J_16=21+34+57+110−244=−22. This gives actual wrong-way relative differences for arbitrarily long arms, with a fixed strictly bigger peak. It excludes a proof asserting arbitrary-arm unimodality of the relative polynomial.

**Even a nonempty second factor can preserve that valley.** Take a=19 and Y=(2,2). In the product K_X F_Y the first differences at ranks 34 to 37 are −81, −65, +12, +33. The omitted F_X term contributes −110, −244, −516, −894. Consequently the actual principal ideal still descends at all four ranks. The product varies between 35 and 37 by +45; these values are exact integer computations.

**Analytic explanation of the stable tail.** The full transfer can instead be written

    F_{U 1^a M Y}=F_{U M Y}+[a]D K_Y.

In particular D K_Y is nonnegative even though J is signed. Put S=wt(U M Y). Beyond rank S, the rank differences are exactly −[z^{k−a}]D K_Y, since the degree-S+1 boundary of (1−z)F_{UMY} cancels the top term of D K_Y. Thus a relative valley shifted sufficiently far by increasing a cannot survive in the principal ideal for any fixed second arm. The only remaining search for a given Y is confined to a≤S−4 by the one-run theorem.

## Targeted computations

The first pass selected only relative factors exhibiting actual negative-to-positive change and then looked for right factors preserving it. X was 2^b(3,1,2,1)^c 1^a, with 2≤b≤24, 1≤c≤3, 1≤a≤4b+12 and M in {3,4,5}. Of 13,248 relative factors, 3,897 had a valley. The second arm consisted of repeated equal parts h<M, h≥2 at twelve chosen lengths. Among 67,968 transfers, 6,245 retained a relative-product valley and none retained it after adding F_X. The greatest observed normalized relative trough depth was 62/18457.

The second pass checked all right words of weight ≤16 on parts 1 through M, compressed exactly by complete rank polynomial. It included unrestricted departures from constant or monotone right arms. With c=1, four choices of b per peak, and **every a≥0**, the counts were:

| Peak | b | Distinct nonempty right profiles | Finite short-run checks |
|---|---|---:|---:|
| 3 | 5,7,9,12 | 1,069 | 159,766 |
| 4 | 6,9,12,16 | 2,022 | 353,440 |

Both families passed. These computations use integer polynomial arithmetic and include the actual principal ideal, not just its relatives. [Verifier](mixed-blocks.py) · [One-run identity](structural-target.md) · [Published maximum decomposition](https://arxiv.org/html/2611.28619v2#S2)
