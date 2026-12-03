# Sentinel experiments for Vatter 2.6

The nonprincipal interval construction of aadrianvv, as documented by Cinna Davis at [itsdavis.com](https://itsdavis.com/solved-conjectures/results/mcnamara-steingrimsson-rank-unimodality/proof/), has a freely tunable coefficient multiplying one of two offset profiles. Its lower bound requires essentially all repeated components to be present. A principal composition ideal allows all omissions. The following identity shows exactly which sort of tuning a single large letter permits.

Let A,B be two nonempty arms and M≥max(A,B). Write F=D_A,G=D_B,P=FG and Q=(1−x)(F+G)+(2x−1)P. Then

    D_(A,M,B) = F+G+(x+⋯+x^M−1)P,
    (1−x)D_(A,M,B) = Q−x^(M+1)P.

Proof: choose the longest prefix p greedily embeddable in A. If the word is not wholly in A, the next letter c must exceed h(p), the largest remaining letter after the earliest embedding of p (zero if no letters remain). Then c can use M and any suffix in D_B is allowed. The forbidden choices 1≤c≤h(p) form exactly the nonempty words in D_A, each uniquely as p followed by c. Summing proves the identity. Decomposition at the global maximum is an existing approach in [Chen](https://papers.ssrn.com/sol3/Delivery.cfm/7385218.pdf?abstractid=7385218&mirid=1); no priority claim is intended.

Q has nonnegative coefficients. Increase a weight-k word at the first letter that fails to extend its greedy A-prefix, or append a 1 if it lies wholly in A. With M>k this is an injection into weight k+1; a modified first failing letter is at least 2 whereas an appended 1 either remains in A or becomes the first failing letter of value 1. Choose M larger than k to establish nonnegativity of every coefficient of Q. If N=weight(A)+weight(B), deg Q≤N+1. Thus all M≥N give a unimodal polynomial: before rank M+1 its differences are nonnegative, after rank N+1 they are nonpositive, and at most one rank belongs to neither range. For fixed arms only max(A,B)≤M<N can possibly create a counterexample. This explains why simply lengthening the separating sentinel eventually ceases to help.

## Exact checks

The script gadgets.py counts distinct words using their uniquely determined first greedy match, packs polynomial coefficients at a provable carry-free integer base, and compares the entire vector against literal set enumeration for all 81 length-four hosts with letters ≤3. Direct grid counts below omit reversal duplicates globally and require at least two strict ascents and two strict descents.

| family | hosts | strict dip anywhere |
|---|---:|---:|
| Davis binary arms (1112)^8 1 and 2^33, including reflected/repeated/mixed arms, separated by one of eleven heights | 220 | 0 |
| four long low/high runs and a final 1, varying both peak heights | 972 | 0 |
| seeded multiscale words with up to four levels and repeated runs | 1,599 | 0 |

A second scan sampled 2,300 nonempty arm pairs and used the difference identity to test every eligible M from max(A,B) through N. Higher M are covered by the preceding proof. This performed 106,744 exact eligible parameter checks, including potential duplicates across arm-pair draws; none had a negative first difference followed by a positive one. Outputs are recorded in gadgets.out. These checks do not settle the general conjecture.
