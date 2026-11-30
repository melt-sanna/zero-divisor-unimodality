"""Rebuild the external finite check using two previously compiled executables.

Build both C++ files with GCC or Clang on a 64-bit platform supporting __int128:
    c++ -O3 -std=c++17 residuals.cpp -o residuals
    c++ -O3 -std=c++17 verify_batch.cpp -o verify_batch
Run:
    python replay_certificate.py ./residuals ./verify_batch
The replay includes every prime-factor shape with multiplicity at least three.
"""
import argparse
import hashlib
import subprocess
import tempfile
from pathlib import Path


EXPECTED_INPUT = "bdf17851e97a1eb16a770687f6014b57650e023d9b73bd742b75aa27581518bd"
EXPECTED_OUTPUT = "fecf1eda796b856b0d0a149c58da97102149afe6b7f9a30c223ee1d1047768b8"
COUNT = 1_716_343


def check_runs(fields):
    previous_end = -1
    possible_drop = False
    if not fields:
        raise ValueError("missing rank ranges")
    for field in fields:
        start, end, sign = map(int, field.split(b":"))
        if start != previous_end + 1 or end < start or sign not in (-1, 0, 1):
            raise ValueError("invalid or nonconsecutive rank range")
        if sign == 0 and end != start or possible_drop and sign >= 0:
            raise ValueError("reported signs do not certify unimodality")
        previous_end = end
        possible_drop |= sign <= 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("generator", type=Path)
    parser.add_argument("verifier", type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        inputs = Path(tmp) / "moduli.txt"
        subprocess.run([str(args.generator.resolve()), str(2**34-1), str(inputs),
                        "--include-three"], check=True)
        with inputs.open("rb") as stream:
            input_hash = hashlib.file_digest(stream, "sha256").hexdigest()
        if input_hash != EXPECTED_INPUT:
            raise ValueError(f"generator hash mismatch {input_hash}")
        digest = hashlib.sha256()
        seen = set()
        with inputs.open("rb") as data, inputs.open("rb") as expected, subprocess.Popen(
            [str(args.verifier.resolve()), "--tail", "--runs"],
            stdin=data, stdout=subprocess.PIPE,
        ) as verifier:
            for row in verifier.stdout:
                fields = row.split()
                if len(fields) < 3 or fields[1] != b"PASS":
                    raise ValueError(f"unverified modulus: {fields[:2]}")
                modulus = fields[0]
                if expected.readline().strip() != modulus or modulus in seen:
                    raise ValueError(f"misordered or repeated modulus: {modulus!r}")
                seen.add(modulus)
                check_runs(fields[2:])
                digest.update(b" ".join(fields) + b" v4\n")
            if verifier.wait() or expected.readline() or len(seen) != COUNT:
                raise ValueError("incomplete replay")
        actual = digest.hexdigest()
        if actual != EXPECTED_OUTPUT:
            raise ValueError(f"output hash mismatch {actual}")
        print(f"PASS {len(seen):,} distinct moduli")
        print(f"Input SHA-256  {input_hash}")
        print(f"Output SHA-256 {actual}")


if __name__ == "__main__":
    main()
