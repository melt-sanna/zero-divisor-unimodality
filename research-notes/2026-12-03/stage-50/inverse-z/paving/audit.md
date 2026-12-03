# Scope, direct audit and obstruction to valuative closure

The journal [Gao–Ruan–Xie](https://www.sciencedirect.com/science/article/pii/S0097316526000634) asks for all loopless matroids and proves the sparse paving case. [Gao–Li–Xie](https://arxiv.org/html/2601.17314v1) gives an expression for all paving matroids; its equivariant log-concavity conjecture is posed for all matroids with a group action. Neither is a separately stated scalar conjecture restricted to the entire paving class. [Xie–Zhang](https://doi.org/10.1112/blms.70264) prove a paving result for the distinct polynomial Q. A search for the all-paving scalar Y statement did not locate a publication posing it as an independent conjecture or asserting it as a theorem. This is a literature search with limited coverage.

Starting from explicit bases, lattice_audit.py finds closures, builds the flat lattice, computes each interval Möbius number and evaluates the nonnegative flat formula recursively using palindromy and the degree bound for Q. It compares these computations with the relaxation formula, including two maximum possible single-hyperplane sizes and two examples of distinct sizes in even rank. All individual coefficients agree. See lattice-output.txt.

## A positive-sum obstruction

Let B be the Boolean matroid of rank six and G the rank-six projective geometry over the field of 13 elements. Their inverse Z polynomials are individually strictly log-concave (Boolean binomials and the q-uniform theorem). Nevertheless the positive combination

    F = 9 Y_G + 13^15 Y_B

has a negative log-concavity difference at index one, equal to -46207011005225310254080908155964. Indeed all intervals of the projective lattice are modular with P=1, hence Q=|mu|, and the coefficient in degree i is the Gaussian binomial [6 choose i]_13 times 13^(binom(i,2)+binom(6-i,2)). The first three coefficients of Y_G are 51185893014090757, 55451372610390666 and 55781290068863307. The Boolean first three are 1,6,15. These suffice to verify the claim. If equal ground set sizes are desired, freely add parallel copies of a Boolean point until the two sizes agree; the flat lattices do not change.

Thus a purely positive combination of mutually unsynchronized matroid sequences cannot preserve the inequalities even at a fixed rank and size. This is an obstruction to a proof strategy, not a matroid counterexample. In particular the paving lower bound on y_1/y_0 exceeds four for rank six, whereas for G this ratio is below two. A universal proof must change this estimate or make essential use of relationships among terms. The verified all-paving theorem extends immediately to direct sums of matroids with paving simplification by the published multiplicativity and the standard convolution closure of log-concavity for positive sequences. This still misses G and other matroids.
