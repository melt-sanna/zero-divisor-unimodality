# The interaction of two interleaved chords has either sign

For the two-wire boundary strip use the through, exchange, and turnback weights (I,X,E) normalized to I+X=1. At time t the triple is ((1+exp(-2t))/2,(1-exp(-2t))/2,t). In the chamber I>E>X, let G=log((I+X)/(I-X))-2E/(I+X). Thus G=0 on the boundary and positive G is inward. The gap is invariant under positive rescaling of the signature.

Give two inserted chords weights (1,u,u) and (1,v,v) in their local default, crossed, and turnback orders. List their four endpoint times in order A,B,A,B; a four-bit string indicates which wire each occurrence touches. Let the three intervening strip durations be (0,t,0) initially, t=log(3)/2. Use these coincident outer times only for exact algebra; continuity then separates all four times.

The full unnormalized signature is V+uP+vQ+uvR by multilinearity, with V=(2/3,1/3,t). Direct enumeration of the pairings at the two chords and central gate gives the following rows:

| lane word | P | Q | R |
|---|---|---|---|
| 0001 | (1+t,t,1/3) | (t,1+t,2/3) | (2t+5/3,2/3,1+t) |
| 0110 | (t,1+t,2/3) | (t,1+t,2/3) | (2/3,2t+5/3,t) |

Differentiating the scale-invariant G at u=v=0 gives, respectively,

    G_uv = -16t³-16t²-(16/3)t-32/3 < 0,
    G_uv = -16t³-16t²+8t+16 > 0.

The second sign follows already from 1/2<t<0.55. The two first derivatives are positive in both examples. The mixed sign persists for small strictly positive outer intervals on both sides of the middle strip. Thus adding individually inward weak chords does **not** in general give a superadditive inward displacement, even for two interleaved chords. Nor is there a universally nonpositive mixed interaction. For fixed positive first derivatives, this observation alone cannot produce an infinitesimal counterexample.

[The transfer enumerator](interleaved_chords.py) traces all 3^5 local pairings for three arbitrary strip intervals and two chords, discarding every internally closed circuit. Its [separated-time numerical cross-check](interleaved-chords-output.txt) uses (log(1.01)/2,log(3)/2,log(1.01)/2) and all eight lane words up to global exchange. For 0001 it finds G_u=0.746069324, G_v=6.146003317, G_uv=-21.395591272. For 0110 it finds both first derivatives 6.146003317 and G_uv=13.149196641.
