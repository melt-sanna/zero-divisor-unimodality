"""Replay the closed Lean native_decide theorem for every finite shape block.

This compiles the Lean sources into a shared library for Lean's evaluator.
The resulting proof uses native_decide's compiler-trust axiom. Use Lean
4.33.1 and run with lean and leanc on PATH.
"""
import argparse
import os
from pathlib import Path
import platform
import subprocess


def run(argv, root, env):
    print("+", subprocess.list2cmdline(list(map(str, argv))), flush=True)
    subprocess.run(list(map(str, argv)), cwd=root, env=env, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("build_directory", type=Path, help="Reusable directory for generated native artifacts")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    output = args.build_directory.resolve()
    if output == root:
        parser.error("Use a build directory distinct from the source directory.")
    output.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["LEAN_PATH"] = os.pathsep.join(filter(None, [str(output), env.get("LEAN_PATH")]))
    modules = ["FiniteCoverCore", "ResidualIndex", "FiniteSieveNative", "FiniteCoverageRuntime"]
    for module in modules:
        run(["lean", "--root=" + str(root), "-o", output / f"{module}.olean",
             "-c", output / f"{module}.c", root / f"{module}.lean"], root, env)
    system = platform.system()
    extension = {"Windows": "dll", "Darwin": "dylib"}.get(system, "so")
    plugin = output / f"FiniteCoverageRuntime.{extension}"
    run(["leanc", "-shared", "-O2", "-o", plugin, *[output / f"{m}.c" for m in modules]], root, env)
    run(["lean", "--plugin=" + str(plugin) + "=initialize_FiniteCoverageRuntime",
         "--root=" + str(root), "-o", output / "FiniteCoverageNative.olean",
         root / "FiniteCoverageNative.lean"], root, env)
    print("Checked FiniteCoverageCertificate.all_blocks_checked. Per-residue proofs are separate.")


if __name__ == "__main__":
    main()
