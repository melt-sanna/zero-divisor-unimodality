"""Rebuild Rather's Lean proof with the pinned workspace and print its axioms.

From a fresh checkout on Windows with Python 3.10+, Git and elan installed:
  python replay_proof.py --build .lake/replay-proof

With an already prepared checkout of exactly the pinned Lake packages:
  python replay_proof.py --build NEW_DIRECTORY --lake-root PACKAGE_WORKSPACE

To review existing Lean artifacts without rerunning the exhaustive certificates:
  python replay_proof.py --mode final --build NEW_DIRECTORY --artifacts EXISTING_OLEANS
  python replay_proof.py --mode check --build NEW_DIRECTORY --artifacts EXISTING_OLEANS

Full mode rebuilds the local project from source. The optional --small-plugin
and --hard-plugin instead load supplied native DLLs during their respective
certificate evaluations; only use libraries built from the same source and
toolchain. Staged modes trust the supplied .olean files. All modes write a
transcript and the final Lean audit output to the build directory.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time


ROOT = Path(__file__).resolve().parent
NATIVE = {
    "FiniteCoverageNative": "FiniteCoverageRuntime",
    "SmallPassCertificate": "SmallPassRuntime",
    "HardPassCertificate": "HardPassRuntime",
}
AUDITS = {
    "FiniteCoverageCertificate": "FiniteCoverageCertificate.conjecture_of_index",
    "SmallPassCertificate": "SmallPassCertificate.small_bit_sound",
    "HardPassCertificate": "HardPassCertificate.hard_bit_sound",
    "SmallResidualRange": "Rather.SmallResidualRange.all_small",
}
FINAL = ("ZeroDivisors.rather_conjecture", "ZeroDivisors.rather_conjecture_mode")
IMPORT = re.compile(r"(?m)^(?:(?:public|meta) )*import[ \t]+(?:all[ \t]+)?([\w.]+)")


def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=("full", "final", "check"), default="full")
    parser.add_argument("--build", type=Path, default=ROOT / ".lake/replay-proof")
    parser.add_argument("--lake-root", type=Path, help="use prepared pinned packages in this checkout")
    parser.add_argument("--lean-bin", type=Path, help="directory containing the pinned lean, lake and leanc")
    parser.add_argument("--artifacts", type=Path, action="append", default=[], help="staged .olean directory, repeatable")
    parser.add_argument("--audit-module", choices=tuple(AUDITS), action="append",
                        help="check mode only; default audits all four certificates")
    parser.add_argument("--small-plugin", type=Path)
    parser.add_argument("--hard-plugin", type=Path)
    parser.add_argument("--jobs", type=int, default=2, help="parallel package C compiler jobs")
    args = parser.parse_args()
    build = args.build.resolve()
    stages = [p.resolve() for p in args.artifacts]
    supplied = {m: p.resolve() for m, p in (
        ("SmallPassCertificate", args.small_plugin), ("HardPassCertificate", args.hard_plugin)) if p}
    if args.jobs < 1 or (args.audit_module and args.mode != "check"):
        parser.error("Use positive --jobs and use --audit-module only in check mode.")
    if args.mode == "full" and (os.name != "nt" or stages):
        parser.error("Full replay uses the project's Windows native plugin builder and accepts no staged artifacts.")
    if args.mode != "full" and (not stages or supplied):
        parser.error("Staged replay requires --artifacts and accepts no native plugins.")
    if any(not p.is_dir() for p in stages) or any(not p.is_file() for p in supplied.values()):
        parser.error("A requested artifacts directory or plugin does not exist.")
    if build in [ROOT, *stages] or build.exists() and (not build.is_dir() or any(build.iterdir())):
        parser.error("--build must be a new or empty output directory, distinct from source and staged artifacts.")
    build.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    if args.lean_bin:
        env["PATH"] = str(args.lean_bin.resolve()) + os.pathsep + env.get("PATH", "")
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONUNBUFFERED"] = "1"
    # Full replay must never pick up an unrelated local project artifact.
    env.pop("LEAN_PATH", None)
    log = build / "replay.log"
    started = time.monotonic()

    def note(msg):
        print(msg, flush=True)
        with log.open("a", encoding="utf8") as f:
            print(msg, file=f)

    def run(argv, *, save=None):
        command = list(map(str, argv))
        if not os.path.dirname(command[0]):
            executable = shutil.which(command[0], path=env["PATH"])
            if executable is None:
                raise FileNotFoundError(f"Required executable {command[0]} is not on the replay PATH.")
            command[0] = executable
        note("+ " + subprocess.list2cmdline(command))
        if save:
            save.write_text("", encoding="utf8")
        with subprocess.Popen(command, cwd=ROOT, env=env, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, text=True, encoding="utf8", errors="replace") as proc:
            with log.open("a", encoding="utf8") as f:
                for line in proc.stdout:
                    sys.stdout.write(line)
                    sys.stdout.flush()
                    f.write(line)
                    f.flush()
                    if save:
                        with save.open("a", encoding="utf8") as s:
                            s.write(line)
            if proc.wait():
                raise subprocess.CalledProcessError(proc.returncode, command)

    def output(argv):
        return subprocess.check_output(argv, cwd=ROOT, env=env, text=True, encoding="utf8").strip()

    toolchain = (ROOT / "lean-toolchain").read_text(encoding="utf8").strip()
    version = toolchain.rsplit(":v", 1)[-1]
    lean = shutil.which("lean", path=env["PATH"])
    if not lean:
        parser.error("Install elan or pass --lean-bin for " + toolchain)
    observed = output([lean, "--version"])
    if not re.search(r"\bversion " + re.escape(version) + r"(?=[,\s)]|$)", observed):
        parser.error(f"Expected {toolchain}; found {observed}")
    note(f"Mode {args.mode}. {observed}. Source {ROOT}. Output {build}.")
    manifest = json.loads((ROOT / "lake-manifest.json").read_text(encoding="utf8"))
    lake_root = (args.lake_root or ROOT).resolve()
    if args.mode == "full" and args.lake_root is None:
        # Default Lake resolution fetches packages at the committed manifest revisions.
        # The cache includes generated C files used by the Windows plugin builder.
        run(["lake", "exe", "cache", "get"])
    packages = lake_root / manifest["packagesDir"]
    libdirs = []
    for pkg in manifest["packages"]:
        pkgroot = packages / pkg["name"]
        if not (pkgroot / ".git").exists():
            parser.error(f"Missing pinned checkout {pkgroot}; prepare packages with lake exe cache get.")
        revision = output(["git", "-C", str(pkgroot), "rev-parse", "HEAD"])
        if revision != pkg["rev"]:
            parser.error(f"{pkg['name']} revision {revision} differs from pinned {pkg['rev']}")
        lib = pkgroot / ".lake/build/lib/lean"
        if lib.is_dir():
            libdirs.append(lib)
    if not any((p / "Mathlib/Data/Nat/Choose/Basic.olean").is_file() for p in libdirs):
        parser.error("The prepared dependency workspace is missing the imported Mathlib/Data/Nat/Choose/Basic.olean; run lake exe cache get.")
    env["LEAN_PATH"] = os.pathsep.join(map(str, [build, *stages, *libdirs]))
    local = {p.stem: p for p in ROOT.glob("*.lean")}

    def dependencies(m):
        return [d for d in IMPORT.findall(local[m].read_text(encoding="utf-8-sig")) if d in local]

    used_sources = set()

    def collect(m):
        if m not in used_sources:
            used_sources.add(m)
            for child in dependencies(m):
                collect(child)

    collect("RatherConjecture")
    inputs = [ROOT / "lean-toolchain", ROOT / "lake-manifest.json", ROOT / "lakefile.toml",
              ROOT / "replay_proof.py", ROOT / "replay_lean_coverage.py", ROOT / "replay_residual_native.py",
              *(local[m] for m in sorted(used_sources)), *sorted((ROOT / "finite-proof-data").glob("*.txt"))]
    facts = {"mode": args.mode, "toolchain": observed, "lake_root": str(lake_root),
             "staged_artifacts": list(map(str, stages)),
             "staged_olean_sha256": {},
             "supplied_plugins": {m: {"path": str(p), "sha256": sha(p)} for m, p in supplied.items()},
             "inputs": {str(p.relative_to(ROOT)): sha(p) for p in inputs}}
    provenance = build / "provenance.json"
    provenance.write_text(json.dumps(facts, indent=2) + "\n", encoding="utf8")
    built = set()

    def ensure(m, *, force=False, plugin=None):
        if m in built:
            return
        if not force:
            for directory in [build, *stages]:
                artifact = directory / (m + ".olean")
                if artifact.is_file():
                    if directory in stages:
                        note(f"Staged {m} from {artifact}")
                        facts["staged_olean_sha256"][str(artifact)] = sha(artifact)
                    return
        if m in NATIVE and not plugin:
            raise RuntimeError(f"Missing certificate {m}.olean. Run full mode or supply its verified staging directory.")
        if m == "SmallResidualRange" and args.mode != "full":
            raise RuntimeError("Missing SmallResidualRange.olean in staged mode.")
        for d in dependencies(m):
            ensure(d)
        command = [lean, "-j1", "--root=" + str(ROOT)]
        if plugin:
            command.append(f"--plugin={plugin}=initialize_{NATIVE[m]}")
        command.extend(["-o", build / (m + ".olean"), local[m]])
        run(command)
        built.add(m)

    if args.mode == "full":
        # The coverage helper produces FiniteCoverageNative, not the mathematical
        # bridge FiniteCoverageCertificate; build that bridge explicitly.
        run([sys.executable, ROOT / "replay_lean_coverage.py", build])
        ensure("FiniteCoverageCertificate")
        for certificate in ("SmallPassCertificate", "HardPassCertificate"):
            if certificate in supplied:
                ensure(certificate, plugin=supplied[certificate])
            else:
                run([sys.executable, ROOT / "replay_residual_native.py", NATIVE[certificate],
                     certificate, "--lake-root", lake_root, "--build", build, "--package-cache", build,
                     "--jobs", str(args.jobs)])
        ensure("SmallResidualRange")
    if args.mode == "check":
        targets = args.audit_module or list(AUDITS)
        for m in targets:
            # This short bridge is distinct from the expensive native shape
            # evaluation. Recheck the bridge against its actual imports.
            ensure(m, force=(m == "FiniteCoverageCertificate"))
        names = [AUDITS[m] for m in targets]
        imports = targets
    else:
        # Re-elaborate the final theorem itself, including both original #print commands.
        ensure("RatherConjecture", force=True)
        names = list(FINAL)
        imports = ["RatherConjecture"]
    audit = build / "ReplayAxiomAudit.lean"
    audit.write_text("".join(f"import {m}\n" for m in imports) +
                     "".join(f"#print axioms {n}\n" for n in names), encoding="utf8")
    report = build / "axioms.txt"
    run([lean, "-j1", "--root=" + str(build), audit], save=report)
    text = report.read_text(encoding="utf8")
    if any("'" + name + "' depends on axioms:" not in text for name in names):
        raise RuntimeError("Lean completed without all requested axiom reports; inspect axioms.txt.")
    if re.search(r"\bsorryAx\b", text):
        raise RuntimeError("A checked declaration depends on sorryAx; inspect axioms.txt.")
    facts["elapsed_seconds"] = round(time.monotonic()-started, 2)
    facts["audit_sha256"] = sha(report)
    facts["audited"] = names
    provenance.write_text(json.dumps(facts, indent=2) + "\n", encoding="utf8")
    note(f"Checked {', '.join(names)}. Lean audit: {report}")


if __name__ == "__main__":
    main()
