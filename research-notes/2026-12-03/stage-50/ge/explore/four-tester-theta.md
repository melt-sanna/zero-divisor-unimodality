# Six-terminal bicyclic theta testers at the binary four-port signature

Take the theta multigraph with two trivalent internal junctions and three internally disjoint paths between them. Give each junction one external port and each bivalent subdivision vertex two external ports, so that every internal vertex has four incident half-edges. Six external ports require two subdivisions. Up to path permutations, the path lengths must be (1,2,2) or (1,1,3).

**Finite theorem.** On either topology, give every vertex any permutation of the local weights (1,1,0), independently. For all 162 choices of topology and forbidden local turns the resulting six-variable H is stable or identically zero. Thus the two smallest undecorated six-port theta testers cannot exclude the binary signature, even when its orientation varies from vertex to vertex.

**Verification.** The [exact verifier](four_tester_theta.py) assigns the four local half-edges numbers 0,1,2,3 and represents each pairing as bitwise XOR by 1,2 or 3. It traces all 16 choices from the boundary and discards a setting if some half-edge is not visited, thereby implementing zero closed-loop weight. Expanding the three boundary factors yields H with integer coefficients.

For each of the 15 variable pairs i,j, the Rayleigh difference is quartic in the four complementary variables. Let z list their six squarefree quadratic monomials in lexicographic order. The checker writes twice the difference as z^T G z. Squared monomials fix the diagonal and monomials using three distinct variables fix their corresponding off-diagonal entries. The three entries for complementary monomial pairs have a prescribed sum. The program searches their finite integer ranges imposed by the 2-by-2 principal minors, requiring positive semidefiniteness of G by exact integer Schur complements. Every search found a certificate. By the Rayleigh characterization of real stability for multiaffine polynomials this suffices at every real specialization, including signed and unbounded variable values. [Brändén, Theorem 5.6](https://arxiv.org/abs/math/0605678)

Actual command: python four_tester_theta.py

    (1, 2, 2) of 1215 Gram tests uncertified: 0 []
    (1, 1, 3) of 1215 Gram tests uncertified: 0 []

The additional six- and eight-port randomly grown networks examined at finitely many integer specializations supplied no strict violation. The theta theorem only addresses these two topologies at the binary signature. The question of a universal obstruction from a larger tester or other four-port weights remains open.
