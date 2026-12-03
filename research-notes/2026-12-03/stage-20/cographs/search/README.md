# Exhaustive collision search through 18 vertices

No two distinct cographs in the run shared a signature. The largest level contained 47,633,486 graphs. The independently computed multiset count agreed at every level, including the 43,930 graphs at twelve vertices in [Samanta's paper](https://yau-assets.yau-science-awards.org/upload/202611/05/841308dcaf224f23ac04271f77217bb5.pdf). This finite computation leaves the all-orders question open.

Every disconnected graph has a unique multiset of connected components. Order those components by size and then ID, remove the first, and store the remainder. Conversely, appending a component is allowed exactly when it is at most the first component of the remainder. The complement of each disconnected cograph gives one connected cograph and exhausts the connected class on at least two vertices. The count check uses the Euler product for multisets of smaller connected graphs.

For each subset size k, the program propagates the coefficient in u of the induced-edge polynomial at v and its inverse modulo 2147483647. Disjoint union multiplies the polynomials. Complement exchanges the evaluation points and contributes the factor v raised to k(k−1)/2. Each graph's complete polynomial is evaluated at two fixed u values at the same v. Both connectivity classes enter one sorted array. Distinct signatures exclude exact equality deterministically. A signature hit triggers full integer coefficient comparison by literal subset traversal and reduced-cotree isomorphism checking from adjacency.

The literal subset checksum was compared for every graph through seven vertices and one complementary pair per larger size. The observed peak working set was 1,612,484,608 bytes. The run used Zig 0.13.0 on Windows.

From the repository root in PowerShell:

```powershell
$zig = Join-Path $env:TEMP 'zd-zig/ziglang/zig.exe'
$exe = Join-Path $env:TEMP 'samanta-cograph-search.exe'
& $zig c++ -O3 -std=c++17 stage-20/cographs/search/search.cpp -o $exe
& $exe 18
```
