# A six-port obstruction to induction by deterministic closures

Label the ports 0 through 5. List the 15 perfect matchings lexicographically by their sorted tuples of increasing pairs. Give them the positive integer weights

    1, 12, 1, 5, 5, 85, 5, 8, 9, 5, 2, 9, 1, 8, 4.

For each pair of ends, wire those ends together, discard matchings that create a closed loop, and collect the induced four-port matching counts. For a sorted triple a >= b >= c, membership asks for b/(a+c) <= atanh(c/a). Every one of the 15 deterministic closures strictly satisfies even ab < c(a+c), which implies membership since atanh(t) >= t.

Join ends 0,1,2 to a new ordinary four-valent vertex and use its fourth end as an external terminal. Each routing of that vertex pairs two of the three attached ends and sends the third to the new terminal. Summing the three corresponding deterministic closure vectors with consistent labels gives counts 62,84,214, indexed by the partner 3,4,5 of the new terminal. With t=62/214 the power series gives atanh(t) <= t+t^3/(3(1-t^2)). Subtracting this upper bound from 84/(214+62) gives 19457/3366648 > 0.

Thus simultaneous single-wire conditions are insufficient even with positive weights, strict slack, and the stronger rational inequality at every closure. Realizability of the exhibited six-port vector by ordinary graphs is open here.

Run python induction.verify.py in this directory for individual triples and the exact excess. The file induction.py also contains the optional numerical discovery search.
