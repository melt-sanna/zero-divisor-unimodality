# Boundary arcs and a strict-length obstruction for theta states

**Every district already occupies one cyclic interval of the perimeter.** Suppose a square grid has three nonempty connected districts A,B,C, all pairwise adjacent and all meeting the perimeter. To see this for A, its complement B∪C is connected. Two separate runs of A on the perimeter would supply four distinct perimeter vertices in cyclic order a₁,b₁,a₂,b₂, with aᵢ in A and bᵢ in its complement. Connectivity gives vertex-disjoint grid paths joining the two a's and the two b's. Two disjoint arcs joining alternating boundary points in a disk are impossible. Paths following the perimeter can be pushed slightly inward except for their endpoints, preserving disjointness. The same argument applies to the other districts. In fact the argument for a single district only requires that both it and its complement are connected.

**There is already a unique interior junction.** Draw the districts as closed unit grid squares centered at their vertices and the internal interface as the union of unit edges between differently colored cells, including the endpoints of these edges. At an interior grid corner the degree of this graph is the number of color changes around four cells, hence is 0,2,3 or 4. At the perimeter it is 1 exactly at the three color changes just proved. No component contains a simple cycle. Such a cycle would enclose a cell center, whose district has an edge-connected path of centers to a perimeter cell and from that center to the exterior. These segments cannot cross the interface, even if the cycle touches the perimeter (a degree-one point cannot lie on a cycle). Every nonempty component is therefore a tree with at least two leaves. Three leaves force just one component. The tree degree sum then forces precisely one interior vertex of degree three, with all other interior vertices of degree two. Each arm is the unique interface of its incident pair of districts. To check the last assertion, a degree-two vertex has just two color changes, so the same unordered pair continues through it. At the degree-three vertex the three pairs are distinct. Thus no move is required to consolidate multiple perimeter contacts, and any two arms form a single crosscut separating the remaining district from the other two. The arms themselves can wind.

**A strict decrease in total interface length can fail at a nonoptimal state.** Count one unit per grid edge that separates two districts. This 6×6 state has length 13 (ABC denote unlabeled districts, each of size 12).

    BBBAAA
    BBBAAA
    BBAAAA
    BBAACC
    BBCCCC
    CCCCCC

Exhaustion of every legal repartition with each of the three possible fixed districts gives zero neighbors shorter than 13. There are exactly five other length-13 states. All five still have a theta interface. Consequently even permitting intermediate states that do not have a theta interface does not rescue strict descent. It is also impossible to insist all three pairwise lengths be nonincreasing with at least one strictly decreasing at every move. The block-based enumeration is in theta_length.py; its full length histogram is in theta-length-results.txt. This finite obstruction should not be read as a disconnected component.

An equal-length move followed by a shortening move reaches length 10, remaining within the all-boundary theta class. In the display below, letters are kept stable across moves.

    BBBAAA    BBBAAA    BBBAAA
    BBBAAA    BBBAAA    BBBAAA
    BBAAAA    BBCAAA    BBBAAA
    BBAACC    BBCAAA    BBBAAA
    BBCCCC    BBCCCC    CCCCCC
    CCCCCC    CCCCCC    CCCCCC

The first move fixes B, the second fixes A. Both sides of every split are visibly connected and of size 12. The remaining open geometric question is whether every nonoptimal plateau for a suitable potential has an exit, or whether other intermediate increases are unavoidable.
