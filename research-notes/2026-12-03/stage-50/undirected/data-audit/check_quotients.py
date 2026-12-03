"""Check the suggested one-crossing condition on the published individual rows."""
import hashlib
import re
import tarfile
from pathlib import Path


def divide_x_plus_two(poly):
    out = [0] * (len(poly) - 1)
    next_coefficient = 0
    for i in reversed(range(len(out))):
        out[i] = poly[i + 1] - 2 * next_coefficient
        next_coefficient = out[i]
    assert poly[0] == 2 * out[0] and min(out) >= 0
    return out


def has_valley(poly):
    descending = False
    for previous, current in zip(poly, poly[1:]):
        if descending and current > previous:
            return True
        descending |= current < previous
    return False


if __name__ == "__main__":
    archive = Path(__file__).with_name("leading_4-19.tar.bz2")
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == (
        "14b06ed6f3aea382ff824d578c73df4e6dc5cb4380acfade8443758a2c6f649b")
    total = valleys = 0
    with tarfile.open(archive, "r:bz2") as dataset:
        for entry in dataset:
            if not re.fullmatch(r"leading_\d+", entry.name):
                continue
            for row in dataset.extractfile(entry):
                if not row.strip():
                    continue
                fields = row.decode("ascii").split(";")
                quotient = divide_x_plus_two([int(t) for t in fields[4].split(",")])
                total += 1
                valleys += has_valley(quotient)
                if any(b*b < a*c for a, b, c in zip(quotient, quotient[1:], quotient[2:])):
                    print("non-log-concave quotient:", fields[0].strip(), quotient)
    print("quotients checked:", total, "nonunimodal quotients:", valleys)
