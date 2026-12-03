"""Sharp coordinate minima for two convex boxes of K4 local weights."""
from fractions import Fraction
from itertools import product
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "explore"))
from k4_positive import SETTINGS, terminal_channel


def minimum(boxes):
    states = [(s, terminal_channel(s)) for s in SETTINGS]
    valid = [(s, ch) for s, ch in states if ch is not None]
    assert len(valid) == 66
    best = Fraction(1)
    for corner in product(*boxes):
        counts = [0, 0, 0]
        for setting, channel in valid:
            counts[channel] += prod(w[i] for w, i in zip(corner, setting))
        best = min(best, Fraction(min(counts), sum(counts)))
    return best


if __name__ == "__main__":
    wide = list(product([2, 5], repeat=3))
    narrow = list(product([2, 3], repeat=3))
    pure = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    minima = minimum([wide] * 4), minimum([pure] + [narrow] * 3)
    print(*(str(x) for x in minima))
    assert minima == (Fraction(2152, 9363), Fraction(14, 61))
