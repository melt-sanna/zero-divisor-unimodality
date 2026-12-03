# Audit of the undirected orientation mixture

Let c count edge-bearing connected components (including vertex-free circles). Orient each circuit of a labelled transition system either way, distinguishing the two loop ends. This yields an Eulerian orientation of the graph and one compatible directed transition system, bijectively. Thus J_U(2x)=sum_D J_D(x). In every D the minimum count is c, since a balanced weakly connected directed component has an Euler tour. For a component consisting of a free circle one must count the two orientations of that circle as well.

For arbitrary directed vertex degree the nonnegative expansion follows by the finite acyclic switch approximation and continuity of the binomial-basis coordinates on the common finite support. Each nontrivial branched component supplies a factor 1+x in that basis. Thus writing J_U(x)=x^c sum_j w_j(1+x/2)^j gives nonnegative w_j supported on j>=h, where h is the number of connected components containing a branching vertex. In particular the claimed d<=8 argument checks: with b_i=[x^i]J_U(x)/x^c, the binomial rows decrease starting at index 2 and 8(b2-2b1+b0)=sum_j w_j(j-1)(j-8)<=0, excluding a strict rise following b0>b1.

## An actual-graph subclass at spread nine

At d=9, every graph with at least two branching connected components is unimodal. The same conclusion holds whenever w1=0. The binomial rows fall from index 3 onward; for j>=2 they rise through index 1. Direct expansion gives

    48[(b3-b2)-(b2-b1)/3] = sum_j w_j j(j-2)(j-9).

Every summand is nonpositive for 2<=j<=9. Thus a decrease into index 2 precludes a subsequent increase. The argument also applies to a connected graph with a degree-four articulation which splits the incident ends 2+2 between two lobes: matching the cut ends inside each lobe, and alternatively joining across the cut in either of two ways, gives J_U(x)=(x+2)J_A(x)J_B(x)/x, where A,B retain the cut vertex with degree two. Hence if either lobe branches, the reduced expansion starts at exponent two or more. This identity follows by fixing all transitions away from the articulation: each lobe has one open path between its two ends and some closed circuits; the three articulation matchings create either two additional circuits or one additional circuit in two ways. If neither lobe branches the spread equals one.

Likewise, an ordinary loop at a vertex of degree 2s contributes a factor x+2s-2 relative to loop deletion: isolate it or insert it in one of the s-1 other transition pairs in two ways. For a degree-four vertex with a loop this is the same factor x+2, so a graph of spread nine with such a loop and another branching vertex satisfies the result.

Positivity alone indeed fails: 8(1+x/2)+(1+x/2)^9 starts with 9, 8.5, 9, 10.5. The connected case without the structural condition above remains open.
