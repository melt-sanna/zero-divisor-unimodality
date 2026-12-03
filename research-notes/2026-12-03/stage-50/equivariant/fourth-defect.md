# A connected obstruction for every ground size at least six

Let A have four elements and B have m ≥ 2 elements. Take as bases all four-subsets of A ∪ B except A. Basis exchange holds because for two possible exchange partners at most one exchange produces A, and with only one possible partner the exchange produces the target basis. Every triple is independent and A is a circuit-hyperplane. The full automorphism group is S(A) × S(B), since A is the unique four-element nonbasis. Any five-set with three points of A and two of B is a circuit, so every pair of elements lies in a common circuit. In particular the matroid is connected and nonuniform.

Write P,L,T,F for the points, lines, planes and incident line-plane flags. The existing rank-four character identity gives

    D = β − K = Q[F] − 2 Q[L] − Q[T] + 1 + Q[P].

The trivial multiplicity counts orbits with these coefficients. There are two point orbits and three line orbits (AA, AB, BB). The plane A supports one flag orbit. Every other plane is a triple, since triples in A close to A and every triple meeting B is closed. The planes AAB and ABB each support two flag orbits. When m ≥ 3 the additional plane type BBB supports one flag orbit. Thus the difference between the flag and plane orbit counts is always two, giving

    ⟨D,1⟩ = 2 − 2·3 + 1 + 2 = −1.

Six elements are minimal even if nonsimple matroids are allowed. A connected rank-four matroid on five elements has nullity one and hence exactly one circuit (fix a basis, or dualize to rank one); connectedness forces this circuit to span the entire ground set. It is uniform. With four elements rank four forces the free matroid. At m = 2 the example is catalogue ID 159. The stored class sizes and character in fourth-defect.jsonl independently give weighted sum −48 for its group of order 48.

Consequently a transfer argument assuming effectivity of β − K for every connected nonuniform rank-four hyperplane already fails on an infinite sparse paving family. This addresses the auxiliary inequality only.
