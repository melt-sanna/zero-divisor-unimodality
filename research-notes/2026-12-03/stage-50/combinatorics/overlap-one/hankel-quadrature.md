# Exact five-node quadrature for endpoints (1,1,3)

The ten moments are [1, 25, 2100, 373500, 114435000, 53727381000, 35844862284000, 32236835771448000, 37589132116846440000, 55151284686190187040000].
Let P have coefficients in descending order
[74111528505289989037722950, -259938221646584208534082043097, 248150828225279040739302169181628, -72421762873144063283245659834526716, 5310190677404628965490862925412791280, -47589187178024124811502933377440491400].
The five disjoint intervals [(10, 11), (93, 94), (339, 340), (905, 906), (2159, 2160)] have opposite polynomial signs at
their two endpoints, so each contains one simple positive zero z_i. Direct
integer dot products verify L(x^j P)=0 for 0<=j<5. Define h_i(x)=
P(x)/((x-z_i)P'(z_i)) and weight w_i=L(h_i). These give unique real
algebraic numbers without rounding. Since h_i^2-h_i vanishes on all five
nodes, it is divisible by P with quotient of degree <=3. Hence w_i=L(h_i^2)>0,
as verified by the strictly positive leading minors of the ordinary Gram matrix:
[1, 1475, 59245875000, 337946869425881025000000, 875242329341773712537700494910000000000000].
For every polynomial of degree <=9 divide by P; orthogonality annihilates
the quotient times P and degree-four interpolation handles the remainder.
In particular the weights sum to one.
