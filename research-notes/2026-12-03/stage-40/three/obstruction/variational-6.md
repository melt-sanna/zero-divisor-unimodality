# Exact variational theorem on the 6×6 square

**Every state on the 6×6 square that has no corner Ferrers district admits a single exact ReCom move that strictly decreases its total interface length.** Here a corner Ferrers district is an order ideal based at one of the four corners, including rectangular strips. The theorem covers all 264,500 unlabeled states, whether or not the three pairs are adjacent or all districts meet the boundary. Repeated strict descent therefore reaches a corner Ferrers state in at most 17 moves (the range of lengths is 10 to 27). The separate corner-ideal theorem then gives access to straight stripes.

**The complete plateau of the length-13 example.** It consists of 192 states. Every one already contains a corner Ferrers district. Exactly 160 have immediate downhill exits; the other 32 are minima for all three possible single-pair repartitions. Of these 32 joint minimizers, 16 contain a corner Ferrers district touching only two board sides, and 16 contain no such compact corner district. Thus the stronger assertion with a compact corner and without plateau moves is false. Permitting same-length moves, the whole length-13 plateau contains compact-corner representatives as well as exits. A secondary moment is unnecessary for this board.

Across all energies the other joint minimizers are precisely the four states of length 10, each with two compact corner districts. Every plateau with no descending exit consists of a single state of length 10. The full equal-length component counts and minimum corner losses are recorded in all-plateaus.txt.

## Exact certificate method

AllPlans.cs lists the district containing cell 0 and, in its complement, the district containing the least remaining cell, always growing a connected set to exactly 12 cells. At an expansion step previous candidates skipped in the same loop are permanently excluded in its later branches. Every target connected set is therefore generated uniquely: follow the first accessible candidate belonging to it, which exists until it is complete. The residual third district must pass four-neighbor flood fill. This enumerates the three unlabeled districts exactly once. Interface length is the board's 60 edges minus the total internal edge count.

Two distinct enumerated states admit a single move exactly when they share a district. Indeed the other two districts repartition its complement. If this complement were disconnected, its two connected parts would have to be exactly the two components, precluding a second split. This allows exact detection of a state's strictly descending neighbors by comparing its length with the smallest length seen for each of its three districts. At a fixed length, grouping by common district and running BFS gives the entire plateau, including every possible equal move. All 152 distinct size-12 corner ideals were generated from nondecreasing column heights and reflection.

For an independent check ShortStates.cs colors the 36 cells in row-major order, using first-occurrence color order, rejecting oversize classes, counting interface cost as each neighboring color becomes known, and testing the three final connectivities. The two enumerators gave exactly identical sets for **all 14,902** plans of length at most 17, including all reported joint minima.

Reproduction in PowerShell from this directory:

```powershell
Add-Type -Path (Resolve-Path AllPlans.cs)
[AllPlans]::Run("$env:TEMP/three-all-plans6.txt")
python interface_plateaus.py "$env:TEMP/three-all-plans6.txt"
Add-Type -Path (Resolve-Path ShortStates.cs)
[ShortStates]::Run("$env:TEMP/three-short-states17.txt",17)
```

**Remaining point.** Component-minimal total length implies joint pairwise optimality on every board. The exhaustive 6×6 argument proves that this necessary condition already forces a corner ideal there. It supplies neither a classification of such co-optimal connected bisections in larger punctured squares nor a moment that forces a corner ideal there. The original assertion for arbitrary multiples of three remains open.
