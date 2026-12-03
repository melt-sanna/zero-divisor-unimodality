# Local search replay

The exact six-dimensional alternating example requires only Python. From this directory run

```powershell
python -c "from blocks import *; f=glue([rep(1,0),rep(2,3)]); print(f); print(spectrum(adjacent(6,f)))"
python blocks.py 6
```

The optional exhaustive deformation and colored-pencil checks use igraph and a 64-bit native accelerator. On this Windows machine the Lean installation supplies the compiler. From this directory run

```powershell
$lean = 'path/to/lean-4.19.0'
& "$lean/bin/clang.exe" -target x86_64-w64-windows-gnu -fuse-ld=lld -shared -O3 -ffreestanding -nostdlib '-Wl,--entry,dll_entry' spectrum.c -o "$env:TEMP/rather-spectrum.dll"
Copy-Item "$env:TEMP/rather-spectrum.dll" "$env:TEMP/rather-colored.dll" -Force
python -m pip install --target "$env:TEMP/rather-local-bliss" igraph
$env:PYTHONPATH="$env:TEMP/rather-local-bliss"
python all_perturb.py
python blocks.py 7
python triple.py
python symmetric.py
```

All arithmetic used in the exact acceptance tests is integer arithmetic. The decimal ratios displayed next to a strict log-concavity failure are only for readability. The native scalar or bivariate count at any fixed degree is bounded by a binomial coefficient with at most 64 vertices and fits an unsigned 64-bit integer; the full-ring expansion is performed with Python integers. An alternating quotient is counted by deletion–contraction after packing its coefficients with a sufficiently large base; the native version uses separate coefficient slots. The colored version enumerates anisotropic supports and counts compatible isotropic extensions by deletion–contraction. The optional orbit method recovers larger-graph clique counts from the derivative identity $(k+1)c_{k+1}=\sum_v c_k(G[N(v)])$.
