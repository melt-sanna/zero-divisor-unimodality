"""Build and replay a Lean 4.33.1 native_decide certificate on Windows.

Example:
  python replay_residual_native.py SmallPassRuntime SmallPassCertificate --lake-root D:/Temp/erdos287-bombieri --build D:/Temp/rather-small-proof

Run with lean and leanc on PATH, and a mathlib Lake checkout with package
.olean and generated .c files. Pass --package-cache to reuse trusted package
objects from this same checkout and toolchain. Project code always rebuilds.
"""
import argparse
import concurrent.futures
import os
from pathlib import Path
import re
import subprocess
import time


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runtime")
    parser.add_argument("certificate")
    parser.add_argument("--lake-root", type=Path, required=True)
    parser.add_argument("--build", type=Path, required=True)
    parser.add_argument("--package-cache", type=Path)
    parser.add_argument("--jobs", type=int, default=3)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    build = args.build.resolve()
    if build == root or os.name != "nt":
        parser.error("Use a distinct build directory on Windows.")
    build.mkdir(parents=True, exist_ok=True)
    packages = sorted((args.lake_root.resolve() / ".lake/packages").iterdir())
    env = os.environ.copy()
    env["LEAN_PATH"] = os.pathsep.join(map(str, [build, *(p / ".lake/build/lib/lean" for p in packages)]))

    def run(argv):
        subprocess.run(list(map(str, argv)), cwd=root, env=env, check=True)

    sources = {f.stem: f for f in root.glob("*.lean")}
    external = {}
    for pkg in packages:
        ir = pkg / ".lake/build/ir"
        for f in ir.rglob("*.c"):
            external[".".join(f.relative_to(ir).with_suffix("").parts)] = f
    local_order, external_order, seen = [], [], set()

    def visit(mod):
        if mod in seen:
            return
        seen.add(mod)
        if mod in sources:
            text = sources[mod].read_text(encoding="utf-8-sig")
            imports = re.findall(r"(?m)^(?:(?:public|meta) )*import\s+(?:all\s+)?([\w.]+)", text)
            target = local_order
        elif mod in external:
            with external[mod].open(encoding="utf8") as stream:
                stream.readline()
                stream.readline()
                imports = re.findall(r"\bimport (?:all )?([\w.]+)", stream.readline())
            target = external_order
        elif mod.split(".")[0] in {"Lean", "Init", "Std", "Lake", "Leanc"}:
            return
        else:
            raise ValueError(f"Missing import {mod}")
        for child in imports:
            visit(child)
        target.append(mod)

    visit(args.runtime)
    start = time.monotonic()
    print(f"Rebuilding {len(local_order)} local modules. Package modules: {len(external_order)}.", flush=True)

    def package_object(mod):
        if args.package_cache:
            cached = args.package_cache.resolve() / f"{mod}.o"
            if cached.is_file():
                return cached
        dest = build / f"{mod}.o"
        run(["leanc", "-O0", "-w", "-c", external[mod], "-o", dest])
        return dest

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        external_objects = list(pool.map(package_object, external_order))
    for mod in local_order:
        print(f"Building {mod}", flush=True)
        run(["lean", "-j1", "--root=" + str(root), "-c", build / f"{mod}.c",
             "-o", build / f"{mod}.olean", sources[mod]])
        run(["leanc", "-O2", "-w", "-c", build / f"{mod}.c", "-o", build / f"{mod}.o"])
    objects = external_objects + [build / f"{mod}.o" for mod in local_order]
    rsp = build / "objects.rsp"
    rsp.write_text("\n".join(f'"{p.as_posix()}"' for p in objects), encoding="utf8")
    # Expose initializers and compiled globals so Lean loads each environment
    # extension once. Also export entry points of the checked runtime module.
    init = rb"LEAN_EXPORT lean_object\* ((?:meta_|runtime_)?initialize_\w+)\("
    data = rb"LEAN_EXPORT (?:lean_object\*|uint\d+_t|double) (l_\w+);"
    entry = rb"LEAN_EXPORT [^\n;]+? (l_" + re.escape(args.runtime.encode().replace(b".", b"_")) + rb"_\w+)\("
    exports = set()
    for c in [*(external[m] for m in external_order), *(build / f"{m}.c" for m in local_order)]:
        text = c.read_bytes()
        for pattern in (init, data):
            exports.update(x.decode() for x in re.findall(pattern, text))
        if c == build / f"{args.runtime}.c":
            exports.update(x.decode() for x in re.findall(entry, text))
    definition = build / "runtime.def"
    definition.write_text("EXPORTS\n" + "\n".join(sorted(exports)) + "\n", encoding="ascii")
    plugin = build / (args.runtime + ".dll")
    run(["leanc", "-shared", "-Wl,--gc-sections", "-Wl,--exclude-all-symbols",
         "-o", plugin, "@" + str(rsp), definition])
    built = time.monotonic()
    print(f"Plugin build took {built-start:.1f}s. Starting {args.certificate}.", flush=True)
    run(["lean", "-j1", f"--plugin={plugin}=initialize_{args.runtime}", "--root=" + str(root),
         "-o", build / f"{args.certificate}.olean", sources[args.certificate]])
    print(f"Certificate checked in {time.monotonic()-built:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
