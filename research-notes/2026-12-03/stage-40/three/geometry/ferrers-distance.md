# Exact distance two to any corner Ferrers district

Each column below is one unlabeled plan on the same square. Colors are local to a column.

    start    after 1  after 2
    CCCBBB   BBBBBC   AAAAAB
    CACCCB   BABBCC   ACAABB
    CAACCB   BAABCC   ACCABB
    CABBBB   BACCCC   ACCCBB
    CABBAB   BACCAC   ACCCBB
    AAAAAA   AAAAAA   CCCBBB

Each plan partitions the square into three connected 12-cell districts. The first move keeps the starting A district, which is A in the middle plan. The second keeps the middle B district, which is A in the final plan. The final B district is a lower-right Ferrers diagram, with row lengths 1,2,2,2,2,3 from top to bottom. Thus two moves suffice.

For necessity, every one-step successor shares some district S with the start. No starting district is Ferrers. For a new Ferrers F we require S∩F empty and the third district, the complement of S∪F, connected. Enumerating all monotone sequences of six column heights between zero and six summing to 12, reflected horizontally and vertically, gives 152 distinct corner diagrams. This includes their transposes. For S=A,B,C respectively, 22,14,24 diagrams are disjoint from S. Every one disconnects the third district. All three complements of individual S are connected, so each pair is available for a merger. The obstruction is to its required *split*.

Running ferrers_certificate.py in standard Python verifies the enumeration and both path edges independently of the bitmask search used to discover the example. The example rules out selecting a better initial district or initial corner as a universal one-step repair. It leaves open whether two moves suffice universally, or whether arbitrary plans can reach any corner diagram with a longer path.

For a start at distance greater than one the precise two-step problem is a simultaneous separator question. Pick an original district S and a corner diagram F. Seek a connected k-set X outside S∪F such that both complements of S∪X and F∪X are connected, and both complements of S and X are connected. These conditions suffice by fixing S then X. They are also necessary: in a shortest two-move path S and X cannot be the same unchanged district, since both moves could then be replaced by one. If the final Ferrers district itself were X, the middle plan would already contain it. This formulates a positive geometric target in terms of a single common district without requiring it to be present initially.
