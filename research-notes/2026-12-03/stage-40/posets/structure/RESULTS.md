# Graded completions of the Stembridge seeds

The script recovered the published descent numerators of all 29 representatives before changing their covers. For each seed let L be the longest distance from a minimum, H its height, and U be H minus the longest distance to a maximum. Use every rank assignment of the form min(U,L+k), for k from 0 to max(U−L). Add virtual endpoints of ranks −1 and H+1. Subdivide each cover into unit rank steps, then remove the two virtual endpoints. All maximal chains have H+1 vertices. The two variants share intermediate vertices at the same level among paths with a common source or a common target.

| Subdivision | Instances | Vertices | Width | Degree | Nonreal examples |
|---|---:|---|---|---|---:|
| Private interiors | 74 | 31–39 | 5–7 | 22–29 | 0 |
| Shared by source | 74 | 31–38 | 5–7 | 22–28 | 0 |
| Shared by target | 74 | 31–39 | 5–7 | 22–29 | 0 |

Each JSONL file records the exact descending-statistic numerator in ascending degree order. The implementation counts extensions by ideal and last label, then isolates all real roots over the rationals with square-free multiplicities. The 222 construction instances may repeat numerators. These results cover the specified rank assignments only. Seed 1 has constant and leading coefficients 1 and 27. Multiplying by any palindromic polynomial with nonzero constant term still gives unequal endpoints, so this shortcut cannot produce a graded descent numerator.

Run graded_fill.py with private, source, or target using Python, NetworkX and SymPy. [Stembridge data](https://websites.umich.edu/jrs/data/pocon/) · [Liu, Xin and Zhang, Open Problem 1.3](https://arxiv.org/html/2412.07164)
