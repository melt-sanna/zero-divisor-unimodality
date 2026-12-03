# Elementary split rank caps

Let R be the matroid rank. A single block of size h and rank cap a imposes |B intersect H|<=a on bases of the rank-R uniform matroid. It is the rank-R truncation of U_(a,h) direct sum the free matroid on d=n-h points. Assume h>=a+1, d>=R-a. For several disjoint blocks with pairwise rank caps summing to at least R, the result is again the truncation of a partition matroid. The constraints define compatible splits when nonredundant and nondegenerate. The equality case of total component rank R is simply a direct sum. Equivalently two simultaneous strict cap violations are impossible. The [Ferroni–Schröter valuative formula](https://doi.org/10.1112/jlms.12984) with [the valuativity of inverse Z](https://arxiv.org/html/2507.01332v1) gives Y=Y_uniform+sum_H(Y_single(H)-Y_uniform), either by their split correction formula or directly from the corresponding split subdivisions. For the direct sum of two complementary caps with sum R the same identity is the ordinary split subdivision of the hypersimplex (the two one-cap polytopes intersect in the direct-sum polytope).

## Exact one-block evaluation

Each proper flat of the single-cap matroid consists of a flat of U_(a,h) of rank x and a free subset of size y, where x+y<R. If x<a the first flat has x elements; if x=a it is the whole block. The multiplicities are therefore binom(h,x)binom(d,y) and binom(d,y), respectively. The restrictions have inverse KL polynomial 1 in the first case and Q_(a,h) in the second (the Boolean factor has Q=1). For i<a/2 the coefficient of the latter equals

    [t^i]Y_(a,h) - binom(h,a-i)binom(h-a+i-1,i-1),

by subtracting the proper Boolean flats in the defining formula for uniform Y. Set binom(u,-1)=0. For the contraction Möbius number write s=R-x-y. The absolute top Möbius number of a truncation to s equals the coefficient at s-1 of the unsigned characteristic-coefficient generating polynomial of the original matroid divided by 1+t (the alternating partial-sum identity). For x<a this gives

    sum_{j=0}^{a-x-1} binom(h-x-1,j) binom(d-y,s-1-j),

because the reduced uniform coefficient polynomial of U_(a-x,h-x) has coefficients binom(h-x-1,j) up to a-x-1. For x=a the contraction is uniform and the number is binom(d-y-1,s-1). The program sums all proper-flat contributions, retaining powers at least R/2; Q_M cannot contribute at those powers. Palindromy gives the rest. This formula evaluates exact integers without enumerating the ground set.

## Proven unbounded-parameter regions

For each R from 2 through 12 the inverse Z coefficients are strictly log-concave in all the following cases.

1. A single rank cap 1<=a<R, with both h>=a+1 and d>=R-a+1 arbitrary. The omitted boundary d=R-a is a direct sum with Boolean coloops, already log-concave.
2. Two disjoint blocks covering the ground set, caps 1<=a,b<R with a+b>=R, and both sizes arbitrary h>=a+1, j>=b+1.
3. A distinguished block of arbitrary size h>=a+1 and cap a, together with an arbitrary positive number t of disjoint blocks of size b+1 and cap b, covering the ground set. Here a+b>=R and 2b>=R.

The scripts test every gap polynomial on its complete Newton basis. In (1) the coordinates are h-a-1,d-(R-a+1); in (2) h-a-1,j-b-1; in (3) h-a-1,t-1. Every coefficient of each Y is polynomial of degree at most R in each coordinate. Indeed binomials can be taken as polynomials in their size arguments: in the proper-flat sum x<a the multiplicity and contraction factors have total size-degree x+y+s-1=R-1; for x=a the Q coefficients have degree at most a-1, and the total degree is at most R-2. At negative upper arguments arising only when y>d in x<a summands the outer binom(d,y) vanishes, so these terms can be included polynomially. For x=a one can take y<=R-a-1<d. Uniform Y likewise has degree at most R-1. In (3) the t repeated corrections raise the degree bound to R. Hence each gap has degree at most 2R in each variable. At 0, all mixed forward differences through this degree are nonnegative and each gap's constant term is strictly positive for the listed types; an extra difference layer vanishes in both directions. This proves strict positivity for all nonnegative integer coordinates by binomial inversion. Any internal zero would contradict its strictly positive gap and nonnegativity of both neighbors. See certificate.py, repeated.py and their saved outputs. The broader 5,500 seeded exact cases in compute.py are finite exploratory checks only.

No conclusion for all elementary split matroids or for arbitrary rank follows from these certificates.
